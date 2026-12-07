# II Randomized experiments > Rerandomization and Regression Adjustment > Regression adjustment

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 111-118. Cite as [Ding/042_regression_adjustment.md p.N].

<!-- p.111 -->
6.2 Regression adjustment
85
overly conservative and overcovers τ even if the individual causal effects are
constant. Li et al. (2018b) proposed to construct confidence intervals based on
Theorem 6.1. We omit the discussion here but will come back to the inference
issue in Section 6.3.
6.2
Regression adjustment
What if we do not conduct rerandomization in the design stage but want
to adjust for covariate imbalance in the analysis stage of the CRE? We will
discuss several regression adjustment strategies.
6.2.1
Covariate-adjusted FRT
The covariates X are all fixed, and furthermore, under H0f, the observed
outcomes are all fixed. Therefore, we can simulate the distribution of any test
statistic T = T(Z, Y , X) and calculate the p-value. The basic idea of the FRT
remains the same in the presence of additional covariates.
There are two general strategies to construct the test statistic. Problem 3.6
before hints at both of them. I summarize them below, using the terminology
from Zhao and Ding (2021a).
Definition 6.2 (pseudo-outcome strategy for covariate-adjusted FRT)
We can construct the test statistic based on residuals from fitted statistical
models. We can regress Yi on Xi to obtain residual ˆεi, and then treat ˆεi as the
pseudo outcome to construct test statistics.
Definition 6.3 (model-output strategy for covariate-adjusted FRT)
We can use a regression coefficient as a test statistic. We can regress Yi on
(Zi, Xi) to obtain the coefficient of Zi as the test statistic.
In the pseudo-outcome strategy in Definition 6.2, the regression of Yi on Xi
should not include the treatment Zi because we want to ensure that the pseudo
outcome satisfies H0f if the original outcome satisfies H0f. In the model-
output strategy in Definition 6.3, the regression of Yi on (Zi, Xi) includes
the treatment Zi because we want to use the coefficient of Zi to measure
the deviation from H0f. Computationally, in strategy one, we only need to
run regression once, whereas in strategy two, we need to run regression many
times.
In the above, “regression” is a generic term, which can be linear regression,
logistic regression, or even machine learning algorithms. The FRT with any
test statistics from these two strategies will be finite-sample exact under H0f
although they differ under alternative hypotheses. The rest of this section will
review some test statistics based on OLS.

<!-- p.112 -->
86
6 Rerandomization and Regression Adjustment
6.2.2
Analysis of covariance and extensions
Now we turn to direct estimation of the average causal effect τ that adjusts
for the observed covariates.
Historically, Fisher (1925) proposed to use the analysis of covariance (AN-
COVA) to improve estimation efficiency. This remains a standard strategy in
many fields. He suggested running the OLS of Yi on (1, Zi, Xi) and obtaining
the coefficient of Zi as an estimator for τ. Let ˆτF denote Fisher’s ANCOVA
estimator.
A former Berkeley Statistics Professor, David A. Freedman, reanalyzed
Fisher’s ANCOVA under Neyman (1923)’s potential outcomes framework.
Freedman (2008a,b) found the following negative results:
1. ˆτF is biased, but the simple difference in means ˆτ is unbiased.
2. The asymptotic variance of ˆτF may be even larger than that of ˆτ
when n1 ̸= n0.
3. The standard error from the OLS is inconsistent for the true stan-
dard error of ˆτF under the CRE.
A former Berkeley Ph.D. student, Winston Lin, wrote a thesis in response
to Freedman’s critiques. Lin (2013) found the following positive results:
1. The bias of ˆτF is small in large samples, and it goes to zero as the
sample size approaches infinity.
2. We can improve the asymptotic efficiency of both ˆτ and ˆτF by using
the coefficient of Zi in the OLS of Yi on (1, Zi, Xi, Zi × Xi). Let ˆτL
denote Lin (2013)’s estimator. Moreover, the EHW standard error
is a conservative estimator for the true standard error of ˆτL under
the CRE.
3. The EHW standard error2 for ˆτF in the OLS fit of Yi on (1, Zi, Xi)
is a conservative estimator for the true standard error of ˆτF under
the CRE.
6.2.2.1
Some heuristics for Lin (2013)’s results
Neyman (1923)’s result demonstrates that the variance of the difference-in-
means estimator ˆτ depends on the variances of the potential outcomes. Intu-
itively, we can reduce the variance of the estimator by reducing the variances
2Without covariates, the HC2 correction yields identical variance estimator as Neyman
(1923)’s classic one; see Problem 4.3. For coherence, we can also use the HC2 correction for
Lin (2013)’s estimator with covariate adjustment. When the number of covariates is small
compared with the sample size and the covariates do not contain outliers, the variants of the
EHW standard error perform similarly to the original one. When the number of covariates
is large compared with the sample size or the covariates contain outliers, the variants can
outperform the original one. In those cases, Lei and Ding (2021) recommend using the HC3
variant of the EHW standard error.

