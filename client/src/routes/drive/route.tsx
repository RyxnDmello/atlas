import { createFileRoute, Outlet } from "@tanstack/react-router";

import FolderAskProvider from "@providers/ask/folderAskProvider";

function DriveLayout() {
  return (
    <FolderAskProvider>
      <Outlet />
    </FolderAskProvider>
  );
}

export const Route = createFileRoute("/drive")({
  component: DriveLayout,
});
