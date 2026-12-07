# III Observational studies > The Average Causal Effect on the Treated Units and Other Estimands > Other estimands

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 213-215. Cite as [Ding/090_other_estimands.md p.N].

<!-- p.213 -->
13.4 Other estimands
187
ATT.est(z[id.boot], y[id.boot], x[id.boot , ],
out.family , Utruncps)
})
boot.se
= apply(boot.est , 1, sd)
res
= rbind(point.est , boot.se)
rownames(res) = c("est", "se")
colnames(res) = c("reg0", "reg", "HT", "Hajek", "DR")
return(res)
}
Now we re-analyze the data in Example 10.3 to estimate τT. We obtain
reg0
reg
HT
Hajek
DR
est 0.061
-0.351
-1.992
-0.351
-0.187
se
0.227
0.258
0.705
0.328
0.287
without truncating the estimated propensity scores, and
reg0
reg
HT
Hajek
DR
est 0.061
-0.351
-0.597
-0.192
-0.230
se
0.223
0.255
0.579
0.302
0.276
by truncating the estimated propensity scores from the above at 0.9. The HT
estimator is sensitive to the truncation as expected. The regression estima-
tor in Example 13.1 is quite different from other estimators. It imposes an
unnecessary assumption that the regression functions in the treatment and
control group share the same coefficient of X. The regression estimator in
Example 13.2 is much closer to the Hajek and doubly robust estimators. The
estimates above are slightly different from those in Section 12.3.3, suggesting
the existence of treatment effect heterogeneity across τT and τ.
13.4
Other estimands
Li et al. (2018a) gave a unified discussion of the causal estimands in observa-
tional studies. Starting from the conditional average causal effect τ(X), they
proposed a general class of estimands
τ h = E{h(X)τ(X)}
E{h(X)}
indexed by a weighting function h(X) with E{h(X)} ̸= 0. The normalization
in the denominator is to ensure that a constant causal effect τ(X) = τ averages
to the same τ.

<!-- p.214 -->
18813 The Average Causal Effect on the Treated Units and Other Estimands
Under ignorability,
τ h = E[h(X){µ1(X) −µ0(X)}]
E{h(X)}
which motivates the outcome regression estimator
ˆτ h =
Pn
i=1 h(Xi){ˆµ1(Xi) −ˆµ0(Xi)}
Pn
i=1 h(Xi)
.
Moreover, we can show that τ h has the following weighting form:
Theorem 13.4 Under the ignorability and overlap assumption, we have
τ h = E
ZY h(X)
e(X)
−(1 −Z)Y h(X)
1 −e(X)

/E{h(X)}.
The proof of Theorem 13.4 is similar to those of Theorems 11.2 and 13.2
which is relegated to Problem 13.9. Based on Theorem 13.4, we can construct
the corresponding IPW estimator for τ h.
By Theorem 13.4, each unit is associated with the weight due to the defini-
tion of the estimand as well as the weight due to the inverse of the propensity
score. Finally, the treated units are weighted by h(X)/e(X) and the control
units are weighted by h(X)/{1−e(X)}. Li et al. (2018a, Table 1) summarized
several estimands, and I present a part of it below:
population
h(X)
estimand
weights
combined
1
τ
1/e(X) and 1/{1 −e(X)}
treated
e(X)
τT
1 and e(X)/{1 −e(X)}
control
1 −e(X)
τC
{1 −e(X)}/e(X) and 1
overlap
e(X){1 −e(X)}
τO
1 −e(X) and e(X)
The overlap population and the corresponding estimand
τO = E [e(X){1 −e(X)}τ(X)]
E [e(X){1 −e(X)}]
is new to us. This estimand has the largest weight for units with e(X) = 1/2
and down weights the units with extreme propensity scores. A nice feature
of this estimand is that its IPW estimator is stable without the possibly ex-
tremely small values of e(X) and 1−e(X) in the denominator. If e(X)
τ(X)
including the special case of τ(X) = τ, the parameter τO reduces to τ. In gen-
eral, however, the estimand τO may cause controversy because it changes the
initial population and depends on the propensity score which may be misspec-
ified in practice. Li et al. (2018a) and Li et al. (2019) gave some justifications
and numerical evidence. This estimand will appear again in Chapter 14.
We can also construct the doubly robust estimator for τ h. I relegate the
details to Problem 13.10.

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
