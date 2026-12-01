import { afterEach, expect, test } from "bun:test";
import { renderToString } from "react-dom/server";
import {
  createRouter,
  createMemoryHistory,
  RouterContextProvider,
} from "@tanstack/react-router";

import "../auth/environment";

import useQuestion from "@hooks/ask/useQuestion";
import useFolderQuestion from "@hooks/ask/useFolderQuestion";

import { createFolderHandoff } from "@services/ask/handoff";
import { coordination } from "@services/auth/auth";
import http from "@services/http/axios";

import { FolderAskContext } from "@providers/ask/folderAskProvider";

import useAuthStore from "@stores/auth";

import { routeTree } from "../../../src/routeTree.gen";
import { harness, id, renderHook } from "../folder/fixtures";

const original = useAuthStore.getState();
const context = {
  ...coordination,
};
const adapter = http.defaults.adapter;
const cleanups: (() => void)[] = [];

afterEach(() => {
  cleanups.splice(0).forEach((close) => close());
  Object.assign(coordination, context);
  useAuthStore.setState(original);
  http.defaults.adapter = adapter;
});

test.each(["throw", "superseded"] as const)(
  "navigation %s returns failure and leaves no reusable handoff",
  async (failure) => {
    const fixture = await harness();
    cleanups.push(fixture.close);
    const handoff = createFolderHandoff();
    const router = createRouter({
      routeTree,
      history: createMemoryHistory({
        initialEntries: [`/drive/${id}`],
      }),
      isServer: true,
    });
    router.navigate = async () => {
      if (failure === "throw") {
        throw new Error("Synthetic navigation failure");
      }
    };
    let hook!: ReturnType<typeof useFolderQuestion>;

    function Probe() {
      hook = useFolderQuestion(id);

      return null;
    }

    renderToString(
      <RouterContextProvider router={router}>
        <FolderAskContext.Provider value={handoff}>
          <Probe />
        </FolderAskContext.Provider>
      </RouterContextProvider>,
    );
    expect(await hook.submitFolderQuestion("Question")).toBe(false);
    handoff.move(`/drive/${id}`, `/drive/${id}/chat`);
    expect(handoff.peek(id)).toBeUndefined();
    expect(handoff.prepare(id, "New explicit attempt")).toBeDefined();
  },
);

test("RHF/Zod blocks blanks, trims a valid draft and preserves it when submission fails", async () => {
  const fixture = await harness();
  cleanups.push(fixture.close);
  const submitted: string[] = [];
  const form = renderHook(
    () =>
      useQuestion(async (question) => {
        submitted.push(question);

        return false;
      }, false),
    fixture.cache,
  );
  await form.onSubmit();
  expect(submitted).toEqual([]);
  await form.register("question").onChange({
    target: {
      name: "question",
      value: "  Retry this draft  ",
    },
    type: "change",
  });
  await form.onSubmit();
  await form.onSubmit();
  expect(submitted).toEqual(["Retry this draft", "Retry this draft"]);
});

test("form duplicate and disabled submissions cannot overlap", async () => {
  const fixture = await harness();
  cleanups.push(fixture.close);
  let complete!: (result: boolean) => void;
  let calls = 0;
  const form = renderHook(
    () =>
      useQuestion(async () => {
        calls++;

        return new Promise<boolean>((resolve) => {
          complete = resolve;
        });
      }, false),
    fixture.cache,
  );
  await form.register("question").onChange({
    target: {
      name: "question",
      value: "Question",
    },
    type: "change",
  });
  const first = form.onSubmit();
  await new Promise<void>((resolve) => setTimeout(resolve, 0));
  await form.onSubmit();
  expect(calls).toBe(1);
  complete(true);
  await first;
  await form.onSubmit();
  expect(calls).toBe(1);
  const disabled = renderHook(
    () =>
      useQuestion(async () => {
        calls++;

        return true;
      }, true),
    fixture.cache,
  );
  await disabled.register("question").onChange({
    target: {
      name: "question",
      value: "Disabled",
    },
    type: "change",
  });
  await disabled.onSubmit();
  expect(calls).toBe(1);
});
