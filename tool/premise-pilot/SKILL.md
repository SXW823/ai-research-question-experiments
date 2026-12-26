---
name: "premise-pilot"
description: "Generate and screen research directions in batches: use ARIS for ideas and novelty checks, verify each premise against papers, then run minimal experiments on an ordinary computer. Use when the user gives a workshop topic, a research direction or a set of ideas and wants to know which are worth pursuing."
---

# Ideas, premise checks, minimal experiments

This workflow builds on the idea-generation process of ARIS (github.com/wanshuiyin/Auto-claude-code-research-in-sleep, MIT licence, by wanshuiyin). It adds two steps: verifying premises against papers, and running minimal experiments on a CPU. The aim is to let the researcher see quickly which ideas hold up, where the gaps are, and which judgement each result would change. Do not decide the researcher's interests for them.

## Input

A topic, a workshop call for papers, or a set of existing ideas. Optional constraints: hardware, time, simulation only, number of ideas wanted. If none are given, assume one ordinary computer, no GPU, and first results within two weeks, and state that assumption in the output.

## Step 1: Generate ideas (from ARIS)

1. If the user already has ideas, go to step 2.
2. Use ARIS's idea-creator if it is available. If it is not installed but you can read public GitHub repositories, read only skills/idea-creator/SKILL.md and skills/novelty-check/SKILL.md and treat them as process descriptions. Do not run its install scripts or change global settings.
3. If the external review model ARIS asks for is unavailable, say so. Switch to another paid service only with the user's consent. Without external review, continue and label the output "no external review".
4. If you cannot read ARIS, look up about 10 recent papers, then write two or three ideas from each of five angles: transferring a method, contradictory results, untested assumptions, untried scales, and diagnostic questions nobody has asked.
5. For each idea record: the ultimate purpose (whose difficulty it addresses), the question, the hypothesis, the premise it depends on, the minimal experiment, and the expected result. Merge duplicates. Keep 8 to 12 ideas by default.

## Step 2: Verify the premise against papers

For each idea, write down the "people generally believe or do this" statement it depends on. Then answer two questions separately:

- **Is it really common?** Find at least two papers that explicitly say or do it.
- **Has it been tested?** Find papers that test it directly and note the conditions, results and teams. Then search specifically for counterexamples. Being common does not mean being well tested.

Assign one category:

| Category | Standard | Action |
| --- | --- | --- |
| Well verified | Several independent teams tested it directly and agree | Drop, unless you can name a specific condition the evidence does not cover |
| Holds conditionally | Tested, with known limits or counterexamples | Rewrite the idea to target the limits |
| Used but rarely tested | Clearly common, and no direct test found | Prioritise |
| Does not exist | The literature does not say this, or says the opposite | Rewrite the premise; drop the idea if no question remains |
| Insufficient evidence | Not enough sources | Keep, and state what is missing |

Cite only papers you actually opened, and say whether you read the full text, part of it, or the abstract. If you found nothing, write "none found", never "nobody has done this". Check the related papers an idea itself lists as well: sometimes they refute its premise.

## Step 3: Novelty and value

For each idea, list the closest papers and what they leave unanswered. If a paper already answers the same main question, mark the idea "already done". A different dataset or node count alone does not make a new question.

Then write which judgement each of three outcomes would change: as expected, opposite to expected, and no visible difference. Drop any idea for which none of the three changes a judgement.

## Step 4: Minimal experiments

Choose the top 1 to 3 ideas whose premise is "used but rarely tested" or "holds conditionally", that have not been done, and that run on a CPU in a few minutes. If you have no code environment, write the plan only.

**Write PLAN.md before running, and do not change its criteria afterwards:**

- The main question and a single primary metric.
- The controls. Include an existing, cheap alternative that uses a comparable amount of information, and give it the same tuning opportunity.
- What counts as an independent sample (for example, models with different random seeds, not different time points of one model), and how many there are.
- Numerical criteria for "supported", "rejected" and "insufficient evidence", including the smallest difference that matters in practice and a 95% interval.
- Conditions that would invalidate the result.

**Running:**

1. First run at a very small scale to measure speed and find bugs. Do not include this data in the results.
2. Keep the run to a few minutes. If it needs longer, tell the user the estimated time first.
3. Get the user's consent before installing software, making paid calls, using a GPU, or running for a long time on their computer.
4. Check whether the selected parameters fall at the edge of the search range. If they often do, state that the tuning range was too narrow.
5. Judge by the criteria set in advance. If the interval is too wide, write "insufficient evidence". Do not write "no effect", and do not drop the idea for that reason.
6. Any new claim you think of after seeing the results is only a lead. Write new criteria first, then test it once with fresh seeds or data.

## Step 5: Output

Start with one or two sentences saying which ideas are most worth doing and why. Then give a table:

| Idea | Ultimate purpose | Premise category | Closest papers | Pilot result | Judgement changed | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |

Use only these recommendations: do it, revise then do it, gather evidence first, drop. Every drop needs a specific paper or a specific reason, not just "seems low value".

After the table, write for each idea: the revised question, the next experiment and the main risks. State the settings in which the pilot holds. Save PLAN.md, the code, the raw results and the report so that others can rerun them.

Do not write a paper automatically, and do not present pilot results as formal findings.
