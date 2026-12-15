"use client";

import { useState, type ReactNode } from "react";
import { ArrowRight, CheckCircle2, RotateCcw, Trophy, XCircle } from "lucide-react";
import type { PracticeQuestion } from "@/lib/content/schema";
import { answersMatch } from "@/lib/content/answers";
import { cn } from "@/lib/utils";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { AskVedaButton } from "@/components/code/CodeRunner";
import { askVeda } from "@/lib/veda/client";
import { useTopic } from "./TopicContext";
import { InlineText } from "./InlineText";

const TYPE_LABEL: Record<PracticeQuestion["type"], string> = {
  mcq: "Multiple choice",
  output: "Predict the output",
  fill: "Fill in the blank",
};

type Answer = { given: string; correct: boolean };

function QuestionCard({
  q,
  index,
  code,
  answered,
  onSubmit,
  onNext,
  isLast,
}: {
  q: PracticeQuestion;
  index: number;
  code: ReactNode;
  answered?: Answer;
  onSubmit: (given: string) => void;
  onNext: () => void;
  isLast: boolean;
}) {
  const [value, setValue] = useState("");
  const name = `practice-${index}`;

  const submit = () => {
    if (!answered && value.trim()) onSubmit(value);
  };

  const onKeyDown = (e: React.KeyboardEvent) => {
    if (answered) {
      if (e.key === "Enter" && !(e.target instanceof HTMLButtonElement)) {
        e.preventDefault();
        onNext();
      }
      return;
    }
    if (q.type === "mcq" && e.key === "Enter" && !(e.target instanceof HTMLButtonElement)) {
      e.preventDefault();
      submit();
      return;
    }
    if (q.type === "mcq" && q.options && /^[1-4]$/.test(e.key) && !(e.target instanceof HTMLInputElement && e.target.type === "text")) {
      const opt = q.options[Number(e.key) - 1];
      if (opt) setValue(opt);
    }
  };

  return (
    <form
      className="ink space-y-4 rounded-2xl bg-card p-5 shadow-hard-lg sm:p-6"
      onSubmit={(e) => {
        e.preventDefault();
        if (answered) onNext();
        else submit();
      }}
      onKeyDown={onKeyDown}
      aria-labelledby={`${name}-q`}
    >
      <p className="ink-2 inline-block rounded-full bg-highlight px-2.5 text-xs font-bold text-on-accent">{TYPE_LABEL[q.type]}</p>
      <h3 id={`${name}-q`} className="text-xl leading-snug font-bold">
        <InlineText text={q.q} />
      </h3>
      {code}

      {q.type === "mcq" && q.options ? (
        <fieldset disabled={!!answered}>
          <legend className="sr-only">Options (press 1 to {q.options.length} to choose, Enter to submit)</legend>
          <div className="grid gap-2">
            {q.options.map((opt, i) => {
              const chosen = value === opt || answered?.given === opt;
              const isAnswer = answered && opt === q.answer;
              return (
                <label
                  key={opt}
                  className={cn(
                    "ink-2 flex min-h-11 cursor-pointer items-center gap-3 rounded-lg bg-surface px-3 py-2 has-focus-visible:ring-3 has-focus-visible:ring-ring",
                    chosen && !answered && "bg-highlight text-on-accent",
                    isAnswer && "bg-success-soft text-success-text",
                    answered && chosen && !answered.correct && "bg-danger-soft text-danger-text"
                  )}
                >
                  <input
                    type="radio"
                    name={name}
                    value={opt}
                    checked={chosen}
                    onChange={() => setValue(opt)}
                    className="size-4 accent-current"
                  />
                  <kbd className="ink-2 rounded bg-card px-1.5 font-mono text-xs text-foreground">{i + 1}</kbd>
                  <span>{opt}</span>
                </label>
              );
            })}
          </div>
        </fieldset>
      ) : (
        <div>
          <label htmlFor={`${name}-input`} className="text-sm font-bold">
            {q.type === "output" ? "Your predicted output" : "The missing piece (____)"}
          </label>
          {q.type === "output" ? (
            <textarea
              id={`${name}-input`}
              value={answered ? answered.given : value}
              onChange={(e) => setValue(e.target.value)}
              disabled={!!answered}
              rows={2}
              spellCheck={false}
              className="ink-2 mt-1 w-full rounded-md bg-surface p-2 font-mono text-sm"
              onKeyDown={(e) => {
                if (e.key === "Enter" && !e.shiftKey) {
                  e.preventDefault();
                  submit();
                }
              }}
            />
          ) : (
            <Input
              id={`${name}-input`}
              value={answered ? answered.given : value}
              onChange={(e) => setValue(e.target.value)}
              disabled={!!answered}
              autoComplete="off"
              spellCheck={false}
              className="mt-1 font-mono"
            />
          )}
          {q.type === "output" ? <p className="mt-1 text-xs text-muted-foreground">Enter submits, Shift+Enter adds a line.</p> : null}
        </div>
      )}

      <div aria-live="polite">
        {answered ? (
          <div
            className={cn(
              "ink-2 space-y-1 rounded-lg p-3",
              answered.correct ? "bg-success-soft text-success-text" : "bg-danger-soft text-danger-text"
            )}
          >
            <p className="flex items-center gap-2 font-bold">
              {answered.correct ? <CheckCircle2 className="size-5" aria-hidden="true" /> : <XCircle className="size-5" aria-hidden="true" />}
              {answered.correct ? "Correct!" : "Not quite."}
            </p>
            {!answered.correct ? (
              <p>
                Correct answer: <code className="font-mono font-bold whitespace-pre-wrap">{q.answer}</code>
              </p>
            ) : null}
            <p className="text-foreground">
              <InlineText text={q.explain} />
            </p>
          </div>
        ) : null}
      </div>

      <div className="flex justify-end">
        {answered ? (
          <Button type="submit" variant="ink">
            {isLast ? "See my score" : "Next question"} <ArrowRight aria-hidden="true" />
          </Button>
        ) : (
          <Button type="submit" disabled={!value.trim()}>
            Submit
          </Button>
        )}
      </div>
    </form>
  );
}

