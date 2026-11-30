import { useRouter } from "@tanstack/react-router";
import { useEffect, useState, useSyncExternalStore } from "react";

import useFolderHandoff from "@hooks/ask/useFolderHandoff";

import { createFolderChat } from "@services/ask/folderChat";

export default function useFolderChat(folderId: string) {
  const router = useRouter();

  const handoff = useFolderHandoff();

  const [chat] = useState(() => createFolderChat(folderId, handoff));

  const state = useSyncExternalStore(
    chat.subscribe,
    chat.getSnapshot,
    chat.getSnapshot,
  );

  useEffect(() => {
    chat.activate();

    const unsubscribe = router.subscribe("onBeforeNavigate", (event) => {
      if (event.hrefChanged) {
        chat.retire();
      }
    });

    return () => {
      unsubscribe();
      chat.retire();
    };
  }, [chat, router]);

  return {
    folderChatState: state,
    askFolderQuestion: chat.submit,
  };
}
