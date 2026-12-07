# III Observational studies > Observational Studies, Selection Bias, and Nonparametric Identification of Causal Effects > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 175-179. Cite as [Ding/074_homework_problems.md p.N].

<!-- p.175 -->
10.5 Homework Problems
149
the “average partial effect” or “average marginal effect” of the treatment in
the logistic model. Many econometric software packages can report this es-
timator associated with the standard error. Similarly, we can also derive the
corresponding estimator based on a fully interacted logistic model; see Problem
10.3.
The above predictors for the conditional means of the outcome can also be
other machine learning tools. In particular, Hill (2011) championed the use of
tree methods for estimating τ, and Wager and Athey (2018) proposed to use
them also for estimating τ(X). Wager and Athey (2018) also combined the
tree methods with the idea of the propensity score in the next chapter. Since
then, the intersection of machine learning and causal inference has been an
active research area (e.g., Hahn et al., 2020; K¨unzel et al., 2019).
The biggest problem with the above approach based on outcome regres-
sions is its sensitivity to the specification of the outcome model. Problem 1.4
gave such an example. Depending on the incentive of empirical research and
publications, people might report their favorable causal effects estimates after
searching over a wide set of candidate models, without confessing this model
searching process. This is a major source of p-hacking in causal inference.
Problem 1.4 hinted at this issue. Leamer (1978) criticized this approach in
empirical research.
10.5
Homework Problems
10.1
A simple identity
Show that τ = pr(Z = 1)τT + pr(Z = 0)τC.
10.2
Nonparametric identification of other causal effects
Under ignorability, show that
1.
the distributional causal effect
DCEy = pr{Y (1) > y} −pr{Y (0) > y}
is nonparametrically identifiable for all y;
2.
the quantile causal effect
QCEq = quantileq{Y (1)} −quantileq{Y (0)},
is nonparametrically identifiable for all q, where quantileq{·} is the
qth quantile of a random variable.

<!-- p.176 -->
150
10 Observational Studies
Remark: In probability theory, pr{Y (z) ≤y} is the cumulative distribution
function and pr{Y (z) > y} is the survival function of the potential outcome
Y (z). The distributional causal effect compares the survival functions of the
potential outcomes under treatment and control.
The quantile causal effect compares the marginal quantiles of the potential
outcomes, which is different from the quantile of the individual causal effect
τq = quantileq{Y (1) −Y (0)}.
In fact, τq is not identifiable in the sense that the marginal distributions
pr{Y (1) ≤y} and pr{Y (0) ≤y} can not uniquely determine τq.
10.3
Outcome imputation estimator in the fully interacted logistic model
This problem extends Example 10.4.
Assume that a binary outcome follows a logistic model
E(Y | Z, X) = pr(Y = 1 | Z, X) =
eβ0+βzZ+βT
xX+βT
xzXZ
1 + eβ0+βzZ+βTxX+βTxzXZ .
What is the corresponding outcome regression estimator for the average causal
effect?
10.4
Data analysis: stratification and regression
Use the dataset
homocyst in the package
senstrat.
The outcome is
homocysteine, the homocysteine level, and the treatment is z, where z =
1 for a daily smoker and z
=
0 for a never smoker. Covariates are
female, age3, ed3, bmi3, pov2 with detailed explanations in the package, and
st is a stratum indicator, defined by all the combinations of the discrete co-
variates.
1. How many strata have only treated or control units? What is the
proportion of the units in these strata? Drop these strata and per-
form a stratified analysis of the observational study. Report the
point estimator, variance estimator, and 95% confidence interval
for the average causal effect.
2. Run the OLS of the outcome on the treatment indicator and covari-
ates without interactions. Report the coefficient of the treatment
and the robust standard error.
Drop the strata with only treated or control units. Re-run the OLS
and report the result.
3. Apply Lin (2013)’s estimator of the average causal effect. Report
the coefficient of the treatment and the robust standard error.
If you do not drop the strata with only treated or control units,
what will happen?

<!-- p.177 -->
10.5 Homework Problems
151
4. Compare the results in the above three analyses. Which one is more
credible?
10.5
Ignorability versus strong ignorability
Give an example such that the ignorability holds but the strong ignorability
does not hold.
Remark: This is related to a classic probability problem of finding three
random variables A, B, C such that
A
C and B
C but (A, B)/ C.
10.6
Recommended reading
Cochran (1965) is a classic reference on observational studies. It contains many
useful insights but does not use the formal potential outcomes framework. Dy-
lan Small founded a new journal called Observational Studies in 2015 (Small,
2015) and reprinted an old article “Observational Studies” by W. G. Cochran
as Cochran (2015). Many leading researchers also made insightful comments
on Cochran (2015).

<!-- p.178 -->

<!-- p.179 -->
11
The Central Role of the Propensity Score
in Observational Studies for Causal Effects
Rosenbaum and Rubin (1983b) proposed the key concept propensity score and
discussed its role in causal inference with observational studies. It is one of
the most cited papers in statistics, and Titterington (2013) listed it as the
second most cited paper published in Biometrika during the past 100 years.
Its number of citations has grown very fast in recent years.
Under the IID sampling assumption, we have four random variables as-
sociated with each unit: {X, Z, Y (1), Y (0)}. Following the basic probability
rules, we can factorize the joint distribution as
pr{X, Z, Y (1), Y (0)}
=
pr(X) × pr{Y (1), Y (0) | X} × pr{Z | X, Y (1), Y (0)},
where
1.
pr(X) is the covariate distribution,
2.
pr{Y (1), Y (0) | X} is the outcome distribution conditional on the
covariates X,
3.
pr{Z | X, Y (1), Y (0)} is the treatment distribution conditional on
the covariates X, also known as the treatment assignment mecha-
nism.
Usually, we do not want to model the covariates because they are background
information happening before the treatment and outcome. If we want to go
beyond the outcome model, then we must focus on the treatment assignment
mechanism, which leads to the definition of the propensity score.
Definition 11.1 (propensity score) Define
e(X, Y (1), Y (0)) = pr{Z = 1 | X, Y (1), Y (0)}
as the propensity score. Under strong ignorability, we have
e(X, Y (1), Y (0)) = pr{Z = 1 | X, Y (1), Y (0)} = pr(Z = 1 | X),
so the propensity score reduces to
e(X) = pr(Z = 1 | X),
153