<!-- p.113 -->
6.2 Regression adjustment
87
of the potential outcomes. A family of linearly adjusted estimators is
ˆτ(β1, β0)
=
n−1
1
n
X
i=1
Zi(Yi −βT
1Xi) −n−1
0
n
X
i=1
(1 −Zi)(Yi −βT
0Xi)(6.2)
=
n ˆ¯Y (1) −βT
1 ˆ¯X(1)
o
−
n ˆ¯Y (0) −βT
0 ˆ¯X(0)
o
,
(6.3)
where { ˆ¯Y (1), ˆ¯Y (0)} are the sample means of the outcomes, and { ˆ¯X(1), ˆ¯X(0)}
are the sample means of the covariates. This covariate-adjusted estimator
ˆτ(β1, β0) tries to reduce the variance of ˆτ by residualizing the potential out-
comes. It reduces to ˆτ with β1 = β0 = 0. It has mean τ for any fixed values
of β1 and β0 because ¯X = 0. We are interested in finding the (β1, β0) that
minimize the variance of ˆτ(β1, β0). This estimator is essentially the difference
in means of the adjusted potential outcomes {Yi(1) −βT
1Xi, Yi(0) −βT
0Xi}n
i=1.
Applying Neyman (1923)’s result, this estimator has variance
var{ˆτ(β1, β0)} = S2(1; β1)
n1
+ S2(0; β0)
n0
−S2(τ; β1, β0)
n
,
where S2(z; βz) (z = 1, 0) and S2(τ; β1, β0) are the finite population variances
of the adjusted potential outcomes and individual causal effects, respectively;
moreover, a conservative variance estimate is
ˆV (β1, β0) =
ˆS2(1; β1)
n1
+
ˆS2(0; β0)
n0
,
where
ˆS2(1; β1)
=
(n1 −1)−1
n
X
i=1
Zi(Yi −γ1 −βT
1Xi)2,
ˆS2(0; β0)
=
(n0 −1)−1
n
X
i=1
(1 −Zi)(Yi −γ0 −βT
0Xi)2
are the sample variances of the adjusted potential outcomes with γ1 and γ0
being the sample means of Yi −βT
1Xi under treatment and Yi −βT
0Xi under
control. To minimize ˆV (β1, β0), we need to solve two OLS problems3:
min
γ1,β1
n
X
i=1
Zi(Yi −γ1 −βT
1Xi)2,
min
γ0,β0
n
X
i=1
(1 −Zi)(Yi −γ0 −βT
0Xi)2.
We run OLS of Yi on Xi for the treatment and control groups separately and
obtain (ˆγ1, ˆβ1) and (ˆγ0, ˆβ0). The final estimator is
ˆτ(ˆβ1, ˆβ0)
=
n−1
1
n
X
i=1
Zi(Yi −ˆβT
1Xi) −n−1
0
n
X
i=1
(1 −Zi)(Yi −ˆβT
0Xi)
=
n ˆ¯Y (1) −ˆβT
1 ˆ¯X(1)
o
−
n ˆ¯Y (0) −ˆβT
0 ˆ¯X(0)
o
.
3We can also minimize the true variance of ˆτ(β1, β0). See Problem 6.6 for more details.

