import { folderSession, currentFolderSession } from "@services/folder/session";

import { askFormSchema } from "@schemas/ask/ask";
import { validFolderId } from "@utils/folder/folder";

export interface PendingQuestion {
  readonly folderId: string;
  readonly question: string;
}

export interface FolderHandoff {
  prepare(folderId: string, question: string): PendingQuestion | undefined;
  peek(folderId: string): PendingQuestion | undefined;
  consume(entry: PendingQuestion): string | undefined;
  discard(entry?: PendingQuestion): void;
  move(from: string | undefined, to: string): void;
}

/** One pending question, owned by a Drive mount and the existing auth lease. */
export const createFolderHandoff = (): FolderHandoff => {
  let pending: PendingQuestion | undefined;
  let owner: ReturnType<typeof folderSession>;
  let arrived = false;

  const discard = (entry?: PendingQuestion) => {
    if (entry && entry !== pending) {
      return;
    }

    pending = undefined;
    owner = undefined;
    arrived = false;
  };

  const prepare = (folderId: string, question: string) => {
    const form = askFormSchema.safeParse({
      question,
    });
    const lease = folderSession();

    if (pending && !currentFolderSession(owner)) {
      discard();
    }

    if (pending || !lease || !validFolderId(folderId) || !form.success) {
      return undefined;
    }

    owner = lease;
    arrived = false;
    pending = Object.freeze({
      folderId,
      question: form.data.question,
    });

    return pending;
  };

  const peek = (folderId: string) => {
    if (!currentFolderSession(owner)) {
      discard();
    }

    return arrived && pending?.folderId === folderId ? pending : undefined;
  };

  const consume = (entry: PendingQuestion) => {
    if (peek(entry.folderId) !== entry) {
      return undefined;
    }

    const question = entry.question;
    discard(entry);

    return question;
  };

  const move = (from: string | undefined, to: string) => {
    if (!pending) {
      return;
    }

    const source = `/drive/${pending.folderId}`;
    const normalize = (path?: string) => path?.replace(/\/$/, "").toLowerCase();

    if (
      !arrived &&
      currentFolderSession(owner) &&
      normalize(from) === source &&
      normalize(to) === `${source}/chat`
    ) {
      arrived = true;

      return;
    }

    discard();
  };

  return {
    prepare,
    peek,
    consume,
    discard,
    move,
  };
};
