# Can AI ask research questions that are not mediocre?

Exploratory experiments, plus a workflow for screening research ideas.

This repository holds the code, data and conclusions of an independent exploratory project. It started from two questions:

1. Can technical means reduce the mediocrity of AI-assisted research?
2. Can AI ask questions that are not bound by existing paradigms?

The approach we tried was cross-domain borrowing: giving a model knowledge from one field to help it in another. **Neither question is settled.** What you will find here is a few limited positive results, several failed attempts, and one usable tool.

## Main findings

- Showing Qwen3-4B a worked mechanism from another field raised its pass rate on open-ended design problems. Later controls showed that most of the gain came from seeing the parts of the solution, not from the cross-domain mapping itself.
- In a question-generation test on reservoir computing, cross-domain material did not help: those groups produced 16–24 percentage points fewer usable, non-duplicate questions. They also received no in-domain material, so this does not show that cross-domain borrowing is useless.
- Asking the model directly to question a premise raised the rate of effective challenges by 21–29 points (exploratory).
- An AI's claims about "what the field assumes" are unreliable. Of 96 questions built on such a claim, only 50 had a premise supported by the literature we checked. Check the premise against papers before choosing a topic.
- In one full run of our screening tool for a robotics conference, none of the four directions we piloted was worth continuing. Two early positive results disappeared after we fixed the simulation or switched from synthetic data to the outputs of public robot policies. This is a single case, not an estimate of how often AI-proposed directions fail; see the [case study](experiments/aim2027/README.md).

Numbers, controls and limitations are in [RESULTS.md](RESULTS.md).

## The tool: premise-pilot

[tool/premise-pilot/SKILL.md](tool/premise-pilot/SKILL.md) is a set of instructions for an AI agent. It keeps the idea-generation and novelty-check steps of ARIS and adds two more: checking each idea's premise against papers, then running a minimal experiment on an ordinary computer, with pass criteria written down before the run.

To use it, put the `premise-pilot` folder in the skills directory of a tool that supports skills. For any other agent that can browse the web and run code, send it `SKILL.md` along with your topic and constraints. For example:

> Follow these instructions. Topic: the call for papers of workshop X. Constraints: one ordinary computer, simulation only, first results within two weeks.

The full workflow has been used only a few times and has not been compared systematically with other tools. After the [AIM 2027 case](experiments/aim2027/README.md) we added a novelty record before any pilot, a code audit before the real run, and a recheck on real or public data before recommending an idea. The revised version has not yet been tested on a new topic. The English version is a translation of the Chinese original (`SKILL.zh.md`). All runs so far used the Chinese version, before this revision.

## Contents

| Folder | Contents |
| --- | --- |
| `tool/premise-pilot` | The idea-screening workflow |
| `plans` | Plans for the first-night pilot and round 2 |
| `experiments/night1` | First night: prompting, internal representations and injection, retrieval |
| `experiments/round2` to `round7` | Six rounds on cross-domain problem solving |
| `experiments/ask1` | Question-generation test on reservoir computing, 240 questions |
| `experiments/aris_trial` | ARIS trial and small experiments on reservoir noise |
| `experiments/aim2027` | Case study: screening ideas for a robotics conference with premise-pilot |

Most rounds contain `bank` (problem sets), `code`, `raw` (model outputs) and `grading` (grades and statistics).

**Language.** The problem sets and answers in `night1` and rounds 2–7 are mostly in English. The questions in `ask1`, many grading instructions and some code comments are in Chinese. They are left untranslated because they are the exact text the models and graders saw. Files ending in `.zh.md` are the Chinese originals of translated documents.

## Rerunning

The statistics scripts need only Python and numpy. For example:

```bash
python experiments/ask1/code/an.py
cd experiments/round7/code && python an7.py
```

Before release we reran the main statistics for rounds 3–7 and `ask1`. Rounds 4, 5, 6 and `ask1` reproduced the saved output exactly. Round 7 gave the same numbers with different numpy formatting. For round 3 we reran only the part based on Claude's grades; for the Neon part, first copy `grading/neon3.txt` into `code/`.

Regenerating model outputs requires your own copy of Qwen3-4B or access to the relevant model API. The scripts were written for our environment at the time: `experiments/night1/main/code` still contains `/root/pilot/` paths, and other generation scripts may need path changes too. Do not expect them to run out of the box.

Not included: a 49 MB intermediate activation file, daily work logs, and the researcher's own ratings.

## Licence and credits

Released under the [MIT licence](LICENSE). The tool builds on [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) by wanshuiyin (MIT); see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Claude was used heavily for experiment design, code, grading and writing, and a second model (called Neon in these files) regraded the results. Nothing here has been peer reviewed.
