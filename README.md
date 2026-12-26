# AI 能不能提出不平庸的研究问题：探索实验与选题工具

这个仓库保存了一个独立探索项目的代码、数据和结论。项目想弄清两件事：

1. 能否用技术手段减轻 AI 辅助科研的平庸化。
2. 能否让 AI 提出不受既有范式束缚的问题。

我们试的办法是“跨领域借用”。**这两个问题目前都没有答案**，仓库里主要是有限的正面结果、失败的尝试和一个可用的选题工具。

## 主要结论

- 给 Qwen3-4B 看另一个领域的答案，能提高它解题的通过率。后续对照显示，提升主要来自看到了方案的组成部分，而不是跨领域对应关系本身。
- 在储备池计算的提问试验里，跨领域材料没有让问题变好，可用问题反而少 16–24 个百分点。但这几组没有拿到领域内材料，所以不能断定跨领域借用无效。
- 直接要求模型“质疑前提”，有效挑战多 21–29 个百分点（探索性结果）。
- AI 声称的“业内共识”不可靠：96 题里只有 50 题的前提有文献支持。因此选题时要先用论文核实前提。

数字、对照和限制见 [RESULTS.md](RESULTS.md)。

## 选题工具 premise-pilot

[tool/premise-pilot/SKILL.md](tool/premise-pilot/SKILL.md) 是一份给 AI 智能体的流程说明。它沿用 ARIS 的出题和查新流程，补上两步：用论文核实每题依赖的前提，再在普通电脑上跑最小实验，通过标准在运行前写定。

用法：在支持技能的工具里把 `premise-pilot` 文件夹放进技能目录；其他能联网、能运行代码的智能体，直接把 `SKILL.md` 发给它，再附上主题和条件。例如：

> 按这份说明执行。主题：某 workshop 的征稿范围。条件：一台普通电脑，只做仿真，两周内出初步结果。

工具完整使用次数还很少，没有和其他选题工具做过系统比较。

## 目录

| 目录 | 内容 |
| --- | --- |
| `tool/premise-pilot` | 选题工具 |
| `plans` | 第一夜试点和第二轮的实验大纲 |
| `experiments/night1` | 第一夜：提示、内部表示与注入、检索对照 |
| `experiments/round2` 至 `round7` | 跨领域解题的六轮实验 |
| `experiments/ask1` | 储备池计算提问试验，240 题 |
| `experiments/aris_trial` | ARIS 试用和储备池噪声小实验 |

各轮通常有 `bank`（题库）、`code`、`raw`（模型原始输出）和 `grading`（评分与统计）。

## 重跑

统计脚本只需要 Python 和 numpy。例如：

```bash
python experiments/ask1/code/an.py
cd experiments/round7/code && python an7.py
```

发布前重跑了第 3 至 7 轮的主统计和 `ask1`。第 4、5、6 轮与 `ask1` 的输出和保存的文件完全一致；第 7 轮数值一致，只是 numpy 的显示格式不同；第 3 轮只重跑了 Claude 评分部分，Neon 部分需先把 `grading/neon3.txt` 复制到 `code/`。

重新生成模型输出需要自备 Qwen3-4B 或相应的模型接口。这些脚本是按当时的运行环境写的，`experiments/night1/main/code` 里保留了 `/root/pilot/` 路径，其他生成脚本也可能要改路径，不能保证开箱即用。

没有收录的内容：49 MB 的中间激活文件、逐日工作记录、研究者本人的评分。

## 许可与致谢

本仓库采用 [MIT 许可](LICENSE)。选题工具基于 [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)（作者 wanshuiyin，MIT 许可），见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

实验设计、代码、评分和文字大量使用了 Claude，并用另一个模型（材料中称 Neon）复评。内容没有经过同行评审。

## English summary

Exploratory experiments on whether AI can ask less mediocre research questions, plus `premise-pilot`, an agent workflow built on ARIS that checks each idea's premise against the literature and then runs a small CPU pilot with criteria fixed in advance. Neither original question is settled. In our tests, gains from cross-domain examples came mostly from seeing the parts of a solution, and cross-domain material did not improve generated questions (that comparison is confounded). Only 50 of 96 "common assumptions" named by the AI were supported by the papers we checked. Most grading was done by AI, and nothing here is peer reviewed. Most materials are in Chinese.
