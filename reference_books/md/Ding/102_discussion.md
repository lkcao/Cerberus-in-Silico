# III Observational studies > Matching in Observational Studies > Discussion

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 240-240. Cite as [Ding/102_discussion.md p.N].

<!-- p.240 -->
214
15 Matching in Observational Studies
+
subset = c(matchest$index.treated ,
+
matchest$index.control ))
> summary(lm.after)
Residuals:
Min
1Q
Median
3Q
Max
-0.66864
-0.49161
-0.03679
0.50378
0.65122
Coefficients:
Estimate
Std. Error t value Pr(>|t|)
(Intercept)
6.003e-01
2.427e-01
2.474
0.0137 *
xage
3.199e-03
3.427e-03
0.933
0.3511
xeduc
-1.501e-02
1.634e-02
-0.918
0.3590
xblack
6.141e-05
7.408e-02
0.001
0.9993
xhispan
1.391e-02
1.208e-01
0.115
0.9084
xmarried
-1.328e-02
6.729e-02
-0.197
0.8437
xnodegree
-3.023e-02
7.144e-02
-0.423
0.6723
xre74
6.754e-06
9.864e-06
0.685
0.4939
xre75
-9.848e-06
1.279e-05
-0.770
0.4417
xu74
2.179e-02
1.027e-01
0.212
0.8321
xu75
-2.642e-02
8.327e-02
-0.317
0.7512
15.6
Discussion
With many covariates, matching based on the original covariates may suffer
from the curse of dimensionality. Rosenbaum and Rubin (1983b) suggested
to use matching based on the estimated propensity score. Abadie and Imbens
(2016) provided a form theory for this strategy.
15.7
Homework Problems
15.1
Linear expansions of the bias-corrected estimators
Prove Propositions 15.1 and 15.3.
15.2
Doubly robust form of the bias-corrected matching estimator for τ
Prove Proposition 15.2.
15.3
Doubly robust form of the bias-corrected matching estimator for τt
Prove Proposition 15.4.
