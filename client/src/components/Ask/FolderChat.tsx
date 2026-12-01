import useFolderChat from "@hooks/ask/useFolderChat";

import CitationList from "@components/Citations/CitationList";
import QuestionComposer from "@components/Ask/QuestionComposer";

import type { Folder } from "@schemas/folder/folder";

interface FolderChatProps {
  folder: Folder;
}

export default function FolderChat({ folder }: FolderChatProps) {
  const { folderChatState, askFolderQuestion } = useFolderChat(folder.id);

  if (folderChatState.unavailable) {
    return <p role="alert">Folder not found.</p>;
  }

  return (
    <section className="space-y-4">
      <h2 className="text-xl font-semibold">{folder.name}</h2>

      {folder.description && <p>{folder.description}</p>}

      {folderChatState.exchanges.map((exchange) => (
        <article key={exchange.id} className="space-y-3 rounded-lg border p-4">
          <h3 className="font-medium whitespace-pre-wrap wrap-anywhere">
            {exchange.question}
          </h3>

          {exchange.status === "streaming" && (
            <p role="status">Answering… This answer is provisional.</p>
          )}

          {exchange.error && <p role="alert">{exchange.error}</p>}

          {exchange.answer && (
            <p className="whitespace-pre-wrap wrap-anywhere">
              {exchange.answer}
            </p>
          )}

          {exchange.status === "success" && (
            <>
              <p role="status">Answer complete.</p>
              <CitationList citations={exchange.citations} />
            </>
          )}
        </article>
      ))}

      <QuestionComposer
        disabled={folderChatState.pending}
        submit={askFolderQuestion}
      />
    </section>
  );
}
