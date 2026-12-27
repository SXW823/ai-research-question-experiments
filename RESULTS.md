# Results

Unless stated otherwise, pass rates are percentages from two separate AI graders, written as "Claude / Neon". Square brackets give 95% intervals. "Exploratory" means there was no formal test fixed in advance, so treat the result as a lead only.

## First night: 96 four-choice questions

- With no hint the model scored 77.0%; with the full source text it scored 73.4%. The source did not help.
- Only 3 questions qualified as targets for the formal test, against a planned minimum of 12, so the main analysis could not be run.
- Internal representations identified the relation type with 99.4% accuracy, but vocabulary alone reached 97.2%. This is not evidence that the model represents abstract relations.
- Injecting relation directions into the model gave 61.7% and per-question patching gave 77.3%, both below the 80.1% without intervention. The internal interventions failed.
- The fallback retrieval method scored 60.3%, against 34.7% for a weak baseline. Fairer rivals reached 62.5%, and simply asking the model reached 78.6%.

## Round 2: 40 open-ended problems

| Condition | Claude | Neon |
| --- | --- | --- |
| No source | 9.2 | 3.3 |
| Irrelevant source | 15.0 | 0.0 |
| Four candidate sources | 32.5 | 13.3 |
| Correct source | 44.2 | 24.2 |
| Correct source plus mapping | 74.2 | 48.3 |

The correct source beat no source by 35.0 points [21.7, 48.3] and the irrelevant source by 29.2 points [14.2, 44.2]. Both comparisons also passed with Neon's grades (+20.8 and +24.2). After removing 12 ambiguous problems, the gap fell to 11.9 points (p = 0.10).

## Round 3 (exploratory)

Mapping only 32.5 / 26.7; source 41.7 / 30.8; the model's own summary 44.2 / 32.5; the model's own mapping 50.0 / 39.2; source plus correct mapping 65.8 / 53.3.

## Round 4: 80 new problems, confirmatory

Source 20.4 / 15.8; correct mapping 60.8 / 45.4; shuffled mapping 41.7 / 28.7; the model's own mapping 19.6 / 13.3. The correct mapping was clearly better, but round 5 changed our explanation of why.

## Rounds 5 and 6 (exploratory): where the gain comes from

| Condition | Round 5 | Round 6 |
| --- | --- | --- |
| No source | – | 12.1 / 8.8 |
| Source | 17.9 / 14.2 | 20.0 / 15.8 |
| Mapping | 58.8 / 42.9 | – |
| Mapping that does not reveal the solution | 31.7 / 21.3 | – |
| Solution parts only | 65.8 / 50.8 | 59.2 / 50.8 |
| Source plus solution parts | – | 63.3 / 50.8 |

Listing the parts of the solution was enough for most of the gain. Adding the source improved it little or not at all.

## Round 7 (exploratory): can the model find the parts itself?

- Share of parts lists with a workable route: no source 18.3 / 7.5; source 34.2 / 18.8; analysis first 34.2 / 20.0; general method first 35.0 / 22.9. The source helped. Writing the method first showed no reliable extra benefit.
- Pass rate on the problems: source 28.3 / 16.2; plus the model's own parts 30.8 / 13.3; plus its own parts after writing the method 32.1 / 18.3; correct parts given 72.9 / 49.6.
- Choosing between a correct and an incorrect parts list, the model was right 80.2% of the time. It can recognise the right parts but usually does not come up with them.

## Question-generation test (ask1): reservoir computing, 240 questions

The test used 12 subtopics and 5 prompt groups. Groups given cross-domain material produced 22–24 points (Claude) or 16–18 points (Neon) fewer usable, non-duplicate questions. These groups received no in-domain facts, which is the main confound.

In an exploratory comparison, asking the model to question a premise raised effective challenges by 29.2 / 20.8 points.

Of 96 questions that challenged a premise, 50 had a premise supported by the literature, about 35 overstated it or contradicted the literature, and about 11 lacked enough sources to tell.

## ARIS trial and small experiments on reservoir noise

- ARIS produced 17 ideas in about 19 minutes. Fourteen depended on a premise: 4 held up, 7 were overstated or already had counterexamples, and 3 lacked enough evidence.
- On Lorenz-63 with 200 nodes:
  - Noise amplification alone predicted closed-loop performance worse than noisy open-loop error (0.44 against 0.64), so the original hypothesis was rejected.
  - Noise-free error combined with amplification scored 0.84, against 0.60 for noisy error; the interval for the difference was [0.16, 0.33].
  - At equal variance, time-correlated internal noise shortened the valid prediction time by 31% [26, 35].
  - Training with noise and ridge regression differed by about 4%, within the 10% margin set in advance.

## Case study: using premise-pilot to pick a topic for AIM 2027

- Of 10 candidate ideas, 3 were dropped because papers already answered them, 3 needed rewriting, 2 lacked evidence for their premise, and 2 were piloted and later dropped.
- Two further directions, which grew out of the researcher's existing projects, were also piloted. Neither met its criteria for continuing.
- The first idea passed its first pilot (regret ratio 1.42 [1.32, 1.54], synthetic action chunks) and failed on chunks from two public robot policies (1.00 on both tasks).
- For the second idea, a misaligned error calculation and an unfair controller produced claims that we later withdrew.

This is one case with one workflow. Details are in [experiments/aim2027](experiments/aim2027/README.md).

## Limitations

- AI did most of the grading, and blinding was incomplete. Some graders could automatically see project background.
- The problem-solving experiments used mainly one small model, Qwen3-4B, and the question-generation test covered one field.
- Problems and prompts changed between rounds, so do not compare numbers across rounds.
- The small experiments hold only for the settings described. They are not formal findings.