<!-- p.114 -->
88
6 Rerandomization and Regression Adjustment
From the properties of the OLS fits (see (B.5)), we know
ˆ¯Y (1) = ˆγ1 + ˆβT
1 ˆ¯X(1),
ˆ¯Y (0) = ˆγ0 + ˆβT
0 ˆ¯X(0).
Therefore, we can rewrite the estimator as
ˆτ(ˆβ1, ˆβ0) = ˆγ1 −ˆγ0
(6.4)
The equivalent form in (6.4) suggests that we can obtain ˆτ(ˆβ1, ˆβ0) from a
single OLS fit below.
Proposition 6.2 The estimator ˆτ(ˆβ1, ˆβ0) in (6.4) equals the coefficient of Zi
in the OLS fit of Yi on (1, Zi, Xi, Zi ×Xi), which is Lin (2013)’s estimator ˆτL
introduced before.
I leave the proof of Proposition 6.2 to Problem 6.7, which is a pure linear
algebra fact.
Based on the discussion above, a conservative variance estimator for ˆτL is
ˆV (ˆβ1, ˆβ0)
=
1
n1(n1 −1)
n
X
i=1
Zi(Yi −ˆγ1 −ˆβT
1Xi)2
+
1
n0(n0 −1)
n
X
i=1
(1 −Zi)(Yi −ˆγ0 −ˆβT
0Xi)2.
Based on quite technical calculations, Lin (2013) further showed that the
EHW standard error from the OLS in Proposition 6.2 is almost identical to
ˆV (ˆβ1, ˆβ0) which is a conservative estimator of the true standard error of ˆτL
under the CRE. Intuitively, this is because we do not assume that the linear
model is correctly specified, and the EHW standard error is robust to model
misspecification.
There is a subtle issue with the discussion above. The variance formula
var{ˆτ(β1, β0)} works for fixed (β1, β0), but the estimator ˆτ(ˆβ1, ˆβ0) uses two
estimated coefficients (ˆβ1, ˆβ0). The additional uncertainty in the estimated
coefficients may cause finite-sample bias in the final estimator. Lin (2013)
showed that this issue goes away asymptotically because ˆτ(ˆβ1, ˆβ0) behaves
similarly to ˆτ(˜β1, ˜β0), where ˜β1 and ˜β0 are the limit of ˆβ1 and ˆβ0, respectively.
Heuristically, the difference between ˆτ(ˆβ1, ˆβ0) and ˆτ(˜β1, ˜β0) depends on
(ˆβz −˜βz)T ˆ¯X(z),
(z = 0, 1)
which is a product of two terms of small order. As a warning, the asymptotic
theory requires a large sample size and some regularity conditions on the
potential outcomes and covariates. In finite samples, regression adjustment can
be even harmful due to the additional uncertainty in the estimated coefficients
ˆβ1 and ˆβ0.

<!-- p.115 -->
6.2 Regression adjustment
89
TABLE 6.1: Predicting the potential outcomes
X
Z
Y (1)
Y (0)
ˆY (1)
ˆY (0)
X1
1
Y1(1)
?
ˆµ1(X1)
ˆµ0(X1)
...
Xn1
1
Yn1(1)
?
ˆµ1(Xn1)
ˆµ0(Xn1)
Xn1+1
0
?
Yn1+1(0)
ˆµ1(Xn1+1)
ˆµ0(Xn1+1)
...
Xn
0
?
Yn(0)
ˆµ1(Xn)
ˆµ0(Xn)
6.2.2.2
Understanding Lin (2013)’s estimator via predicting the
potential outcomes
We can view Lin (2013)’s estimator as a predictive estimator based on OLS
fits of the potential outcomes on the covariates. We build a prediction model
for Y (1) based on X using the data from the treatment group:
ˆµ1(X) = ˆγ1 + ˆβT
1X.
(6.5)
Similarly, we build a prediction model for Y (0) based on X using the data
from the control group:
ˆµ0(X) = ˆγ0 + ˆβT
0X.
(6.6)
Table 6.1 illustrates the prediction of the potential outcomes. If we predict the
missing potential outcomes, then we have the following predictive estimator:
ˆτpred = n−1
( X
Zi=1
Yi +
X
Zi=0
ˆµ1(Xi) −
X
Zi=1
ˆµ0(Xi) −
X
Zi=0
Yi
)
.
(6.7)
We can verify that with (6.5) and (6.6), the predictive estimator equals Lin
(2013)’s estimator:
ˆτpred = ˆτL.
(6.8)
If we predict all potential outcomes even if they are observed, we have the
following projective estimator:
ˆτproj = n−1
n
X
i=1
{ˆµ1(Xi) −ˆµ0(Xi)}.
(6.9)
We can verify that with (6.5) and (6.6), the projective estimator equals Lin
(2013)’s estimator:
ˆτproj = ˆτL.
(6.10)

