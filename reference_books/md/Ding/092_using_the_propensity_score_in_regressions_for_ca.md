# III Observational studies > Using the Propensity Score in Regressions for Causal Effects

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 219-219. Cite as [Ding/092_using_the_propensity_score_in_regressions_for_ca.md p.N].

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
