import { useContext } from "react";

import { FolderAskContext } from "@providers/ask/folderAskProvider";

export default function useFolderHandoff() {
  const handoff = useContext(FolderAskContext);

  if (!handoff) {
    throw new Error("Folder Ask requires its Drive provider.");
  }

  return handoff;
}
