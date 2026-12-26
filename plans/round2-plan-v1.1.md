# Round 2 plan, v1.1: when does the correct source help? (English summary)

23 December 2026. This is a condensed translation. The [Chinese original](round2-plan-v1.1.zh.md) is the full plan.

## Questions

1. Does giving the correct source make solutions clearly better than giving no source, and better than giving an irrelevant source?
2. If so, under which prompt conditions does the gain appear? This is asked only if the first question passes.

The round looks only at answers. It does not read or change the model's internals.

## Steps

| Step | What | Pass criterion | If it fails |
| --- | --- | --- | --- |
| R0 | Write 12 development problems for each of two classes, with grading points and source texts | Blind review confirms each is solvable, the source helps without giving the answer, and class C is not a renamed known mechanism | Rewrite or replace, once |
| R1 | Choose one problem class and one model by fixed rules | Selection score of at least 15 points | Stop if neither model qualifies |
| R2 | Write 40 new test problems, lock them and run once | Correct source at least 15 points above both no source and irrelevant source, each at p < 0.05 | Report one of the conclusions below |
| R3 | On the same problems, add two prompts and two separate tasks | None; report differences and 95% intervals | – |
| R4 | Recompute the numbers and write the report | Complete report | List what is missing |

Class A was constrained design, where the problem rules out the usual solution. Class C used fictional but consistent mechanisms.

## Prompt conditions

No source; irrelevant source; correct source; four candidate sources without saying which helps; correct source plus a mapping from each source role to the problem.

## Reading R2

- **Pass:** both comparisons meet the criterion.
- **Useful gain can be ruled out:** not passed, and the upper 95% limit of either difference is below 15 points.
- **Insufficient evidence:** everything else.

Differences between prompts describe the effect of the prompts. They do not prove which mental step the model fails at.

## Grading

The main metric is whether a solution meets the goal and every constraint; a different mechanism that works also passes. Condition labels were hidden and answers shuffled. Two Claude graders who had not written the problems graded separately, and a third settled disagreements.

## Power

Simulated with the actual pass rule, problem variation and 5% grading error:

| True gain | Pass | Rule out 15 points | Insufficient |
| --- | --- | --- | --- |
| 0 | under 1% | 84% | 16% |
| 10 points | 7% | 25% | 68% |
| 15 points | 26% | 8% | 66% |
| 20 points | 55% | 2% | 44% |
| 25 points | 83% | under 1% | 17% |
| 30 points | 96% | under 1% | 4% |

The design is therefore suited to gains of 25 points or more.
