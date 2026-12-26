# Guided Learning · 一道一道学

把一张练习卷交给 AI，让它**每次只问一步，等你回答**。你可以只回一个数字、一个选项，或者说「我卡住了」。它会根据这次回答，决定接下来讲什么。

[English quick start](#english-quick-start) · [教学规则](skills/guided-learning/SKILL.md) · [试教用例](EVALS.md) · [MIT](LICENSE)

## 试一轮

> **学生**　一道一道教我，别先说答案。自行车店有 18 个轮子，每辆三轮车用 3 个轮子，可以装几辆？
>
> **老师**　先想象你在给车轮分堆，一堆刚好装一辆车。每堆要放几个轮子？
>
> **学生**　3。
>
> **老师**　对，每堆 3 个。那 18 个轮子可以分成几堆？
>
> **学生**　54？
>
> **老师**　先检查一下数量。两堆要用掉 6 个轮子。照这样每次拿走 3 个，18 里有几个 3？
>
> **学生**　6。
>
> **老师**　对，能装 6 辆。用 6 × 3 = 18 检查，轮子正好用完。

这里最重要的是答错后的那一轮。老师保留了学生已经弄清的「每堆 3 个」，换一种方式让学生自己纠正运算。

## 在 Codex 中使用

如果已经安装，直接附上练习题或输入一个主题。

```text
$guided-learning 把我当成第一次学化学，从第 1 题开始。
题目里的英文关键词保留，用中文解释。每次等我回答再继续。
```

没有题单也可以试试 `$guided-learning 用买东西的例子带我学百分比`。

| 你说 | 接下来会怎样 |
| --- | --- |
| 「只给一点提示」 | 指出值得注意的条件，把判断留给你 |
| 「还是没懂」 | 换成小数字、生活例子或一张小表 |
| 「我觉得你看错题了」 | 重看题干，指出哪个字或符号会改变结论 |
| 「直接讲这题」 | 给出这一题的解法 |
| 「跳到第 5 题」 | 转到指定题号 |
| 「今天先到这里，帮我复盘」 | 回顾已掌握的方法和需要再练的一步 |

### 安装

可以在 Codex 里发送下面这句，也可以手动复制。

```text
$skill-installer Install https://github.com/Gold-Blooded-ai/guided-learning/tree/main/skills/guided-learning
```

手动安装时，下载本仓库，把 [`skills/guided-learning`](skills/guided-learning) 整个目录放入 `~/.codex/skills/`。若已设置 `CODEX_HOME`，使用它的 `skills` 子目录。目标结构如下。

```text
skills/
└── guided-learning/
    ├── SKILL.md
    └── agents/
        └── openai.yaml
```

重新启动 Codex 后用 `$guided-learning` 开始。Skill 仅包含教学指令和界面信息，无需运行项目脚本。模型可能误读图片或算错，请在有疑问时核对题干和单位。

## English quick start

Guided Learning is a conversational tutoring skill. It keeps one problem active, waits for an attempt, and adapts the next hint to what the learner actually did. It works in the learner’s language across subjects.

Copy [the skill directory](skills/guided-learning) to `~/.codex/skills/guided-learning` or use the installer prompt above. Restart Codex and try this with a worksheet or a topic.

```text
$guided-learning Teach me how to trace a loop. Start with a tiny example and wait for my prediction after each step.
```

If you want to contribute, try a [practice case](EVALS.md) and describe the first turn where the tutor loses track or gives away too much. Use invented examples to keep student information private.