<!-- p.116 -->
90
6 Rerandomization and Regression Adjustment
I leave the proofs of (6.8) and (6.10) to Problem 6.8.
The terminology “predictive” and “projective” is from the survey sampling
literature (Firth and Bennett, 1998; Ding and Li, 2018). The more general for-
mulas (6.7) and (6.9) are well-defined with other predictors of the potential
outcomes. To make connections with Lin (2013)’s estimator, I focus on the
linear predictors here. The predictors ˆµ1(X) and ˆµ0(X) can be quite general,
including much more complicated machine learning algorithms. However, con-
structing a point estimator is just the first step in analyzing the CRE. A more
important second step is to quantify the uncertainty associated with the es-
timator, which depends on the properties of the predictors of the potential
outcomes. Nevertheless, without doing additional theoretical analysis, we can
always use (6.7) and (6.9) as the test statistics in the FRT.
6.2.2.3
Understanding Lin (2013)’s estimator via adjusting for co-
variate imbalance
The linearly adjusted estimator has an equivalent form
ˆτ(β1, β0) = ˆτ −γTˆτX
(6.11)
where γ = n0
n β1 + n1
n β0, so we can also write it as ˆτ(γ) = ˆτ(β1, β0). Similarly,
Lin (2013)’s estimator has an equivalent form
ˆτL = ˆτ −ˆγTˆτX,
(6.12)
where ˆγ = n0
n ˆβ1 + n1
n ˆβ0. I leave the proofs of (6.11) and (6.12) to Problem 6.9.
The forms (6.11) and (6.12) are the mathematical statements of “adjusting for
the covariate imbalance.” They essentially subtract some linear combinations
of the difference in means of the covariates. Since ˆτ and ˆτX are correlated under
the CRE, the covariate adjustment with an appropriately chosen γ reduces
the variance of ˆτ. Another interesting feature of (6.11) and (6.12) is that the
final estimators depend only on γ or ˆγ, so the choice of the β-coefficients
is not unique. Li and Ding (2020) pointed out this simple fact. Therefore,
Lin (2013)’s estimator is just one of the optimal estimators. However, it can
be easily implemented via the standard OLS with the EHW standard error.
That’s why this book focuses on it.
6.2.3
Some additional remarks on regression adjustment
6.2.3.1
Duality between ReM and regression adjustment
Li et al. (2018b) pointed out that ReM and Lin (2013)’s regression adjustment
are duals in using covariates in the design and analysis stages of the experi-
ment. To be more specific, when a is small, the asymptotic distribution of ˆτ
under ReM is almost identical to the asymptotic distribution of ˆτL under the
CRE. So ReM uses covariates in the design stage and Lin (2013)’s regression
adjustment uses covariates in the analysis stage, achieving nearly the same
asymptotic efficiency gain when a is small.

