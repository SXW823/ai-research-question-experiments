# Case study: choosing a topic for AIM 2027 with premise-pilot

On 27 December 2026 we used premise-pilot to look for a paper topic for AIM 2027, a conference on mechatronics and robotics. None of the four directions we piloted was worth continuing. This page records what happened and what we changed in the workflow.

**What this case does not show.** It covers one conference, one workflow and one day. Five of the ten original candidates were never tested, and three were dropped on the literature alone. It does not support a claim such as "almost no research direction proposed by AI is usable".

## What happened to each direction

Ten candidates came from the idea-generation step:

| Candidates | Outcome |
| --- | --- |
| 1. Does jerk predict structural vibration when smoothing robot action chunks? | Piloted, then dropped |
| 2. When is a learned feedforward term still useful alongside a disturbance observer? | Piloted, then dropped |
| 3 and 7. Lag in observer-generated training labels; friction bias from coarse encoders | Not enough evidence for the premise; not piloted |
| 4, 5 and 6. Excitation of hysteretic systems; Bayesian tuning under noise; learned dynamics against full friction models | Need rewriting; not piloted |
| 8, 9 and 10. Safety filters with actuator lag; conformal prediction in closed loop; data leakage in bearing diagnosis | Dropped: published papers already answered the main question |

Two further directions grew out of the researcher's existing projects:

| Direction | Outcome |
| --- | --- |
| Borrowing the structure of a friction model from other joints of the same robot (public real-robot data) | Insufficient evidence. An advantage of 13–15% over a Coulomb and viscous model, with 15 s or more of data, shrank to about 3–4% once the control included a textbook Stribeck term |
| Whether the gate that best rejects images from other datasets lets through more new defects from its own source (surface inspection) | Did not meet the criteria for continuing. The literature review came after the first pilot and found that much of the original framing was already published |

The records for these two are not included here because they relate to unpublished work, so their figures cannot be checked from this repository.

## Early positive results that did not hold

| Early claim | What was wrong | After correction |
| --- | --- | --- |
| Choosing a smoothing method by jerk gives 1.42 times the lowest achievable vibration [1.32, 1.54]. This met the "supported" criterion | Synthetic action chunks, and candidates that included input shapers, which need the resonance frequency | On chunks from two public ACT policies the ratio was 1.00 on both tasks, which met the "rejected" criterion |
| The faster the observer, the less the choice of model matters | The error compared the reference and the position one time step apart | At 30 Hz the worst model still had about 5 times the error of the best |
| Learned feedforward makes tracking worse in 44% of systems, and in 61% at high observer bandwidth | The controller did not align its filters and delays, so it had tracking error even with no disturbance | Withdrawn. On a separate audit sample, the rate fell from 48.1% to 15.7% with a fair controller |

A final check of candidate 2 found that only 2 of 300 systems (0.7%) went from benefit to harm as bandwidth rose. The condition behind it follows from classical feedforward results ([Faanes and Skogestad 2004](https://skoge.folk.ntnu.no/publications/2004/faanes_ejc_feedforward/submitted/ff1.pdf); [Devasia 2002](https://faculty.washington.edu/devasia/Research/Papers/robust_inversion_IEEEAC02.pdf)).

## What we changed in premise-pilot

| Problem in this run | Change |
| --- | --- |
| Classical results and close papers turned up after pilots had been run | A novelty record, including classical theory and a field-specific index, must be complete before any pilot. New directions go back to step 2 |
| Simulation errors produced false findings | A code audit before the real run: cases with a known answer, a second calculation of the metric, and aligned comparisons |
| A result on synthetic data led to a "do it" recommendation | Positive results need a recheck on real or public data first |
| A weak control made an advantage look larger | Controls must be the full textbook version |
| Withdrawn claims were spread over several messages | The report has a "Corrections" section |

Writing the criteria before each run made the final decisions clear. It was not enough on its own: candidate 2 was reformulated three times before the researcher asked for one last test with an exit condition, so PLAN.md must now state one from the start. The revised workflow has not yet been tested on a new topic.

## Limits of the evidence

- The jerk result covers two ACT policies, one flexible mode per joint and open-loop replay. The best filter was usually the strongest one offered, at the edge of the search range. In a check made after seeing the results, where delay also counted as deviation, the ratio in the main setting rose to 1.09 [1.04, 1.15] and 1.13 [1.05, 1.22].
- The observer result covers a simulated single-axis servo with slow reference motion.
- No external review model was used. Some papers were read only as abstracts or extracts, and the first screening did not search IEEE Xplore.

## Files

Plans, summaries and code comments are in Chinese, as written at the time.

| Path | Contents |
| --- | --- |
| `PLAN.md`, `pilot1.py`, `pilot2.py`, `summary.txt` | First pilots of candidates 1 and 2. **The results of `pilot2.py` are superseded** by `topic2/pilot2_fixed.py` |
| `topic1/` | Candidate 1 on real policy outputs |
| `topic2/` | Candidate 2 with the corrected error calculation |
| `topic2/formal2/` | Test of a new criterion. **Withdrawn**: it used the unfair controller |
| `topic2/final/` | Final audit and boundary test |

To recompute the summaries from the saved results (Python and numpy only):

```bash
cd experiments/aim2027 && python analyze.py
cd topic2/final && python analyze.py
```

For this release we reran the analysis scripts here and in `topic2`, `topic2/formal2` and `topic2/final`, and they reproduced the saved summaries exactly. For `topic1` we recomputed the jerk ratios from `results.json`, and they match. The 25 MB of exported action chunks are not included. Regenerating them with `topic1/rollout.py` needs PyTorch, MuJoCo and the public weights for [cube transfer](https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human) and [insertion](https://huggingface.co/lerobot/act_aloha_sim_insertion_human).
