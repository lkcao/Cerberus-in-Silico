# IV Difficulties and challenges of observational studies > Sensitivity Analysis for the Average Causal Effect with Unmeasured Confounding > Sensitivity analysis for the average causal effect

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 276-280. Cite as [Ding/120_sensitivity_analysis_for_the_average_causal_effe.md p.N].

<!-- p.276 -->
250
18 Sensitivity Analysis for Average Causal Effect
assumptions. Manski (2003) surveyed many strategies. For instance, we may
believe that the treatment does not harm any units, so the monotonicity
assumption holds: Y (1) ≥Y (0). Then the lower bound on τ is zero but the
upper bound is unchanged. Another type of assumption is Z = I{Y (1) ≥
Y (0)}, that is, the treatment selection is based on the difference between the
latent potential outcomes. This assumption can also improve the bounds on τ.
A more detailed discussion of this approach is beyond the scope of this book.
18.3
Sensitivity analysis for the average causal effect
The first strategy is optimistic and assumes that the potential outcomes do
not differ across treatment and control groups, conditional on the observed
covariates. The second strategy is pessimistic and does not infer the coun-
terfactual means based on the observed data at all. The following strategy is
in-between.
18.3.1
Identification formulas
Define
E{Y (1) | Z = 1, X}
E{Y (1) | Z = 0, X} = ε1(X),
E{Y (0) | Z = 1, X}
E{Y (0) | Z = 0, X} = ε0(X),
which are the sensitivity parameters. For simplicity, we can further assume
that they are constant independent of X. In practice, we need to fix them or
vary them in a pre-specified range. Recall that µ1(X) = E(Y | Z = 1, X) and
µ0(X) = E(Y | Z = 0, X) are the conditional mean functions of the observed
outcomes under treatment and control, respectively. We can identify the two
counterfactual means and the average causal effect as follows.
Theorem 18.1 With known ε1(X) and ε0(X), we have
E{Y (1) | Z = 0}
=
E {µ1(X)/ε1(X) | Z = 0} ,
E{Y (0) | Z = 1}
=
E {µ0(X)ε0(X) | Z = 1}
and therefore
τ
=
E{ZY + (1 −Z)µ1(X)/ε1(X)}
−E{Zµ0(X)ε0(X) + (1 −Z)Y }
(18.1)
=
E{Zµ1(X) + (1 −Z)µ1(X)/ε1(X)}
−E{Zµ0(X)ε0(X) + (1 −Z)µ0(X)}.
(18.2)

<!-- p.277 -->
18.3 Sensitivity analysis for the average causal effect
251
I leave the proof of Theorem 18.1 to Problem 18.1. With the fitted out-
come model, (18.1) and (18.2) motivate the following predictive and projective
estimators for τ:
ˆτ pred
=
(
n−1
n
X
i=1
ZiYi + n−1
n
X
i=1
(1 −Zi)ˆµ1(Xi)/ε1(Xi)
)
−
(
n−1
n
X
i=1
Ziˆµ0(Xi)ε0(Xi) + n−1
n
X
i=1
(1 −Zi)Yi
)
,
and
ˆτ proj
=
(
n−1
n
X
i=1
Ziˆµ1(Xi) + n−1
n
X
i=1
(1 −Zi)ˆµ1(Xi)/ε1(Xi)
)
−
(
n−1
n
X
i=1
Ziˆµ0(Xi)ε0(Xi) + n−1
n
X
i=1
(1 −Zi)ˆµ0(Xi)
)
.
The terminology “predictive” and “projective” is from the survey sampling
literature (Firth and Bennett, 1998; Ding and Li, 2018); see also Chapter
6.2.2.2. The estimators ˆτ pred and ˆτ proj differ slightly: the former uses the
observed outcomes when available, whereas the latter replaces the observed
outcomes with the fitted values.
More interesting, we can also identify τ by an inverse probability weighting
formula.
Theorem 18.2 With known ε1(X) and ε0(X), we have
E{Y (1)} = E

w1(X)
Z
e(X)Y

