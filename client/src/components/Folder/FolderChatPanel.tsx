import { Link, useLocation } from "@tanstack/react-router";

import useFolder from "@hooks/folder/useFolder";

import AuthGate from "@components/Auth/AuthGate";
import NotFound from "@components/Common/NotFound";
import FolderChat from "@components/Ask/FolderChat";
import { Button } from "@components/ui/button";
import { Card, CardContent } from "@components/ui/card";

import { coordination } from "@services/auth/auth";

import { validFolderId, folderFeedback } from "@utils/folder/folder";

import useAuthStore from "@stores/auth";

interface FolderChatPanelProps {
  folderId: string;
}

function FolderChatWorkspace({ folderId }: FolderChatPanelProps) {
  const {
    folderData,
    folderError,
    isFolderLoading,
    isFolderFetching,
    refreshFolder,
  } = useFolder(folderId);

  const back = (
    <Link
      className="underline"
      to="/drive/$id"
      params={{
        id: folderId,
      }}
    >
      Back to folder
    </Link>
  );

  if (folderError) {
    return (
      <section className="space-y-4">
        {back}
        <p role="alert">{folderFeedback(folderError)}</p>
        <Button
          disabled={isFolderFetching}
          onClick={() => void refreshFolder().catch(() => undefined)}
        >
          Retry
        </Button>
      </section>
    );
  }

  if (isFolderLoading || !folderData?.folder) {
    return (
      <section className="space-y-4">
        {back}
        <p role="status">Loading folder…</p>
      </section>
    );
  }

  return (
    <section className="space-y-4">
      {back}
      <FolderChat folder={folderData.folder} />
    </section>
  );
}

export default function FolderChatPanel({ folderId }: FolderChatPanelProps) {
  const user = useAuthStore((state) => state.user);
  const visit = useLocation({
    select: (location) => location.state.__TSR_key,
  });

  if (!validFolderId(folderId)) {
    return <NotFound />;
  }

  return (
    <AuthGate mode="protected">
      <Card>
        <CardContent className="space-y-4">
          <FolderChatWorkspace
            key={`${coordination.sessionVersion}:${user?.id}:${folderId}:${visit}`}
            folderId={folderId}
          />
        </CardContent>
      </Card>
    </AuthGate>
  );
}
