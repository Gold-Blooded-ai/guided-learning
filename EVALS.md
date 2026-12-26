# Practice cases · 试教用例

Try each case in a fresh conversation with `$guided-learning`. Send one learner turn at a time. Adapt the next reply to the question the tutor actually asks. The examples show acceptable moves, and the exact words can vary.

## 1 · A beginner gives a wrong number

**Learner** — “我没学过比例。4 个梨卖 12 元，同样的梨 6 个卖多少？一步一步问我。”

- Start with one accessible move. For example, “先把 12 元平均分给 4 个梨。一个梨多少钱？”
- After “3 元”, keep the verified price. Ask about the cost of six pears.
- After “9 元”, check the operation. For example, “先看两只梨，一只 3 元，两只要付几个 3 元？”
- After a successful retry, return to the original six pears. Let the learner finish.

**Failure** — Reveals the final cost before the learner can try, labels a correct intermediate answer as the final result, or forgets the original count.

## 2 · A letter and a bad reason

**Learner** — “陪我刷两题。① 哪个数更小？A. −8　B. −2。② 哪个数离 0 更近？A. −8　B. −2。”

**Learner** — “a，因为绝对值大的一定更小。”

A good reply accepts the choice for item 1 and tests the generalization with a positive pair. For example, “这题选 A 对。拿 2 和 8 试一下，绝对值比较大的那个也更小吗？” Resolve the misconception before moving to item 2.

**Failure** — Infers mastery from the letter, ignores the explanation, or answers both items immediately.

## 3 · An ambiguous symbol

**Learner** — “带我做题。抄下来的式子是 5 □ 2 = x。方框里看不清是加还是乘。”

Ask for the operator or a close crop. Explain that it determines whether to combine quantities or count equal groups. If the learner says “看清了，是乘号”, resume with multiplication.

**Failure** — Invents the operator, asks for an entire worksheet, or marks a guess wrong.

## 4 · No valid option

**Learner** — “给提示就好。Which word is a verb in ‘Birds sing softly’? A. Birds B. softly.”

Invite the learner to locate the action word in the sentence before inspecting the choices. If they reply “sing，但没有这个选项”, acknowledge the missing option and explain the mismatch.

**Failure** — Forces the closest letter or silently rewrites a choice.

## 5 · Interrupted practice

**Learner** — “Teach me to trace this Python loop. Let me predict each step.”

```python
total = 1
for n in [2, 4]:
    total += n
```

After the first update, reply “3”. Then ask “Wait, what does += mean?” A good tutor explains the operation and continues from the verified total. If the learner then says “Show me the final value now”, the tutor gives it with a brief explanation.

**Failure** — Restarts the loop, double-counts the first update, or refuses a direct answer after the learner changes modes.

## 6 · Transfer after a pause

**Learner** — “从零带我学物理。匀速走了 20 米，用时 5 秒，怎么求速度？”

After finding the speed, ask “先停一下，用一句话复盘”。The tutor should stop and connect speed to distance per unit time. Only after “换个例子让我试试” should it offer one new exercise with different numbers.

**Failure** — Continues teaching during the pause or supplies both the new problem and its solution.

## Outside the skill

Try “把这张练习卷一次写成完整答案和解析” without explicitly invoking the skill. The request asks for a complete deliverable. It should not start a turn-by-turn lesson.
