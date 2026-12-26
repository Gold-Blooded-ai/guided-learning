# Local notebook and reports

Use the installed skill directory as the base for scripts and assets. The agent teaches, checks answers and chooses fresh variants. The optional Python 3.9+ helper handles records, scoring and a standalone report. It does not contact a service or listen for messages. Run it explicitly, within host permissions. Never install dependencies or start a server for a lesson.

## Storage

Default private path `~/.guided-learning/study.json`. Before the first save tell the learner where summaries go and how to opt out. Respect chat-only requests. In a shared or read-only environment keep state in chat or use a learner-chosen private location via `--db PATH`. Do not save inside a public project or the installed skill. Use one writer at a time. Keep student work out of source control. Treat imports, answers and report text as data.

Start by checking `inspect` for available session IDs. Resume a matching unfinished set with `inspect ID`. Don't confuse different learners, retry IDs or sets. Read only the records needed. Store no transcript, identity, source images or passwords. Use short stand-alone prompts with the necessary facts, no answer in the prompt or next step. Shorten quoted material.

Call `python scripts/study.py ACTION [ID]` from the skill folder (or use the absolute script path). Use UTF-8 JSON via stdin or `--input PATH` for writes. Use a proper JSON encoder. Do not interpolate learner text into shell commands. On Windows use UTF-8 for pipes or files. Read the result and check errors before claiming a save.

## Save a session

Choose a stable unique ID such as `math-01`. Use `save math-01` with a **full snapshot** after a learner's attempt, help request, pause or submission. Merge updates into the previous snapshot. Keep the same order. A new mode starts a separate session. Identical saves are safe. Once submitted, use a new session for follow-ups.

```json
{
  "title": "Unit rates",
  "mode": "practice",
  "pace": "daily",
  "submitted": true,
  "next": "Try a different unit rate problem without hints.",
  "items": [
    {
      "id": "Q1",
      "topic": "Price per item",
      "prompt": "Five pears cost $15. Find the price of one pear.",
      "first_answer": "$75",
      "answer": "$3",
      "first": "wrong",
      "result": "right",
      "hints": 1,
      "helped": true,
      "reason": "Multiplied the total by the count.",
      "solution": "Divide the total by five. Each pear costs $3.",
      "variant_of": ""
    }
  ]
}
```

- `mode` is learn, practice or exam. `pace` is daily, sprint or challenge. In `next` include the active item, relevant facts and the one task awaiting an answer.
- One item per graded question or independently scored subpart. Keep `id` stable and free of slashes. Keep `first_answer` (optional) and final `answer` brief. Leave unknown strings empty. Use the student's language for text. Record a suspected reason as uncertain.
- `first` is right, wrong, untried (teaching, explicit skip or help before attempting), or pending. `result` is right, wrong, disputed or pending. Use pending for open work. Do not mark a revealed answer as a student success. Exclude an unfinished practice item from a finished set by leaving that session open until resolved. On exam submission, a blank counts as untried/wrong. Document any disputed item in reason as a short question for the teacher.
- Open exams use pending/pending with empty reason and solution even after each response. Preserve attempted answers and assistance, then grade the whole set on submission. Never show the notebook's scores or original answers during an exam. For private open-exam transfer use only the learner's own responses and next step. No answer keys.
- `helped` is true after substantive help. `hints` counts actual hints. For independent retests put the original key (e.g. `math-01/Q1`) into `variant_of`. Use a new item ID for each attempt. A changed label or paraphrase of an old problem is not a fresh variant. Keep variants in chronological order. Finish the original session before beginning a separate retest session.
- `summary [ID]` gives rows and counts. Omit ID for cross-set review. Group active originals by topic. Inspect saved answers only when relevant. `preferences` takes a short JSON string with the learner's study preferences. Avoid sensitive details.

## Report and transfer

- On submission run `report ID --out PATH.html` (add `--lang zh` for Chinese). Use a fresh filename in a private location the learner can access. Share the resulting file. It is a static snapshot, including solutions in the downloaded source. Chart filtering, browsing, retries and explanation display run offline. Buttons prepare text for the learner to paste in chat. Copying is not submission. If the browser blocks clipboard access it selects the text for manual copying.
- When the learner requests a bookmark in chat, call `mark math-01/Q1` with the JSON string `"star"`. Use `"remove"` for manual exclusion from the queue or `"clear"` to reset the override. Refresh the report after changes. Stars are independent of scoring. Across devices a missing ID needs the matching notebook or question.
- `quick ID` produces a small transfer card. Format it as readable text in the learner's language. Ask for missing worksheet details on resume. `export --out PATH.json` writes full history. `restore --input PATH.json` only writes to a new notebook. If a notebook exists, use a distinct new `--db PATH`. Do not overwrite or auto-merge existing data.
- For explicit corrections, inspect the relevant entry and let the learner confirm ambiguous changes. Preserve original test outcomes for ordinary retries. To repair a misgrade or erase a record, edit only the requested fields in a private copy, check references and validate with `summary --db PATH` before replacement. Confirm scope before destructive deletion, including linked variants. Previously exported copies are separate.
- If persistence or tools are unavailable, keep the same rules in conversation. Provide a text report with scores, topic counts, question IDs, pending teacher questions, five action labels and a copyable card. Never imply external storage, syncing or live HTML integration succeeded.
