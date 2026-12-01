import { useRouter } from "@tanstack/react-router";
import { createContext, useEffect, useState, type ReactNode } from "react";

import { onAuthBoundary } from "@services/auth/auth";
import { createFolderHandoff, type FolderHandoff } from "@services/ask/handoff";

export const FolderAskContext = createContext<FolderHandoff | undefined>(
  undefined,
);

interface FolderAskProviderProps {
  children: ReactNode;
}

export default function FolderAskProvider({
  children,
}: FolderAskProviderProps) {
  const [handoff] = useState(createFolderHandoff);

  const router = useRouter();

  useEffect(() => {
    const unbind = onAuthBoundary(() => handoff.discard());

    const unsubscribe = router.subscribe("onBeforeNavigate", (event) => {
      handoff.move(event.fromLocation?.pathname, event.toLocation.pathname);
    });

    return () => {
      unbind();
      unsubscribe();
      handoff.discard();
    };
  }, [handoff, router]);

  return (
    <FolderAskContext.Provider value={handoff}>
      {children}
    </FolderAskContext.Provider>
  );
}
