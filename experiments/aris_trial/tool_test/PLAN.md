# Tool test: three small experiments (written before the run, 26 December 2026, 18:30 UTC)

English translation of [PLAN.zh.md](PLAN.zh.md).

**Common setup:** Lorenz-63, dt = 0.02, echo state networks with 200 nodes, random hyperparameters, seeds different from the previous trial. VPT is valid prediction time in Lyapunov times. 2000 bootstrap samples over reservoirs.

**A (I13, revised):** does noise-free open-loop error plus the amplification score predict noisy closed-loop VPT better than noisy open-loop error alone? 300 new reservoirs, noise 0.001. Coefficients are fitted on the old 300 reservoirs and applied to the new ones without refitting. Supported if rank correlation is higher by more than 0.05 and the 95% interval excludes 0; rejected if below -0.05 and the interval excludes 0; otherwise insufficient evidence.

**B (I08):** at equal variance, does the correlation time of internal noise change closed-loop VPT? 100 reservoirs, AR(1) noise, stationary standard deviation 0.001, correlation times 0, 3, 10, 30, 100 and 300 steps. Supported if the gap between the largest and smallest mean VPT exceeds 15% of the white-noise VPT and the 95% interval of the paired difference "30 steps minus white noise" excludes 0. Rejected if every correlation time is within 5% of white noise with intervals within ±10%. Otherwise insufficient evidence.

**C (I06):** when noise training and ridge regression are each tuned for the best one-step validation error, do they perform the same in closed loop? 100 reservoirs; 7 levels of internal training noise from 1e-5 to 1e-2; 9 ridge values from 1e-10 to 1e-2; no internal noise in testing. A second comparison tunes each method by closed-loop VPT on the validation set, and this is the primary one. "Not equivalent" if the mean paired VPT difference exceeds 10% in absolute value and the 95% interval excludes 0; "interchangeable in this setting" if the whole interval lies within ±10%; otherwise insufficient evidence.
