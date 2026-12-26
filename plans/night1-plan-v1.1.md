# First-night pilot plan, v1.1 (English summary)

22 December 2026. This is a condensed translation. The [Chinese original](night1-plan-v1.1.zh.md) is the full plan.

## Question

When a model understands A and B separately but does not apply B's relation to A, can intervening on its internal representations supply the missing step, and beat prompts that do not leak the answer? The pilot decides whether the line is worth continuing; it cannot support a paper's conclusions.

## Steps, pass criteria and fallbacks

| Step | Question | Pass criterion | If it fails |
| --- | --- | --- | --- |
| S0 Preparation | Does the model run, and are the questions usable? | Model runs and the question bank passes automatic checks | Use a smaller model; otherwise deliver only the bank and code |
| S1 Screening | Does "knows it but does not use it" exist? | At least 12 target questions in the test set | Adjust difficulty once on the development set; otherwise downgrade to exploratory |
| S2 Representations | Do disciplines share an internal representation of a relation? | On an unseen discipline, accuracy at least 10 points above the strongest vocabulary baseline | Change extraction method, then patch per question |
| S3 Intervention | Does injecting the correct relation improve transfer? | At least 10 points higher, and better than every injection control | Switch from writing representations to reading them (retrieval) |
| S4 Discovery | Can the model find the relation without being told? | Blind ratings above generic prompts with the same budget | Report only the mechanism results |
| S5 Summary | Continue, change direction or stop? | Complete report | State what is missing |

S3 passed only if all of these held: at least 10 points above no hint with the 95% interval above 0; better than permuted directions, random directions and other relation vectors, each at p < 0.05; and a loss of no more than 5 points on questions originally answered correctly.

## Design

- **Questions:** 96 four-choice questions on control engineering, 16 for each of six relations: negative feedback, positive feedback, redundancy, hierarchical control, competitive inhibition and limited resource allocation. 32 were for development and 64 for testing.
- **Options:** one with the correct relation used correctly, one with the correct relation used in the wrong place, and two from other relations.
- **Relation passages:** 180 short texts, covering 5 disciplines × 6 scenes × 6 relations, without naming the relation.
- **Prompt conditions:** no hint, generic hint, relation name only, full source mechanism.
- **Injection controls:** permuted directions, random directions, other relations, source-discipline topic, and the correct relation with the question stem hidden.
- **Model:** Qwen3-4B on a 4-core CPU with 15 GB of memory.
- **Statistics:** the question is the unit; paired permutation tests and 95% bootstrap intervals. In simulation, a true gain of 10 points passed about half the time and 15 points about 86–91% of the time.

## Safeguards

Test questions were locked and fingerprinted before use. Each test condition was run formally once. Pass criteria could not change after results were seen, deviations were logged, and later analyses were labelled exploratory. Success of the retrieval fallback could not rescue a failed S3.

## Known risks

Claude wrote, labelled and helped grade the questions. The pilot had limited power for effects near 10 points, used a single 4B model, and could not rule out that the model recalled published analogies.
