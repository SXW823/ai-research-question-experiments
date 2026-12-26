# I13 minimal experiment (written before the run, 26 December 2026)

English translation of [PLAN.zh.md](PLAN.zh.md).

**Question:** with internal noise, which trained echo state networks fail first in closed-loop prediction? The ARIS idea is that a local noise-amplification score predicts this better than open-loop error.

**Setup:** Lorenz-63, dt = 0.02; N = 200; 300 random hyperparameter sets (spectral radius 0.1–1.4, input scaling 0.05–1.5, leak rate 0.2–1, ridge 1e-9–1e-3, density 0.02–0.2). Training uses 5000 noise-free steps. In testing, Gaussian noise with standard deviation 0.001 is added after each node update; 20 starting points.

**Metric:** mean valid prediction time (VPT), the time until normalised error first exceeds 0.4, in Lyapunov times.

**Predictors:** (a) open-loop one-step error with the same internal noise; (b) noise-free open-loop error; (c) log readout variance after amplifying the noise for one Lyapunov time with the closed-loop Jacobian along teacher-forced states.

**Decision:** compare |Spearman|. Supported if c exceeds the better of a and b by more than 0.1 and the 95% bootstrap interval over the 300 reservoirs excludes 0. Rejected if the difference is below -0.1 and the interval excludes 0. Otherwise insufficient evidence.

**What the result changes:** if supported, reservoir screening should add this score. If rejected or no different, the cheap open-loop error is enough and the Jacobian is unnecessary.
