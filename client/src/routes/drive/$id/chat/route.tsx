import { createFileRoute } from "@tanstack/react-router";

import FolderChatPanel from "@components/Folder/FolderChatPanel";

function FolderChatPage() {
  const { id } = Route.useParams();

  return <FolderChatPanel folderId={id.toLowerCase()} />;
}

export const Route = createFileRoute("/drive/$id/chat")({
  component: FolderChatPage,
});
