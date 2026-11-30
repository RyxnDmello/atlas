import { afterEach, expect, test } from "bun:test";
import { createRouter, createMemoryHistory } from "@tanstack/react-router";

import "../auth/environment";

import { createFolderHandoff } from "@services/ask/handoff";
import { createFolderChat } from "@services/ask/folderChat";
import { createAskSession } from "@services/ask/askSession";
import { coordination } from "@services/auth/auth";
import http from "@services/http/axios";

import useAuthStore from "@stores/auth";

import { routeTree } from "../../../src/routeTree.gen";
import { harness, id, other } from "../folder/fixtures";

const originalFetch = globalThis.fetch;
const originalState = useAuthStore.getState();
const originalCoordination = {
  ...coordination,
};
const originalAdapter = http.defaults.adapter;
const cleanups: (() => void)[] = [];
const encoder = new TextEncoder();
const source = `/drive/${id}`;
const destination = `${source}/chat`;
const tick = () => new Promise<void>((resolve) => setTimeout(resolve, 0));

type FetchImplementation = (
  input: RequestInfo | URL,
  init?: RequestInit,
) => Promise<Response>;

const mock = (implementation: FetchImplementation) => {
  globalThis.fetch = Object.assign(implementation, {
    preconnect: originalFetch.preconnect,
  });
};

const event = (name: string, payload: unknown) =>
  `event: ${name}\ndata: ${JSON.stringify(payload)}\n\n`;
const citations = [id, other].map((fileId, index) => ({
  index,
  file_id: fileId,
  file_name: `Canonical <file> ${index}.md`,
  chunk_index: 7,
  page: null,
  heading: null,
  section: null,
  excerpt: "Synthetic <script>excerpt</script>",
}));
const completed = (text = "Synthetic answer é", sources = citations) =>
  event("answer", {
    text,
  }) +
  event("citations", {
    citations: sources,
  }) +
  event("done", {
    status: "completed",
  });
const response = (text: string) =>
  new Response(text, {
    headers: {
      "Content-Type": "text/event-stream",
    },
  });

const setup = async () => {
  const fixture = await harness();
  cleanups.push(fixture.close);
  const handoff = createFolderHandoff();

  return {
    ...fixture,
    handoff,
  };
};

const transfer = (
  handoff: ReturnType<typeof createFolderHandoff>,
  question = "  Initial question  ",
) => {
  const entry = handoff.prepare(id, question);
  handoff.move(source, destination);

  return entry;
};

afterEach(() => {
  cleanups.splice(0).forEach((close) => close());
  Object.assign(coordination, originalCoordination);
  useAuthStore.setState(originalState);
  http.defaults.adapter = originalAdapter;
  globalThis.fetch = originalFetch;
});

test("handoff validates, trims, bounds to one item and consumes exactly once after the matching transition", async () => {
  const { handoff } = await setup();
  expect(handoff.prepare("invalid", "Question")).toBeUndefined();
  expect(handoff.prepare(id, "   ")).toBeUndefined();
  const entry = handoff.prepare(id, "  Sensitive question  ");
  expect(entry?.question).toBe("Sensitive question");
  expect(handoff.prepare(id, "Duplicate")).toBeUndefined();
  expect(handoff.peek(id)).toBeUndefined();
  handoff.move(source, destination);
  expect(handoff.peek(other)).toBeUndefined();
  expect(handoff.peek(id)).toBe(entry);
  expect(
    handoff.consume({
      folderId: id,
      question: "Sensitive question",
    }),
  ).toBeUndefined();
  expect(handoff.consume(entry!)).toBe("Sensitive question");
  expect(handoff.consume(entry!)).toBeUndefined();
  expect(handoff.peek(id)).toBeUndefined();
});

test.each(["/drive", `/drive/${other}/chat`, "/login", source])(
  "unexpected navigation to %s destroys the pending handoff",
  async (path) => {
    const { handoff } = await setup();
    const entry = handoff.prepare(id, "Question");
    handoff.move(source, path);
    handoff.move(source, destination);
    expect(handoff.consume(entry!)).toBeUndefined();
  },
);

