# III Observational studies > The Average Causal Effect on the Treated Units and Other Estimands > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 215-219. Cite as [Ding/091_homework_problems.md p.N].

<!-- p.215 -->
13.5 Homework Problems
189
13.5
Homework Problems
13.1
Comparing τT, τC, and τ
Assume Z
{Y (1), Y (0)} | X. Recall e(X) = pr(Z = 1 | X) is the propensity
score, e = pr(Z = 1) is the marginal probability of the treatment, and τ(X) =
E{Y (1) −Y (0) | X} is the CATE. Show that
τT −τ = cov{e(X), τ(X)}
e
,
τC −τ = −cov{e(X), τ(X)}
1 −e
.
Remark: The results above also imply that τT−τC = cov{e(X), τ(X)}/{e(1−
e)}. So the differences among τT, τC, τ depend on the covariance between the
propensity score and CATE. When e(X) and τ(X) are uncorrelated, their
differences are 0.
13.2
An algebraic fact about a regression estimator for τT
This problem provides more details for Example 13.2.
Show that if we center the covariates by Xi −ˆ¯X(1) for all units, then ˆτT
equals the coefficient of Z in the OLS fit of the outcome on the intercept, the
treatment, covariates, and their interactions.
13.3
Simulation for the average causal effect on the treated units
Chapter 12 ran some simulation studies for τ. Run similar simulation studies
for τT with either correct or incorrect propensity score or outcome models.
You can choose different model parameters, a larger number of simulation
settings, and a larger number of bootstrap replicates. Report your findings,
including at least the bias, variance, and variance estimator via the boot-
strap. You can also report other properties of the estimators, for example, the
asymptotic Normality and the coverage rates of the confidence intervals.
13.4
An alternative form of the doubly robust estimator for τT
Motivated by (13.4), we have an alternative form of doubly robust estimator
for E{Y (0) | Z = 1}:
˜µdr2
0T = E [o(X, α)(1 −Z){Y −µ0(X, β0)}]
E [o(X, α)(1 −Z)]
+ E{Zµ0(X, β0)}/e.
Show that under Assumption 13.1, ˜µdr2
0T = E{Y (0) | Z = 1} if either
e(X, α) = e(X) or µ0(X, β0) = µ0(X). Give the sample analog of the doubly
robust estimator for τT.

<!-- p.216 -->
19013 The Average Causal Effect on the Treated Units and Other Estimands
13.5
Average causal effect on the control units
Prove the identification formulas for τC, analogous to (13.1) and (13.3). Pro-
pose the doubly robust estimator for τC.
13.6
Estimating individual effect and conditional average causal effect
Assume that {Zi, Xi, Yi(1), Yi(0)}n
i=1
IID
∼{Z, X, Y (1), Y (0)}. The individual
effect is τi = Yi(1)−Yi(0) and the conditional average causal effect is τ(Xi) =
E{Yi(1) −Yi(0) | Xi}. Since we will discuss the individual effect, we do not
drop the subscript i since τ means the average causal effect, not the population
version of Y (1) −Y (0).
1.
Under randomization with Zi
{Yi(1), Yi(0)} and e = pr(Zi = 1),
show that
δi = ZiYi
e
−(1 −Zi)Yi
1 −e
is an unbiased predictor of the individual effect in the sense that
E(δi −τi) = 0
(i = 1, . . . , n).
Further show that E(δi) = τ for all i = 1, . . . , n.
2.
Under ignorability with Zi
{Yi(1), Yi(0)} | Xi and e(Xi) =
pr(Zi = 1 | Xi), show that
δi = ZiYi
e(Xi) −(1 −Zi)Yi
1 −e(Xi)
is an unbiased predictor of the individual effect and the conditional
average causal effect in the sense that
E(δi −τi) = 0,
E{δi −τ(Xi)} = 0,
(i = 1, . . . , n).
Further show that E(δi) = τ for all i = 1, . . . , n.
13.7
General estimand and (τT, τC)
Assume unconfoundedness. Show that τ h = τT if h(X) = e(X), and τ h = τC
if h(X) = 1 −e(X).
13.8
More on τO
Show that
τO = E[{1 −e(X)}τ(X) | Z = 1]
E{1 −e(X) | Z = 1}
= E{e(X)τ(X) | Z = 0}
E{e(X) | Z = 0}
.
13.9
IPW for the general estimand
Prove Theorem 13.4.

<!-- p.217 -->
13.5 Homework Problems
191
13.10
Doubly robust estimation for general estimand
For a given h(X), we have the following formulas for constructing the doubly
robust estimator for τ h:
˜µh,dr
1
=
E
Zh(X){Y −µ1(X, β1)}
e(X, α)
+ h(X)µ1(X, β1)

,
˜µh,dr
0
=
E
(1 −Z)h(X){Y −µ0(X, β0)}
1 −e(X, α)
+ h(X)µ0(X, β0)

.
Show that under ignorability and overlap,
1.
if either e(X, α) = e(X) or µ1(X, β1) = µ1(X), then ˜µh,dr
1
=
E{h(X)Y (1)};
2.
if either e(X, α) = e(X) or µ0(X, β0) = µ0(X), then ˜µh,dr
0
=
E{h(X)Y (0)};
3.
if either e(X, α) = e(X) or {µ1(X, β1) = µ1(X), µ0(X, β0) =
µ0(X)}, then
˜µh,dr
1
−˜µh,dr
0
E{h(X)}
= τ h.
Remark: Tao and Fu (2019) proved the above results. However, they hold
only for a given h(X). The most interesting cases of τT, τC and τO all have
weight depending on the propensity score e(X), which must be estimated in
the first place. The above formulas do not apply to constructing the doubly
robust estimators for τT and τC; there does not exist a doubly robust estimator
for τO.
13.11
Analyzing a dataset from the Karolinska Institute
Revisit Problem 12.5. Estimate τT based on the methods introduced in this
Chapter.
13.12
Recommended reading
Shinozaki and Matsuyama (2015) focused on τT, and Li et al. (2018a) discussed
general τ h.

<!-- p.218 -->

<!-- p.219 -->
14
Using the Propensity Score in Regressions
for Causal Effects
Since Rosenbaum and Rubin (1983b)’s seminal paper, many creative uses of
the propensity score have appeared in the literature (e.g., Bang and Robins,
2005; Robins et al., 2007; Van der Laan and Rose, 2011; Vansteelandt and
Daniel, 2014). This chapter discusses two simple methods to use the propensity
score:
1.
including the propensity score as a covariate in regressions;
2.
running regressions weighted by the inverse of the propensity score.
I choose to focus on these two methods because of the following reasons:
1.
they are easy to implement, and involve only standard statistical
software packages for regressions;
2.
their properties are comparable to many more complex methods;
3.
they can be easily extended to allow for flexible statistical models
including machine learning algorithms.
14.1
Regressions with the propensity score as a covariate
By Theorem 11.1, if ignorability holds conditioning on X, then it also holds
conditioning on e(X):
Z
{Y (1), Y (0)} | e(X).
Analogous to (10.6), τ is also nonparametrically identified by
τ = E
h
E{Y | Z = 1, e(X)} −E{Y | Z = 0, e(X)}
i
,
which motivates methods based on regressions of Y on Z and e(X).
The simplest regression specification is the OLS fit of Y on {1, Z, e(X)},
with the coefficient of Z as an estimator, denoted by τe. For simplicity, I will
discuss the population OLS:
arg min
a,b,c E{Y −a −bZ −ce(X)}2
193
