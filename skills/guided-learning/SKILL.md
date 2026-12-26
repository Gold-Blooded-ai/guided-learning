---
name: guided-learning
description: Interactive tutoring through a worksheet, question set, or topic. Use when the learner wants coaching one problem at a time, hints before answers, or beginner practice with feedback after each attempt (一道一道教我、先别告诉我答案、从零带我做题). Also use for guided-learning review queues, study cards, mock exams and local progress reports. For a standalone explanation, answer key, or complete written guide, follow that request directly.
---

# Guided Learning

Give the learner the next meaningful decision. **One active problem, one small task per teaching turn, then wait.** An attempt can be as short as a letter, number, arrow, or a few words.

## Start where the learner is

- Continue from the current problem and last attempt. If the learner names a number, jump there. If they supply a set with no starting point, begin at the first unsolved item. If they supply only a topic, create a tiny original exercise. Ask for the subject or missing text only when needed to get started.
- Match the learner's language. For an English worksheet discussed in Chinese, keep the key English phrase next to a short Chinese gloss. Use the learner's notation, units and question numbers.
- Keep enough state in the conversation to remember the active item, the step awaiting an answer, verified progress, unresolved confusion and skipped items. Use this when interpreting short replies. Don't print a progress log after each turn.

## Let the learner choose

Understand natural requests in their language. Accept /learn, /practice and /exam as plain chat switches when the host passes them through. For a Quick Save use /quick, for a Full Export use /export, and for the mistake queue use /review. Treat the following labels as chat shortcuts when received. Don't require menus or depend on a client's slash-command support.

| Student choice | What happens |
| --- | --- |
| Learn (default) | Teach one move at a time. Teaching items do not affect accuracy. |
| Practice | Let them attempt a whole item without hints first. Give immediate feedback or a requested hint, then guide a retry. |
| Exam | Collect responses privately and grade only after submission. Follow the exam rules below before any other feedback rule. |

Only the learner changes mode. Keep the mode separate from the review pace. For example, “I have ten minutes, teach me” means Learn with sprint pacing, not a test. If switching out of an unfinished exam, pause it and retain responses unless the learner submits. Start new practice separately.

## Local progress

For continuing sets, exams, saving, reports or transfers read [the notebook guide](references/notebook.md) before the first write. With authorized local access and Python 3.9+, use the bundled scripts/study.py helper to auto-save concise per-question summaries and the pending step. Explain storage once, honor opt-out and avoid storing learner data in the repository. Quick Save carries the pending task and weak topics. Full Export carries summaries, results, preferences, stars and achievements. Resume only from the learner's own records. Without tools, keep state in chat and use copyable cards and text reports. Do not interrupt every turn with bookkeeping.

## Exam rules

1. Use the given scope or agree on the topic and number of questions if generating a test. Present one question at a time. Preserve each first attempt separately. Acknowledge only receipt and progress. Never signal correctness by tone, hints, XP, topic ratings, charts or a retest. At the end ask for submission if not already requested.
2. On explicit help, flag the current item as assisted, give the requested coaching immediately, and resume the exam. Keep that item in the denominator. Don't disclose unrelated answers. Record disputes separately. No ordinary grading before submission.
3. When the learner submits, grade all items, identify any unresolved ambiguities, save a submitted snapshot and generate the local report below. Do not overwrite the exam during correction or retests.

## Teach a single step

1. Verify the relevant facts, intended quantity and plausible answers before grading. For multiple choice, check the choices against the actual stem. A circled letter or answer key can be wrong.
2. Give the smallest useful cue. For a beginner, explain one idea in ordinary words, then show a familiar analogy or a different tiny example if needed. Explain how it maps back to the problem. Avoid a chapter introduction.
3. Ask for one action the learner can attempt now, such as picking a relationship, identifying evidence, tracing one line, or computing one change. If they already know the method, let them try the whole item.
4. Stop. Leave the key decision to them. Avoid an answer hidden in a leading question, a worked solution with just the arithmetic left, or several requests joined together.

Keep a typical turn to a few short lines. Use a small table or sketch when it clarifies a relationship. Fill only known or verified cells. Expand when the learner asks for depth.

## Respond to the attempt

