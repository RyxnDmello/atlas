import useFolderQuestion from "@hooks/ask/useFolderQuestion";

import QuestionComposer from "@components/Ask/QuestionComposer";

interface FolderComposerProps {
  folderId: string;
}

export default function FolderComposer({ folderId }: FolderComposerProps) {
  const { submitFolderQuestion } = useFolderQuestion(folderId);

  return (
    <section className="space-y-3">
      <h2 className="text-lg font-semibold">Ask this folder</h2>
      <QuestionComposer submit={submitFolderQuestion} />
    </section>
  );
}
