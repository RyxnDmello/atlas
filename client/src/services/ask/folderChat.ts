import {
  createAskSession,
  idle,
  type AskState,
  type AskListener,
} from "@services/ask/askSession";
import { onAuthBoundary } from "@services/auth/auth";
import { folderSession, currentFolderSession } from "@services/folder/session";
import type { FolderHandoff } from "@services/ask/handoff";

import { askFormSchema } from "@schemas/ask/ask";

export interface FolderExchange extends AskState {
  id: number;
  question: string;
}

export interface FolderChatState {
  exchanges: FolderExchange[];
  pending: boolean;
  unavailable: boolean;
}

const empty: FolderChatState = {
  exchanges: [],
  pending: false,
  unavailable: false,
};

/** Presentation-only visit history; every exchange sends one independent question. */
export const createFolderChat = (folderId: string, handoff: FolderHandoff) => {
  const owner = folderSession();
  const entry = handoff.peek(folderId);
  const initial: FolderChatState = entry
    ? {
        exchanges: [
          {
            ...idle,
            id: 0,
            question: entry.question,
          },
        ],
        pending: true,
        unavailable: false,
      }
    : empty;

  let state = initial;
  let active = true;
  let started = false;
  let busy = false;
  let version = 0;
  let nextId = 1;
  let exchange: number | undefined;
  let unbind: (() => void) | undefined;
  let unsubscribe: (() => void) | undefined;
  const listeners = new Set<AskListener>();

  const current = () => active && currentFolderSession(owner);
  const transport = createAskSession({
    current,
  });

  const publish = (next: FolderChatState) => {
    state = next;
    listeners.forEach((listener) => listener());
  };

  const getSnapshot = () => (current() ? state : empty);

  const subscribe = (listener: AskListener) => {
    listeners.add(listener);

    return () => {
      listeners.delete(listener);
    };
  };

  const update = () => {
    if (!current() || exchange === undefined) {
      return;
    }

    const answer = transport.getSnapshot();
    const denied =
      answer.httpFailure?.status === 404 &&
      answer.httpFailure.code === "FOLDER_NOT_FOUND";

    publish({
      ...state,
      unavailable: state.unavailable || denied,
      exchanges: state.exchanges.map((item) =>
        item.id === exchange
          ? {
              id: item.id,
              question: item.question,
              ...answer,
            }
          : item,
      ),
    });
  };

  const start = async (question: string, transferred = false) => {
    const form = askFormSchema.safeParse({
      question,
    });

    if (!current() || busy || state.unavailable || !form.success) {
      return false;
    }

    busy = true;
    exchange = transferred ? 0 : nextId++;
    const request = version;

    publish({
      ...state,
      pending: true,
      exchanges: transferred
        ? state.exchanges
        : [
            ...state.exchanges,
            {
              ...idle,
              id: exchange,
              question: form.data.question,
            },
          ],
    });

    await transport.submit(form.data.question);

    if (current() && version === request) {
      exchange = undefined;
      busy = false;
      publish({
        ...state,
        pending: false,
      });
    }

    return (
      current() &&
      version === request &&
      transport.getSnapshot().status === "success"
    );
  };

  const submit = async (question: string) => {
    if (state.pending) {
      return false;
    }

    return start(question);
  };

  const retire = () => {
    active = false;
    version++;
    exchange = undefined;
    busy = false;
    unbind?.();
    unsubscribe?.();
    unbind = undefined;
    unsubscribe = undefined;
    transport.setScope(undefined);
    publish(empty);

    // Effect replay reactivates synchronously; a real departure retires the handoff.
    queueMicrotask(() => {
      if (!active && entry) {
        handoff.discard(entry);
      }
    });
  };

  const activate = () => {
    unbind?.();
    unsubscribe?.();
    active = true;
    const activation = ++version;

    transport.setScope({
      kind: "folder",
      id: folderId,
    });
    unsubscribe = transport.subscribe(update);
    unbind = onAuthBoundary(() => {
      if (entry) {
        handoff.discard(entry);
      }

      retire();
    });

    if (!started && entry && handoff.peek(folderId) === entry && current()) {
      publish(initial);
    }

    // Consume after effect setup/cleanup replay, never during render.
    queueMicrotask(() => {
      if (!current() || activation !== version || started) {
        return;
      }

      started = true;
      const question = entry ? handoff.consume(entry) : undefined;

      if (question) {
        void start(question, true);
      } else if (entry && state.pending && !busy) {
        publish(empty);
      }
    });
  };

  return {
    activate,
    retire,
    submit,
    subscribe,
    getSnapshot,
  };
};
