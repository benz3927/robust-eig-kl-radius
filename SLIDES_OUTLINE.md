# Revised final presentation outline

Team: **Shangqing Wei, Jiawei Zheng, Benjamin Zhao**. Joint project discussion.

Latest deck: `presentation/output/Q01_Final_Project_Revised.pptx`.
15 main slides, one reference slide, five optional backups. Target 17–19 minutes
for slides 1–15. Speaker notes and source URLs are embedded. The earlier 17-slide
file is retained for comparison; use the Revised file for rehearsal.

1. Calibrating the KL Radius — title and team.
2. What Q01 asks us to establish — consistency and equal-work benefit.
3. Literature and the unresolved radius question — source paper, complementary
   estimators, the 2026 survey revision, and distinct related maximin work.
4. EIG and the robust criterion — affine versus genuine worst-case EIG.
5. AI-assisted research and joint discussion — workflow and checks.
6. Why radius selection remains difficult — explicit obstacles, including the
   limited scope of Proposition 6 and the finite-budget benefit requirement.
7. The affine approximation can hide sensitivity — binary-test illustration.
8. The sensor example separates robustness from accuracy — robust switch alone
   does not answer Q01's nominal-quality target.
9. The original crossing rule is useful but limited — successes and failures.
10. A common radius from complementary traces — capped discrepancy rule.
11. A conditional nominal-consistency guarantee — assumptions and growing N/M.
12. Equal work includes the calibration traces — exact budget and comparators.
13. Confirmation did not establish a gain over zero — fresh-seed uncertainty.
14. What verification taught us about AI-assisted research — wrong criterion,
    overstated claims, and pilot optimism checked against fresh evidence.
15. What is established and what remains open — status and next steps.
16. References and reproducibility.
17. Backup: Gaussian baseline check.
18. Backup: sampling-noise calibration, epsilon=z²/(2N), asymptotic scope.
19. Backup: finite-sample Gaussian calibration, real-data assumptions.
20. Backup: why the selector is consistent.
21. Backup: the Gaussian KL pivot.

## Claim boundaries

- Q01 remains unsolved: equal-work benefit is unestablished.
- Proposition 8 assumes a finite positive-likelihood class, not general Gaussian
  observation tails or continuous design optimization.
- Proposition 6 concerns simulation-only containment of an unknown prior under
  its assumptions. It does not make the nominal-simulation Q01 task impossible.
- The survey's April 2026 revision discusses the broader misspecification-radius
  problem. It is not evidence of an exhaustive current novelty search.
- The Gaussian theorem needs real prior observations and remains a side result.
- AI agreement and empirical coverage do not establish formal proof or novelty.