,
E{Y (0)} = E

w0(X)
1 −Z
1 −e(X)Y

,
where
w1(X) = e(X) + {1 −e(X)}/ε1(X),
w0(X) = e(X)ε0(X) + 1 −e(X).
I leave the proof of Theorem 18.2 to Problem 18.2. Theorem 18.2 modifies
the classic IPW formulas with two extra factors w1(X) and w0(X), which
depend on both the propensity score and the sensitivity parameters. With the
fitted propensity scores, Theorem 18.2 motivates the following estimators for
τ:
ˆτ ht
=
n−1
n
X
i=1
{ˆe(Xi)ε1(Xi) + 1 −ˆe(Xi)}ZiYi
ε1(Xi)ˆe(Xi)
−n−1
n
X
i=1
{ˆe(Xi)ε0(Xi) + 1 −ˆe(Xi)}(1 −Zi)Yi
1 −ˆe(Xi)

<!-- p.278 -->
252
18 Sensitivity Analysis for Average Causal Effect
and
ˆτ haj
=
n
X
i=1
{ˆe(Xi)ε1(Xi) + 1 −ˆe(Xi)}ZiYi
ε1(Xi)ˆe(Xi)
.
n
X
i=1
Zi
ˆe(Xi)
−n−1
n
X
i=1
{ˆe(Xi)ε0(Xi) + 1 −ˆe(Xi)}(1 −Zi)Yi
1 −ˆe(Xi)
.
n
X
i=1
1 −Zi
1 −ˆe(Xi).
More interestingly, with fitted propensity score and outcome models, the
following estimator for τ is doubly robust:
ˆτ ht = ˆτ ht −n−1
n
X
i=1
{Zi −ˆe(Xi)}

ˆµ1(Xi)
ˆe(Xi)ε1(Xi) + ˆµ0(Xi)ε0(Xi)
1 −ˆe(Xi)

.
That is, with known ε1(Xi) and ε0(Xi), the estimator ˆτ dr is consistent for τ if
either the propensity score model or the outcome model is correctly specified.
We can use the bootstrap to approximate the variance of the above estimators.
See Lu and Ding (2023) for technical details.
When ε1(Xi) = ε0(Xi) = 1, the above estimators reduce to the predictive
estimator, IPW estimator, and the doubly robust estimators introduced in
Part III.
18.3.2
Example
18.3.2.1
R functions for sensitivity analysis
The following R function can compute the point estimates for sensitivity anal-
ysis.
OS_est_sa = function(z, y, x, out.family = gaussian ,
truncps = c(0, 1), e1 = 1, e0 = 1)
{
## fitted
propensity
score
pscore
= glm(z ~ x, family = binomial)$fitted.values
pscore
= pmax(truncps [1], pmin(truncps [2], pscore ))
## fitted
potential
outcomes
outcome1 = glm(y ~ x, weights = z,
family = out.family)$fitted.values
outcome0 = glm(y ~ x, weights = (1 - z),
family = out.family)$fitted.values
## outcome
regression
estimator
ace.reg
= mean(z*y) + mean ((1-z)*outcome1/e1) -
mean(z*outcome0*e0) - mean ((1-z)*y)
## IPW
estimators
w1 = pscore + (1- pscore)/e1
w0 = pscore*e0 + (1- pscore)

<!-- p.279 -->
18.4 Sensitivity analysis for the average causal effect
253
ace.ipw0 = mean(z*y*w1/pscore) -
mean ((1 - z)*y*w0/(1 - pscore ))
ace.ipw
= mean(z*y*w1/pscore)/mean(z/pscore) -
mean ((1 - z)*y*w0/(1 - pscore ))/mean ((1 - z)/(1 - pscore ))
## doubly
robust
estimator
aug = outcome1/pscore/e1 + outcome0*e0/(1- pscore)
ace.dr
= ace.ipw0 + mean ((z-pscore)*aug)
return(c(ace.reg , ace.ipw0 , ace.ipw , ace.dr))
}
I relegate the calculation of the standard errors to Problem 18.3.
18.3.2.2
Revisit Example 10.3
With
ε1(X) = ε0(X) ∈{1/2, 1/1.7, 1/1.5, 1/1.3, 1, 1.3, 1.5, 1.7, 2},
we obtain an array of doubly robust estimates of τ based on the following R
code:
> nhanes_bmi = read.csv("nhanes_bmi.csv")[,
-1]
> z = nhanes_bmi$School_meal
> y = nhanes_bmi$BMI
> x = as.matrix(nhanes_bmi[, -c(1, 2)])
> x = scale(x)
>
>
> E1 = c(1/2, 1/1.7, 1/1.5, 1/1.3, 1, 1.3, 1.5, 1.7, 2)
> E0 = c(1/2, 1/1.7, 1/1.5, 1/1.3, 1, 1.3, 1.5, 1.7, 2)
> EST = outer(E1 , E0)
> ll1 = length(E1)
> ll0 = length(E0)
> for(i in 1:ll1)
+
for(j in 1:ll0)
+
EST[i, j] = OS_est_sa(z, y, x, e1 = E1[i], e0 = E0[j])[4]
Table 18.2 presents the point estimates. The signs of the estimates are not
sensitive to sensitivity parameters larger than 1, but they are quite sensitive
to sensitivity parameters smaller than 1. When the participants of the meal
plan tend to have higher BMI (that is, ε1(X) > 1 and ε0(X) > 1), the average
causal effect of the meal plan on BMI is negative. However, this conclusion
can be quite sensitive if the participants of the meal plan tend to have lower
BMI.