test("navigation failure discards only its own handoff; stale cleanup cannot erase a successor", async () => {
  const { handoff } = await setup();
  const failed = handoff.prepare(id, "Failed navigation");
  handoff.discard(failed);
  const next = transfer(handoff, "Next explicit question");
  handoff.discard(failed);
  expect(handoff.consume(next!)).toBe("Next explicit question");
});

test("same-owner new session and other-owner adoption cannot inherit pending questions", async () => {
  const { handoff, adopt } = await setup();
  const first = transfer(handoff);
  coordination.sessionVersion++;
  expect(handoff.consume(first!)).toBeUndefined();
  const second = transfer(handoff);
  await adopt();
  expect(handoff.consume(second!)).toBeUndefined();
});

test("real generated-router transition carries a question without adding it to history", async () => {
  const { handoff } = await setup();
  const history = createMemoryHistory({
    initialEntries: [source],
  });
  const router = createRouter({
    routeTree,
    history,
    isServer: true,
  });
  await router.load();
  router.stores.resolvedLocation.set(router.latestLocation);
  const unbind = router.subscribe("onBeforeNavigate", (move) => {
    handoff.move(move.fromLocation?.pathname, move.toLocation.pathname);
  });
  cleanups.push(unbind);
  const entry = handoff.prepare(id, "Private question");
  const target = router.buildLocation({
    to: "/drive/$id/chat",
    params: {
      id,
    },
  });
  history.push(target.href);
  await router.load();
  expect(handoff.peek(id)).toBe(entry);
  expect(JSON.stringify(history.location)).not.toContain("Private question");
  expect(handoff.consume(entry!)).toBe("Private question");
  history.back();
  await router.load();
  history.forward();
  await router.load();
  expect(handoff.peek(id)).toBeUndefined();
});

test("effect setup-cleanup-setup publishes the question before exactly one POST; remount cannot replay", async () => {
  const { handoff } = await setup();
  transfer(handoff);
  const chat = createFolderChat(id, handoff);
  cleanups.push(chat.retire);
  const requests: RequestInit[] = [];
  mock(async (input, init) => {
    expect(String(input)).toEndWith(`/folders/${id}/ask`);
    expect(chat.getSnapshot().exchanges[0].question).toBe("Initial question");
    requests.push(init!);

    return response(completed());
  });
  expect(chat.getSnapshot().exchanges[0].question).toBe("Initial question");
  chat.activate();
  chat.retire();
  chat.activate();
  expect(requests).toHaveLength(0);
  await tick();
  expect(requests).toHaveLength(1);
  expect(JSON.parse(String(requests[0].body))).toEqual({
    question: "Initial question",
  });
  expect(chat.getSnapshot().exchanges[0].status).toBe("success");
  expect(chat.getSnapshot().exchanges[0].citations).toEqual(citations);
  chat.retire();
  const remount = createFolderChat(id, handoff);
  remount.activate();
  cleanups.push(remount.retire);
  await tick();
  expect(remount.getSnapshot().exchanges).toEqual([]);
  expect(requests).toHaveLength(1);
});

test("independent follow-ups send only the new question and isolate source indexes", async () => {
  const { handoff } = await setup();
  const chat = createFolderChat(id, handoff);
  chat.activate();
  cleanups.push(chat.retire);
  await tick();
  const questions: unknown[] = [];
  mock(async (_input, init) => {
    questions.push(JSON.parse(String(init?.body)));

    return response(
      completed(
        `Answer ${questions.length}`,
        questions.length === 1 ? citations : [],
      ),
    );
  });
  expect(await chat.submit("  First  ")).toBe(true);
  expect(await chat.submit("Second")).toBe(true);
  expect(questions).toEqual([
    {
      question: "First",
    },
    {
      question: "Second",
    },
  ]);
  expect(chat.getSnapshot().exchanges.map((item) => item.question)).toEqual([
    "First",
    "Second",
  ]);
  expect(chat.getSnapshot().exchanges.map((item) => item.citations)).toEqual([
    citations,
    [],
  ]);
});