<!-- p.117 -->
6.2 Regression adjustment
91
6.2.3.2
Equivalence of regression adjustment and post-stratification
If we have discrete covariate Ci with K categories, we can create K−1 centered
dummy variables
Xi = (I(Ci = 1) −π[1], . . . , I(Ci = K −1) −π[K−1])
where π[k] equals the proportion of units with Ci = k. In this case, Lin (2013)’s
regression adjustment is equivalent to post-stratification, as summarized by
the following proposition.
Proposition 6.3 ˆτL based in Xi is numerically identical to the post-
stratification estimator ˆτPS based on Ci (see Chapter 5.4).
I leave the proof of Proposition 6.3 as Problem 6.11.
6.2.3.3
Difference-in-difference as a special case of covariate ad-
justment ˆτ(β1, β0)
An important covariate X in many studies is the lagged outcome before the
treatment. For instance, the covariate X is the pre-test score if the outcome Y
is the post-test score in educational research; the covariate X is the log wage
before the job training program if the outcome Y is the log wage after the
job training program. With the lagged outcome X as a covariate, a popular
estimator is the gain score or difference-in-difference estimator with β1 = β0 =
1 in (6.2) and (6.3):
ˆτ(1, 1)
=
n−1
1
n
X
i=1
Zi(Yi −Xi) −n−1
0
n
X
i=1
(1 −Zi)(Yi −Xi)
=
n ˆ¯Y (1) −ˆ¯Y (0)
o
−
n ˆ¯X(1) −ˆ¯X(0)
o
.
The first form of ˆτ(1, 1) justifies the name gain score because it is essentially
the difference in means of the gain score gi = Yi −Xi. The second form of
ˆτ(1, 1) justifies the name difference-in-difference because it is the difference
between two differences in means. This estimator is different from Lin (2013)’s
estimator: it fixes β1 = β0 = 1 in advance while Lin (2013)’s estimator in-
volves two estimated β’s. The ˆτ(1, 1) is unbiased with a conservative variance
estimator
ˆV (1, 1)
=
1
n1(n1 −1)
n
X
i=1
Zi{gi −ˆ¯g(1)}2
+
1
n0(n0 −1)
n
X
i=1
(1 −Zi){gi −ˆ¯g(0)}2,
where ˆ¯g(1) and ˆ¯g(0) are the sample means of the gain score gi = Yi −Xi under
the treatment and control, respectively. When the lagged outcome is a strong

<!-- p.118 -->
92
6 Rerandomization and Regression Adjustment
predictor of the outcome, the gain score gi = Yi −Xi often has a much smaller
variance than the outcome itself. In this case, ˆτ(1, 1) often greatly reduces the
variance of the simple difference in means of the outcome. See Problem 6.12
for more details.
In theory, Lin (2013)’s estimator is always more efficient than ˆτ(1, 1) with
large samples. However, Lin (2013)’s estimator is biased in finite samples,
whereas ˆτ(1, 1) is always unbiased.
6.2.4
Extension to the SRE
It is possible that we have an experiment stratified on a discrete variable C
and we also observe additional covariates X. If all strata are large, then we
can obtain Lin (2013)’s estimators within strata ˆτL,[k] and obtain the final
estimator as
ˆτL,S =
K
X
k=1
π[k]ˆτL,[k].
A conservative variance estimator is
ˆVL,S =
K
X
k=1
π2
[k] ˆVehw,[k],
where ˆVehw,[k] is the EHW variance estimator from the OLS fit of the outcome
on the intercept, the treatment indicator, the covariates, and their interactions
within stratum k. Importantly, we need to center covariates by their stratum-
specific means.
6.3
Unification, combination, and comparison
Li and Ding (2020) unified the literature and showed that we can combine
rerandomization and regression adjustment. That is, if we rerandomize in
the design stage, we can use Lin (2013)’s estimator with the EHW standard
error in the analysis stage. The combination of rerandomization and regression
adjustment improves covariate balance in the design stage and estimation
efficiency in the analysis stage.
Table 6.2 summarizes the literature from Neyman (1923) to Li and Ding
(2020). Arrow 1 illustrates the efficiency gain of covariate adjustment in the
CRE: asymptotically, ˆτL has a smaller variance than ˆτ. Arrow 2 illustrates the
efficiency gain of ReM: asymptotically, ˆτ has narrower quantile ranges under
the ReM than under the CRE. Arrows 3 and 4 illustrate the benefits of the
combination of ReM and the CRE.