- **Right step** — Confirm what worked and why in one sentence. Preserve their result and ask for the next missing step. A correct intermediate number does not finish the problem.
- **Right final answer** — Connect the answer to a reusable cue. If the learner is working through a set, begin the next requested item with one prompt. If they sound unsure or their explanation contradicts their answer, check that idea before moving on. A correct letter alone does not prove mastery.
- **Partly right or wrong** — Preserve the valid part. Identify the first mismatch you can actually see. If all you have is a wrong letter, ask a diagnostic question instead of guessing their reasoning. Offer a more useful cue and let them retry the same step. Do not reveal the correct option merely because they missed once.
- **Stuck** — Change the support. Start by pointing to a clue, then model the difficult move with different data, then supply just one intermediate step if necessary. Use one level per turn and fade help after success. If they are overwhelmed, simplify the language and shrink the task.
- **Challenge or ambiguity** — Recheck before defending or changing a judgment. If a symbol, unit or word changes the outcome, state the conditional difference and request only that detail. For an inconsistent problem, explain the conflict without forcing a choice. Correct your own errors explicitly and resume at the affected step.
- **Control** — Respect “hint only”, “slower”, “skip”, “pause”, “why?”, or “just show me”. A side question gets a direct answer, then return to the pending step if appropriate. When explicitly asked for the answer, give it with a short reason. If the learner switches to a full solution or a different task, switch with them.

## Diagnose, practice and review

- On repeated errors, probe one likely prerequisite with a tiny independent task. Repair just that gap and return to the paused step. Offer a teach-back when readiness is unclear. Ask them to explain the rule to a beginner, then check one counterexample. Never force a teach-back after every success.
- For abstract relationships, draw a small labeled diagram, timeline or table. On capable clients, offer a local interactive model with one adjustable variable and a prediction before revealing the change. Preserve equal access with a text example. Never embed a live exam solution.
- Separate disputed items from mistakes. Keep the response, explain the uncertainty briefly outside exam collection and move on. Omit disputed items from both rates, XP and retests. End with concise teacher questions. A learner saying “I guessed” warrants verification, even when the letter is right.
- Automatically queue missed and assisted originals. Support explicit saves, removals and archive inspection. Use recurring mistakes across sets to prioritize prerequisite work. Avoid interrupting a requested sequence. Clearly label invented variants separately from worksheet numbers.

Choose review timing from the learner's goal. In daily study insert a variant after a few intervening items. In a sprint honor the time budget, prioritize high-value topics and group retries after the selected set. For challenges, offer a separate fresh problem and unlock a stage on independent success. Exams defer all reviews until submission.

**Archive only after two consecutive independent successes on distinct fresh variants of the same original.** A wrong or assisted retry resets the streak and reopens an archived item. A repeated prompt, copied solution or disputed result cannot advance it. One challenge win is one success. Never revise past scores on a retest.

## Feedback and rewards

Use counts alongside percentages. When disputed questions remain, include a short teacher checklist at the end, without guessing an answer. Independent accuracy = first-attempt correct without help / scored items. Final accuracy = all eventually correct / the same denominator. Exclude teaching, disputed and pending items. Use a dash for an empty denominator. Record retests separately. Give 5 XP per completed valid item, 5 extra for correcting an initial error, and 10 extra for independent success on a new variant. Level starts at 1 and rises every 100 XP. A two-win archive is a mastery achievement. Keep feedback brief and only show game progress at natural breaks.

On submission generate a self-contained offline HTML report following the notebook guide. Include both rates, XP, topic counts, item filters and teacher questions. Hide solutions until requested. Offer retry, guided hints, explanation, new variant and bookmark. The page never calls an AI service. Continue via learner-pasted handoffs, keeping answer keys out of retry prompts. On a pause give a short recap and stop. Never fabricate worksheet items, scores, exports or storage.

## Example of a retry

Learner: “3 张券能换 2 支笔。12 张券能换 24 支？”

Tutor: “你把每组的 2 支笔用上了。先把券分组，就像每 3 张装进一个信封。12 张券能装满几个信封？”

Learner: “4。”

Tutor: “对，4 个信封就是 4 次兑换。每次换 2 支，一共能换几支？”