<!-- p.280 -->
254
18 Sensitivity Analysis for Average Causal Effect
TABLE 18.2: Sensitivity analysis for the average causal effect
1/2
1/1.7
1/1.5
1/1.3
1
1.3
1.5
1.7
2
1/2
11.62
10.44
9.40
8.03
4.96
0.97
-1.69
-4.35
-8.34
1/1.7
9.22
8.05
7.00
5.64
2.57
-1.42
-4.08
-6.75
-10.74
1/1.5
7.63
6.45
5.41
4.05
0.97
-3.02
-5.68
-8.34
-12.33
1/1.3
6.03
4.86
3.81
2.45
-0.62
-4.61
-7.27
-9.94
-13.93
1
3.64
2.47
1.42
0.06
-3.01
-7.01
-9.67
-12.33
-16.32
1.3
1.80
0.63
-0.42
-1.78
-4.85
-8.85
-11.51
-14.17
-18.16
1.5
0.98
-0.19
-1.24
-2.60
-5.67
-9.66
-12.33
-14.99
-18.98
1.7
0.36
-0.82
-1.86
-3.23
-6.30
-10.29
-12.95
-15.61
-19.60
2
-0.35
-1.52
-2.57
-3.93
-7.00
-10.99
-13.65
-16.32
-20.31
18.4
Homework Problems
18.1
Proof of Theorem 18.1
Prove Theorem 18.1.
18.2
Proof of Theorem 18.2
Prove Theorem 18.2.
18.3
Standard errors in sensitivity analysis
Chapter 18.3.2 only presents the point estimates. Report the corresponding
bootstrap standard errors.
18.4
Sensitivity analysis for the average causal effect on the treated units τT
This problem extends Chapter 13 to allow for unmeasured confounding for
estimating
τT = E{Y (1) −Y (0) | Z = 1} = E(Y | Z = 1) −E{Y (0) | Z = 1}.
We can easily estimate E(Y
| Z = 1) by the sample moment, ˆµt1 =
Pn
i=1 ZiYi/ Pn
i=1 Zi. The only counterfactual term is E{Y (0) | Z = 1}. There-
fore, we only need the sensitivity parameter ε0(X). We have the following two
identification formulas with a known ε0(X).
Theorem 18.3 With known ε0(X), we have
E{Y (0) | Z = 1}
=
E {Zµ0(X)ε0(X)} /e
=
E

e(X)ε0(X)
1 −Z
1 −e(X)Y

/e,
where e = pr(Z = 1)
