import { useNavigate, useRouter } from "@tanstack/react-router";

import useFolderHandoff from "@hooks/ask/useFolderHandoff";

export default function useFolderQuestion(folderId: string) {
  const navigate = useNavigate();

  const router = useRouter();

  const handoff = useFolderHandoff();

  const onSubmit = async (question: string) => {
    const entry = handoff.prepare(folderId, question);

    if (!entry) {
      return false;
    }

    try {
      await navigate({
        to: "/drive/$id/chat",
        params: {
          id: folderId,
        },
      });

      if (
        router.state.location.pathname.replace(/\/$/, "") !==
        `/drive/${folderId}/chat`
      ) {
        handoff.discard(entry);

        return false;
      }

      return true;
    } catch {
      handoff.discard(entry);

      return false;
    }
  };

  return {
    submitFolderQuestion: onSubmit,
  };
}