export function PracticeTab({ questions, codeNodes }: { questions: PracticeQuestion[]; codeNodes: (ReactNode | null)[] }) {
  const { unit, slug, title, actions } = useTopic();
  const [round, setRound] = useState<number[]>(() => questions.map((_, i) => i));
  const [pos, setPos] = useState(0);
  const [roundAnswers, setRoundAnswers] = useState<Record<number, Answer>>({});
  const [best, setBest] = useState<Record<number, boolean>>({});
  const [roundKey, setRoundKey] = useState(0);

  if (!questions.length) return <p>No practice questions yet.</p>;

  const finished = pos >= round.length;
  const answeredCount = Object.keys(roundAnswers).length;
  const score = questions.filter((_, i) => best[i]).length;
  const wrong = questions.map((_, i) => i).filter((i) => !best[i]);

  const submit = (qi: number, given: string) => {
    const correct = answersMatch(given, questions[qi].answer);
    setRoundAnswers((a) => ({ ...a, [qi]: { given, correct } }));
    setBest((b) => ({ ...b, [qi]: b[qi] || correct }));
    actions.recordPractice(unit, slug, qi, correct);
  };

  const restart = (indices: number[]) => {
    setRound(indices);
    setPos(0);
    setRoundAnswers({});
    setRoundKey((k) => k + 1);
  };

  return (
    <div className="mx-auto max-w-3xl space-y-5">
      <div>
        <div className="flex items-center justify-between text-sm font-bold">
          <span>{finished ? "Round complete" : `Question ${pos + 1} of ${round.length}`}</span>
          <span>
            {answeredCount} / {round.length}
          </span>
        </div>
        <div
          className="ink-2 mt-1.5 h-4 overflow-hidden rounded-full bg-surface"
          role="progressbar"
          aria-label="Practice progress"
          aria-valuemin={0}
          aria-valuemax={round.length}
          aria-valuenow={answeredCount}
        >
          <div className="h-full bg-teal transition-[width]" style={{ width: `${(answeredCount / round.length) * 100}%` }} />
        </div>
      </div>

      {finished ? (
        <div className="ink space-y-4 rounded-2xl bg-highlight p-6 text-center text-on-accent shadow-hard-lg" aria-live="polite">
          <Trophy className="mx-auto size-10" aria-hidden="true" />
          <h3 className="text-4xl">
            {score}/{questions.length}
          </h3>
          <p className="font-medium">
            {score === questions.length ? "Perfect score. Try the coding questions next!" : "Nice work. Retry the ones you missed to lock them in."}
          </p>
          <div className="flex flex-wrap justify-center gap-3">
            {wrong.length ? (
              <Button type="button" variant="ink" onClick={() => restart(wrong)}>
                <RotateCcw aria-hidden="true" /> Retry wrong ones ({wrong.length})
              </Button>
            ) : (
              <Button type="button" variant="secondary" onClick={() => restart(questions.map((_, i) => i))}>
                <RotateCcw aria-hidden="true" /> Practise again
              </Button>
            )}
            <AskVedaButton size="sm" label="Ask Veda to quiz me" onClick={() => askVeda({ action: "quiz", text: `Quiz me on ${title}` })} />
          </div>
        </div>
      ) : (
        <QuestionCard
          key={`${roundKey}-${round[pos]}`}
          q={questions[round[pos]]}
          index={round[pos]}
          code={codeNodes[round[pos]]}
          answered={roundAnswers[round[pos]]}
          onSubmit={(given) => submit(round[pos], given)}
          onNext={() => setPos((p) => p + 1)}
          isLast={pos === round.length - 1}
        />
      )}
    </div>
  );
}