test("concurrent submissions send one POST and route retirement suppresses a late response", async () => {
  const { handoff } = await setup();
  const chat = createFolderChat(id, handoff);
  chat.activate();
  cleanups.push(chat.retire);
  let finish!: (value: Response) => void;
  let signal: AbortSignal | null | undefined;
  let calls = 0;
  mock(async (_input, init) => {
    calls++;
    signal = init?.signal;

    return new Promise<Response>((resolve) => {
      finish = resolve;
    });
  });
  await tick();
  const first = chat.submit("First");
  expect(await chat.submit("Duplicate")).toBe(false);
  await tick();
  expect(calls).toBe(1);
  chat.retire();
  expect(signal?.aborted).toBe(true);
  finish(response(completed()));
  await first;
  expect(chat.getSnapshot().exchanges).toEqual([]);
});

test("departure before deferred startup cancels the handoff without any POST", async () => {
  const { handoff } = await setup();
  transfer(handoff);
  const chat = createFolderChat(id, handoff);
  let calls = 0;
  mock(async () => {
    calls++;

    return response(completed());
  });
  chat.activate();
  chat.retire();
  await tick();
  expect(calls).toBe(0);
  expect(handoff.peek(id)).toBeUndefined();
});

test.each(["logout", "owner", "session"] as const)(
  "%s retires a partial stream, cancels its reader and prevents stale citations",
  async (boundary) => {
    const { handoff, adopt } = await setup();
    const chat = createFolderChat(id, handoff);
    chat.activate();
    cleanups.push(chat.retire);
    await tick();
    let cancelled = 0;
    const body = new ReadableStream<Uint8Array>({
      start: (controller) => {
        controller.enqueue(
          encoder.encode(
            event("answer", {
              text: "Provisional",
            }),
          ),
        );
      },
      cancel: () => {
        cancelled++;
      },
    });
    mock(
      async () =>
        new Response(body, {
          headers: {
            "Content-Type": "text/event-stream",
          },
        }),
    );
    const request = chat.submit("Question");
    await tick();
    expect(chat.getSnapshot().exchanges[0].answer).toBe("Provisional");
    expect(chat.getSnapshot().exchanges[0].citations).toEqual([]);

    if (boundary === "logout") {
      useAuthStore.getState().update({
        status: "unauthenticated",
        user: null,
        accessToken: null,
      });
    }

    if (boundary === "owner") {
      await adopt();
    }

    if (boundary === "session") {
      coordination.sessionVersion++;
      useAuthStore.getState().update({
        persistence: "available",
      });
    }

    await request;
    expect(chat.getSnapshot().exchanges).toEqual([]);
    expect(cancelled).toBeGreaterThan(0);
    expect(body.locked).toBe(false);
  },
);

test.each([
  event("answer", {
    text: "Partial",
  }),
  event("citations", {
    citations,
  }),
  event("answer", {
    text: "Partial",
  }) +
    event("error", {
      code: "GENERATION_FAILED",
      error: "Generation failed.",
    }),
  completed() +
    event("done", {
      status: "completed",
    }),
  "event: answer\ndata: {bad}\n\n",
  event("done", {
    status: "completed",
  }),
])(
  "partial/malformed/terminal failure never publishes successful citations: %s",
  async (wire) => {
    const { handoff } = await setup();
    const chat = createFolderChat(id, handoff);
    chat.activate();
    cleanups.push(chat.retire);
    await tick();
    mock(async () => response(wire));
    expect(await chat.submit("Question")).toBe(false);
    const answer = chat.getSnapshot().exchanges[0];
    expect(answer.status).toBe("error");
    expect(answer.citations).toEqual([]);
    expect(answer.answer).toBe("");
  },
);

