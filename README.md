# Guided Learning

Turn a worksheet, a code snippet, or a topic into a conversation. **Your tutor asks one small question and waits for your attempt.** If you get stuck, it changes the hint. If you get a step right, it builds on that step.

[Install by agent](#install-by-agent) · [Try a lesson](#try-a-lesson) · [Verify](#verify-the-installation) · [Manual setup](#manual-setup) · [Troubleshooting](#troubleshooting)

## Quick install in PowerShell

Open PowerShell on the machine where your agent runs. With [Node.js LTS](https://nodejs.org/en/download) and [Git](https://git-scm.com/downloads) installed, run this for a personal installation across projects.

```powershell
npx skills add Gold-Blooded-ai/guided-learning --skill guided-learning -g
```

If npm asks to download `skills`, review the package name and confirm. The [Skills CLI](https://github.com/vercel-labs/skills) may detect your agents or ask you to choose. To target one agent directly, use a command below **instead of** running both.

Start a fresh chat in your agent and send this message.

```text
Use Guided Learning to teach me percentages. Start with a shopping example.
Ask one question, then wait for me to try.
```

During tutoring, the first reply should leave you something to work out. A number, a guess, or “I don't know” is enough to continue.

## Guided Learning 2.0

Start with an ordinary request. The labels below work in chat and do not require a command palette.

| Say this | Expected behavior |
| --- | --- |
| “Teach me from scratch.” | Learn one step at a time. Teaching questions carry no test score. |
| “Switch to practice.” | Try the item independently, then get feedback and hints. |
| “Give me a five-question exam.” | Answer one at a time. Only explicit requests unlock help. Submit to see results. |
| “I have 15 minutes.” | Prioritize the topics you need and group retries at the end. |
| “Challenge me on my mistakes.” | Try fresh variants. Two consecutive independent wins on distinct variants archive a mistake. |
| “Let me teach it back.” | Explain a concept and test it against a counterexample. |
| “Quick Save” or “Full Export” | Transfer a short study card or a complete notebook of summaries. |

When your client forwards slash commands as chat text, you can use `/learn`, `/practice`, `/exam`, `/review`, `/quick` and `/export`. If the client reserves these commands, use the natural phrases above.

The learner controls mode changes. A test question remains in the score after help. Independent accuracy counts unaided first attempts, while final accuracy includes successful corrections. Disputed questions stay on a separate list for the teacher. Retests leave original results intact.

### Offline reports and privacy

After submission, a capable agent can generate a standalone HTML report. Filter by topic, inspect attempts, retry a question or reveal its explanation. For tutoring, a new variant or a bookmark, copy the prepared instruction into your agent chat. The report runs offline and never sends the prompt for you. Refresh by generating a new snapshot after saving changes.

The optional [Python helper](skills/guided-learning/scripts/study.py) uses Python 3.9+ and the standard library. With file access, the agent saves question summaries and progress to `~/.guided-learning/study.json`. Say “chat only” to opt out. Keep exports and reports private. They may contain answers and question details. On clients without local tools, use the text report and copyable transfer card. See [storage, scoring and transfer instructions](skills/guided-learning/references/notebook.md).

XP rewards completion (+5), a correction (+5) and independent success on a fresh variant (+10). Every 100 XP adds a level. XP never changes accuracy.

## Install by agent

Choose **one** installation scope. These commands pin the installer to [version 1.12.2](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/agents.md) and fetch Guided Learning from this repository. They work as single lines in PowerShell.

| Flag | What it does |
| --- | --- |
| `-g` | Installs for your user account across projects. |
| `-p` | Installs in the current project. Open that folder in PowerShell first. |
| `-a` | Selects one or more agent IDs, separated by spaces. |
| `--copy` | Copies the files so Windows does not need to create symbolic links. |
| `-y` | Accepts the Skills CLI prompts, including replacement of an existing copy. Omit it to review the choices. |

Preview the available skill without installing it.

```powershell
npx skills add Gold-Blooded-ai/guided-learning --list
```

### Common agents

**Codex**

```powershell
npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a codex --copy -y
```

**Claude Code**

```powershell
npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a claude-code --copy -y
```

**Cursor**

```powershell
npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a cursor --copy -y
```

| Agent | PowerShell command for your user account |
| --- | --- |
| GitHub Copilot | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a github-copilot --copy -y` |
| Gemini CLI | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a gemini-cli --copy -y` |
| OpenCode | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a opencode --copy -y` |
| Windsurf | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a windsurf --copy -y` |
| Cline | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a cline --copy -y` |
| Roo Code | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a roo --copy -y` |
| Kilo Code | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a kilo --copy -y` |
| Antigravity | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a antigravity --copy -y` |
| OpenClaw | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a openclaw --copy -y` |
| Kimi Code CLI | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a kimi-code-cli --copy -y` |
| Qwen Code | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a qwen-code --copy -y` |
| Trae | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a trae --copy -y` |
| Trae CN | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a trae-cn --copy -y` |

### More agents

Expand a group to find your agent. For a project installation, replace `-g` with `-p`.

<details>
<summary>A through F</summary>

| Agent | PowerShell command for your user account |
| --- | --- |
| AdaL | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a adal --copy -y` |
| AiderDesk | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a aider-desk --copy -y` |
| Amp | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a amp --copy -y` |
| Antigravity CLI | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a antigravity-cli --copy -y` |
| AstrBot | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a astrbot --copy -y` |
| Augment | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a augment --copy -y` |
| Autohand Code CLI | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a autohand-code --copy -y` |
| Code Studio | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a codestudio --copy -y` |
| CodeArts Agent | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a codearts-agent --copy -y` |
| CodeBuddy | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a codebuddy --copy -y` |
| Codemaker | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a codemaker --copy -y` |
| Command Code | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a command-code --copy -y` |
| Continue | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a continue --copy -y` |
| Cortex Code | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a cortex --copy -y` |
| Crush | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a crush --copy -y` |
| Deep Agents | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a deepagents --copy -y` |
| Devin for Terminal | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a devin --copy -y` |
| Dexto | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a dexto --copy -y` |
| Droid | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a droid --copy -y` |
| Firebender | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a firebender --copy -y` |
| ForgeCode | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a forgecode --copy -y` |
| fx | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a fx --copy -y` |

</details>

<details>
<summary>G through O</summary>

| Agent | PowerShell command for your user account |
| --- | --- |
| Goose | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a goose --copy -y` |
| Grok Build | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a grok --copy -y` |
| IBM Bob | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a bob --copy -y` |
| inference.sh | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a inference-sh --copy -y` |
| Jazz | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a jazz --copy -y` |
| Junie | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a junie --copy -y` |
| Kimchi | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a kimchi --copy -y` |
| Kiro CLI | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a kiro-cli --copy -y` |
| Kode | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a kode --copy -y` |
| Lingma | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a lingma --copy -y` |
| Loaf | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a loaf --copy -y` |
| MCPJam | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a mcpjam --copy -y` |
| MiniMax Code | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a minimax-code --copy -y` |
| Mistral Vibe | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a mistral-vibe --copy -y` |
| Moxby | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a moxby --copy -y` |
| Mux | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a mux --copy -y` |
| Neovate | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a neovate --copy -y` |
| Ona | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a ona --copy -y` |
| OpenHands | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a openhands --copy -y` |

</details>

<details>
<summary>P through Z</summary>

| Agent | PowerShell command for your user account |
| --- | --- |
| Pi | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a pi --copy -y` |
| Pochi | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a pochi --copy -y` |
| Posit Assistant | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a posit-assistant --copy -y` |
| Qoder | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a qoder --copy -y` |
| Qoder CN | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a qoder-cn --copy -y` |
| Reasonix | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a reasonix --copy -y` |
| Rovo Dev | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a rovodev --copy -y` |
| Sarvam Code | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a sarvam-code --copy -y` |
| Tabnine CLI | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a tabnine-cli --copy -y` |
| Terramind | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a terramind --copy -y` |
| Tinycloud | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a tinycloud --copy -y` |
| Warp | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a warp --copy -y` |
| ZCode | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a zcode --copy -y` |
| Zed | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a zed --copy -y` |
| Zencoder | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a zencoder --copy -y` |
| Zenflow | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a zenflow --copy -y` |

</details>

### Project installs

For a single study folder, open it in PowerShell and run the following command. Substitute the agent ID you use for `codex`.

```powershell
npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -p -a codex --copy -y
```

The CLI lists Eve, PromptScript, and Replit as project-only. The project commands below also cover Hermes Agent and the Universal target, whose global paths can vary by environment.

| Target | PowerShell command for the current project |
| --- | --- |
| Eve | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -p -a eve --copy -y` |
| PromptScript | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -p -a promptscript --copy -y` |
| Replit | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -p -a replit --copy -y` |
| Hermes Agent | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -p -a hermes-agent --copy -y` |
| Universal | `npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -p -a universal --copy -y` |

### Several agents at once

For example, to use the same skill in Codex, Claude Code, and Cursor, run this once.

```powershell
npx skills@1.12.2 add Gold-Blooded-ai/guided-learning --skill guided-learning -g -a codex claude-code cursor --copy -y
```

Many agents read a shared `.agents/skills` folder. Selecting a single target can make the skill visible to other agents that read the same folder. For WSL, SSH, containers, or a cloud workspace, run the installer inside the environment that actually hosts the agent.

**Coverage.** The 78 target IDs above come from the [CLI's agent directory](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/agents.md). We checked project installation paths in an isolated Windows environment. These checks cover file placement. Each agent controls skill discovery, permissions, and invocation.

## Try a lesson

Paste these prompts into the **agent chat**, not the terminal. Attach a worksheet if the client supports files, paste a single question, or name a topic and let the tutor invent a practice problem.

| Where | First message |
| --- | --- |
| Codex | `$guided-learning Walk me through question 3. Ask me for the first step and wait.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `/guided-learning Teach me to trace a Python loop. Let me predict each update.` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) and other agents with automatic skill selection | `Use the guided-learning skill. Give me one hint at a time and let me solve the problem.` |

If your client has a skill picker, select **guided-learning** there. The tutor follows your language. You can also ask it to explain in one language while keeping the worksheet's technical terms in another.

### What happens after a wrong answer?

> **You** — A shop sells four pears for $12. How much would six pears cost? Help me work it out.
>
> **Tutor** — Let's find the price of one pear first. If you split $12 equally across four pears, what does one cost?
>
> **You** — $3.
>
> **Tutor** — Right, each pear costs $3. What would you pay for six?
>
> **You** — $9?
>
> **Tutor** — Keep the $3 price. Imagine putting one $3 sticker on each pear. How many stickers would you add up for six pears?
>
> **You** — Six. Oh, so $18.
>
> **Tutor** — Exactly. Six lots of $3 make $18. When the quantity changes, find the price per item first.

The tutor keeps the correct unit price and changes the representation. You still make the decision about which operation to use.

### Control the pace

| Send this | What to expect |
| --- | --- |
| “Assume I've never studied this.” | A plain-language explanation and a small first step. |
| “Just a hint.” | One clue, with the choice or calculation left to you. |
| “I still don't get it.” | A simpler example, analogy, or partially filled table. |
| “The symbol looks different in the photo.” | A recheck of the relevant detail before grading. |
| “Show me this solution.” | A direct explanation for the current problem. |
| “Skip to question 7.” | A jump to the requested item. |
| “Stop and recap.” | A short review of the method and the step that needed help. |

### More starting points

- **Chemistry** — “Give me a reaction and help me build an ICE table. Leave unknown cells blank until I try.”
- **Programming** — “Teach me loops using three numbers. Ask for one prediction per iteration.”
- **Reading** — “Help me identify the author's claim. Let me choose a sentence as evidence.”
- **Exam review** — “Start with the first unsolved question. If I miss one, let me retry before moving on.”

## Verify the installation

Run the command matching the scope you chose. Look for `guided-learning` and the source `Gold-Blooded-ai/guided-learning`.

```powershell
# Personal installation
npx skills@1.12.2 list -g

# Project installation, from the project root
npx skills@1.12.2 list
```

The CLI may group several clients under a shared path. If an agent's name is missing, check the file before reinstalling. Each command below returns `True` when that particular copy exists. Only the path for your setup needs to match.

```powershell
# Shared personal directory used by Codex, Cursor, and other clients
Test-Path "$HOME/.agents/skills/guided-learning/SKILL.md"

# Claude Code personal directory
Test-Path "$HOME/.claude/skills/guided-learning/SKILL.md"

# Shared project directory
Test-Path "./.agents/skills/guided-learning/SKILL.md"
```

For other paths, see the [agent directory](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/agents.md). To check tutoring behavior, try the [practice cases](EVALS.md) in a fresh chat.

## Manual setup

### Codex skill installer

If you already use Codex's skill installer, send this in Codex chat as an alternative to PowerShell.

```text
$skill-installer Install https://github.com/Gold-Blooded-ai/guided-learning/tree/main/skills/guided-learning
```

This installer normally uses `$CODEX_HOME/skills` or `~/.codex/skills`. If you used this method, check that directory before creating another copy with `npx`.

### Without Node.js

1. [Download the repository ZIP](https://github.com/Gold-Blooded-ai/guided-learning/archive/refs/heads/main.zip) and extract it.
2. Open the extracted `skills` directory and copy the entire [`guided-learning` folder](skills/guided-learning).
3. Put the folder inside your agent's skills directory. Keep `SKILL.md` directly inside `guided-learning`.
4. Reload the agent and start a new conversation.

```text
<skills directory>/
└── guided-learning/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/notebook.md
    └── scripts/
        ├── study.py
        └── report.html
```

Chat tutoring needs no additional dependencies. Keep the scripts and references directories for local reports and persistence. If your chat app cannot load local skills, paste the body of [SKILL.md](skills/guided-learning/SKILL.md) after the YAML header into a fresh conversation, followed by your problem. That applies the instructions to that conversation only.

## Update or remove

For CLI-managed installations, choose one command at a time. Check for local edits before updating. Removing a shared copy can affect every agent reading it.

| Action | Personal | Current project |
| --- | --- | --- |
| Check | `npx skills@1.12.2 check guided-learning -g` | `npx skills@1.12.2 check guided-learning -p` |
| Update | `npx skills@1.12.2 update guided-learning -g` | `npx skills@1.12.2 update guided-learning -p` |
| Remove | `npx skills@1.12.2 remove guided-learning -g` | `npx skills@1.12.2 remove guided-learning` |

For a manual installation, replace just the `guided-learning` folder to update it, or remove that folder to uninstall it.

## Troubleshooting

| Symptom | What to try |
| --- | --- |
| PowerShell blocks `npx.ps1` | Use `npx.cmd` in place of `npx` in the same command. You can keep your execution policy unchanged. |
| PowerShell cannot find `npx` or `git` | Open a new terminal after installation. Check `node --version`, `npx.cmd --version`, and `git --version`. |
| GitHub cloning fails | Check access to the [public repository](https://github.com/Gold-Blooded-ai/guided-learning) or use the ZIP instructions above. |
| The files exist but the skill is missing | Confirm the project root, user account, and local or remote environment. Reload the client and check its skill settings. |
| The agent gives the whole answer | Start a new chat, explicitly select the skill, and ask for “one hint, then wait for my attempt.” |
| You see two copies | Check for a previous manual or Codex installation alongside the CLI copy. Keep local changes before removing duplicates. |

## Contributing

Run the local regression suite with `python -m unittest discover -s tests` from the repository root. The tests use temporary notebooks.

Read the [teaching instructions](skills/guided-learning/SKILL.md) and try a [practice case](EVALS.md). When reporting a problem, include the agent, the prompt, and the first turn that went wrong. Use invented examples to protect student privacy.

Released under the [MIT License](LICENSE).
