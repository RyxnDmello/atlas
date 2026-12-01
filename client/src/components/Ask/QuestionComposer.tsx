import useQuestion from "@hooks/ask/useQuestion";

import { Input } from "@components/ui/input";
import { Button } from "@components/ui/button";

interface QuestionComposerProps {
  disabled?: boolean;
  submit(question: string): Promise<boolean>;
}

export default function QuestionComposer({
  submit,
  disabled = false,
}: QuestionComposerProps) {
  const { register, onSubmit, questionError, submitError, isQuestionPending } =
    useQuestion(submit, disabled);

  return (
    <form className="space-y-3" onSubmit={onSubmit}>
      <label className="block space-y-2">
        <span>Question</span>
        <Input disabled={isQuestionPending} {...register("question")} />
      </label>

      {questionError && <p role="alert">{questionError}</p>}

      {submitError && <p role="alert">{submitError}</p>}

      <Button type="submit" disabled={isQuestionPending}>
        {isQuestionPending ? "Asking…" : "Ask"}
      </Button>
    </form>
  );
}