test.each([
  [401, "UNAUTHORIZED", "Authentication required."],
  [404, "FOLDER_NOT_FOUND", "Folder not found."],
  [
    409,
    "FOLDER_SCOPE_LIMIT_EXCEEDED",
    "This folder contains too many eligible files.",
  ],
  [
    413,
    "GENERATION_INPUT_LIMIT_EXCEEDED",
    "This question requires more source context than Atlas supports.",
  ],
  [502, "GENERATION_FAILED", "Generation failed."],
  [503, "RETRIEVAL_FAILED", "Retrieval failed."],
] as const)(
  "HTTP %i stays a structured error without fallback",
  async (status, code, error) => {
    const { handoff } = await setup();
    const chat = createFolderChat(id, handoff);
    chat.activate();
    cleanups.push(chat.retire);
    await tick();
    mock(async () =>
      Response.json(
        {
          code,
          error,
        },
        {
          status,
        },
      ),
    );
    expect(await chat.submit("Question")).toBe(false);
    const state = chat.getSnapshot();
    expect(state.exchanges[0].error).toBe(error);
    expect(state.exchanges[0].httpFailure).toEqual({
      status,
      code,
    });
    expect(state.exchanges[0].citations).toEqual([]);
    expect(state.unavailable).toBe(status === 404);
  },
);

test("folder fallback and fragmented UTF-8 use the shared native transport", async () => {
  await setup();
  const session = createAskSession();
  const fallback =
    "I don't have enough information in this folder to answer that.";
  let calls = 0;
  mock(async () => {
    const wire = encoder.encode(
      completed(calls++ === 0 ? fallback : "Café", []),
    );

    return new Response(
      new ReadableStream<Uint8Array>({
        start: (controller) => {
          wire.forEach((byte) => controller.enqueue(Uint8Array.of(byte)));
          controller.close();
        },
      }),
      {
        headers: {
          "Content-Type": "text/event-stream",
        },
      },
    );
  });
  session.setScope({
    kind: "folder",
    id,
  });
  await session.submit("No evidence");
  expect(session.getSnapshot()).toMatchObject({
    status: "success",
    answer: fallback,
    citations: [],
  });
  await session.submit("Accented text");
  expect(session.getSnapshot().answer).toBe("Café");
  session.reset();
});

test("changing target kind for the same UUID retires the old request and preserves File body semantics", async () => {
  await setup();
  const session = createAskSession();
  const paths: string[] = [];
  const bodies: unknown[] = [];
  mock(async (input, init) => {
    paths.push(String(input));
    bodies.push(JSON.parse(String(init?.body)));

    return response(completed());
  });
  session.setScope(id);
  await session.submit("File question");
  session.setScope({
    kind: "folder",
    id,
  });
  expect(session.getSnapshot().status).toBe("idle");
  await session.submit("Folder question");
  expect(paths.map((path) => new URL(path).pathname)).toEqual([
    `/files/${id}/ask`,
    `/folders/${id}/ask`,
  ]);
  expect(bodies).toEqual([
    {
      question: "File question",
    },
    {
      question: "Folder question",
    },
  ]);
  session.reset();
});

test("fresh visit lifetimes have no replay state and stay idle until explicit submission", async () => {
  const { handoff } = await setup();
  let calls = 0;
  mock(async () => {
    calls++;

    return response(completed());
  });

  for (let visit = 0; visit < 3; visit++) {
    const fresh = createFolderChat(id, createFolderHandoff());
    fresh.activate();
    await tick();
    expect(fresh.getSnapshot().exchanges).toEqual([]);
    expect(fresh.getSnapshot().pending).toBe(false);
    fresh.retire();
  }

  expect(calls).toBe(0);
  const chat = createFolderChat(id, handoff);
  chat.activate();
  cleanups.push(chat.retire);
  await tick();
  expect(await chat.submit("Explicit action")).toBe(true);
  expect(calls).toBe(1);
});

test("a late HTTP denial cannot hide metadata or state in a successor visit", async () => {
  const { handoff } = await setup();
  const old = createFolderChat(id, handoff);
  old.activate();
  await tick();
  let finish!: (response: Response) => void;
  mock(
    async () =>
      new Promise<Response>((resolve) => {
        finish = resolve;
      }),
  );
  const request = old.submit("Old question");
  await tick();
  old.retire();
  const next = createFolderChat(other, handoff);
  next.activate();
  cleanups.push(next.retire);
  finish(
    Response.json(
      {
        code: "FOLDER_NOT_FOUND",
        error: "Folder not found.",
      },
      {
        status: 404,
      },
    ),
  );
  await request;
  expect(old.getSnapshot().unavailable).toBe(false);
  expect(next.getSnapshot()).toEqual({
    exchanges: [],
    pending: false,
    unavailable: false,
  });
});
