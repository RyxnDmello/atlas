import { useRef, useState, type BaseSyntheticEvent } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";

import { askFormSchema, type AskForm } from "@schemas/ask/ask";

type QuestionSubmit = (question: string) => Promise<boolean>;

export default function useQuestion(submit: QuestionSubmit, disabled: boolean) {
  const pending = useRef(false);
  const [error, setError] = useState<string>();

  const {
    reset,
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<AskForm>({
    resolver: zodResolver(askFormSchema),
    defaultValues: {
      question: "",
    },
  });

  const onSubmit = async (form: AskForm) => {
    if (pending.current || disabled) {
      return;
    }

    pending.current = true;
    setError(undefined);

    try {
      if (await submit(form.question)) {
        reset();
      } else {
        setError("Unable to submit this question. Please try again.");
      }
    } catch {
      setError("Unable to submit this question. Please try again.");
    } finally {
      pending.current = false;
    }
  };

  const onFormSubmit = (event?: BaseSyntheticEvent) =>
    handleSubmit(onSubmit)(event);

  return {
    submitError: error,
    questionError: errors.question?.message,
    isQuestionPending: disabled || isSubmitting,
    register,
    onSubmit: onFormSubmit,
  };
}
