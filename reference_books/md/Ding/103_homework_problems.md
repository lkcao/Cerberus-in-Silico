# III Observational studies > Matching in Observational Studies > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 240-243. Cite as [Ding/103_homework_problems.md p.N].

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

<!-- p.241 -->
15.7 Homework Problems
215
15.4
Revisit Example 10.3
Analyze the dataset in Example 10.3 using the matching estimator. Compare
the results with previous results. You should check the covariate balance before
and after matching. You can also choose a different number of matches for the
matching estimator. Moreover, you can even apply various estimators to the
matched data. Are your results sensitive to your choices?
15.5
Revisit Chapter 15.5
Chapter 15.5 analyzed the LaLonde observational study using matching.
Matching performs well because it gives an estimator that is close to the ex-
perimental gold standard. Reanalyze the data using the outcome regression,
propensity score stratification, two IPW, and the doubly robust estimators.
Compare the results to the matching estimator and to the estimator from the
experimental gold standard.
Note that you have many choices. For example, the number of strata for
stratification and the threshold to trim to data based on the estimated propen-
sity scores. You may consider fitting different propensity score and outcome
models, e.g., including some quadratic terms of the basic covariates. You can
even apply these estimators to the matched data.
This is a classic dataset and hundreds of papers have used it. You can read
some references (Dehejia and Wahba, 1999; Hainmueller, 2012) and you can
also be creative in your data analysis.
15.6
Data re-analyses
Ho et al. (2007) is an influential paper in political science, based on which
the authors have developed an R package MatchIt (Ho et al., 2011). Ho et al.
(2007) analyzed two datasets, both of which are available from the Harvard
Dataverse.
Re-analyze these two datasets using the methods discussed so far. You can
also try other methods as long as you can justify them.
15.7
Recommended reading
The literature on matching estimators is massive, and three excellent review
papers are Sekhon (2009), Stuart (2010), and Imbens (2015).

<!-- p.242 -->

<!-- p.243 -->
Part IV
Difficulties and challenges
of observational studies
