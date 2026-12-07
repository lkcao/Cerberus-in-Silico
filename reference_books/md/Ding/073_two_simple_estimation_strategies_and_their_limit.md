# III Observational studies > Observational Studies, Selection Bias, and Nonparametric Identification of Causal Effects > Two simple estimation strategies and their limitations

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 172-175. Cite as [Ding/073_two_simple_estimation_strategies_and_their_limit.md p.N].

<!-- p.172 -->
146
10 Observational Studies
based on the outcome data-generating process. If
Y (1)
=
g1(X, V1),
Y (0)
=
g0(X, V0),
Z
=
1{g(X, V ) ≥0}
with (V1, V0)
V , then both Assumptions 10.1 and 10.2 hold. In the above
data-generating process, the “common causes” X of the treatment and the
outcome are all observed, and the remaining random components are inde-
pendent. If the data-generating process changes to
Y (1)
=
g1(X, U, V1),
Y (0)
=
g0(X, U, V0),
Z
=
1{g(X, U, V ) ≥0}
with (V1, V0)
V , then Assumptions 10.1 and 10.2 do not hold in general. The
unmeasured “common cause” U induces dependence between the treatment
and the potential outcomes even conditional on the observed covariates X. If
we do not have access to U and analyze the data based only on (Z, X, Y ), the
final estimator will be biased for the causal parameter in general. This type
of bias is called the omitted variable bias in econometrics; see Problem 16.2 in
a later chapter.
The ignorability assumption can be reasonable if we observe a rich set
of covariates X that affect the treatment and the outcome simultaneously. I
start with this assumption to discuss identification and estimation strategies
in Part III of this book. However, it is fundamentally untestable. We may
justify it based on the scientific background knowledge, but we are often not
sure whether it holds or not. Parts IV and V of this book will discuss other
strategies when the ignorability assumption is not plausible.
10.4
Two simple estimation strategies and their limita-
tions
10.4.1
Stratification or standardization based on discrete co-
variates
If the covariate Xi ∈{1, . . . , K} is discrete, then ignorability (10.10) reads as
Y (z)
Z | X = k
(z = 0, 1; k = 1, . . . , K),
which essentially assumes that the observational study is an SRE under the
superpopulation framework in Chapter 9. Therefore, we can use the estimator
ˆτ =
K
X
k=1
π[k]
n ˆ¯Y[k](1) −ˆ¯Y[k](0)
o
,

<!-- p.173 -->
10.4 Two simple estimation strategies and their limitations
147
which is identical to the stratified or post-stratified estimator discussed in
Chapter 5.
This method is still widely used in practice. Example 10.2 contains discrete
covariates, and I relegate the analysis to Problem 10.4. However, there are
several obvious difficulties in implementing this method. First, it works well
for the case with small K. For large K, it is very likely that many strata have
n[k]1 = 0 or n[k]0 = 0, leading to the poorly defined ˆτ[k]’s for those strata.
This is related to the issue of overlap which will be discussed in Chapter 20
later. Second, it is not obvious how to apply this stratification method to
multidimensional continuous or mixed covariates X. A standard method is to
create strata based on the initial covariates and then apply the stratification
method. This may result in arbitrariness in the analysis.
10.4.2
Outcome regression
The most commonly used method based on outcome regression is to run the
OLS with an additive model of the observed outcome on the treatment indi-
cator and covariates, which assumes
E(Y | Z, X) = β0 + βzZ + βT
xX.
If the above linear model is correct, then we have
τ(X)
=
E(Y | Z = 1, X) −E(Y | Z = 0, X)
=
(β0 + βz + βT
xX) −(β0 + βT
xX)
=
βz,
which implies that the causal effect is homogeneous with respect to the co-
variates. This, coupled with ignorability, implies that
τ = E{τ(X)} = βz.
Therefore, if ignorability holds and the outcome model is linear, then the aver-
age causal effect equals the coefficient of Z. This is one of the most important
applications of the linear model. However, the causal interpretation of the co-
efficient of Z is valid only under two strong assumptions: ignorability and the
linear model.
We have discussed in Chapter 6, the above procedure is suboptimal even
in CREs because it ignores the treatment effect heterogeneity induced by the
covariates. If we assume
E(Y | Z, X) = β0 + βzZ + βT
xX + βT
zxXZ,
we have
τ(X)
=
E(Y | Z = 1, X) −E(Y | Z = 0, X)
=
(β0 + βz + βT
xX + βT
zxX) −(β0 + βT
xX)
=
βz + βT
zxX,

<!-- p.174 -->
148
10 Observational Studies
which, coupled with ignorability, implies that
τ = E{τ(X)} = E(βz + βT
zxX) = βz + βT
zxE(X).
The estimator for τ is then ˆβz + ˆβT
zx ¯X, where ˆβz is the regression coefficient of
Z and ¯X is the sample mean of X. If we center the covariates to ensure ¯X = 0,
then the estimator is simply the regression coefficient of Z. To simplify the
procedure, we usually center the covariates at the beginning; also recall Lin
(2013)’s estimator introduced in Chapter 6. Rosenbaum and Rubin (1983b)
and Hirano and Imbens (2001) discussed this estimator.
In general, we can use other more complex models to estimate the causal
effects. For example, if we build two predictors ˆµ1(X) and ˆµ0(X) based on
the treated and control data, respectively, then we have an estimator for the
conditional average causal effect
ˆτ(X) = ˆµ1(X) −ˆµ0(X)
and an estimator for the average causal effect:
ˆτ reg = n−1
n
X
i=1
{ˆµ1(Xi) −ˆµ0(Xi)}.
The estimator ˆτ above has the same form as the projective estimator discussed
in Chapter 6. It is sometimes called the outcome regression estimator. The
OLS-based estimators above are special cases. We can use the nonparametric
bootstrap (see Chapter A.6) to estimate the standard error of the outcome
regression estimator.
I give another example for binary outcomes below.
Example 10.4 (outcome regression estimator for binary outcomes)
With a binary outcome, we may model Y using a logistic model
E(Y | Z, X) = pr(Y = 1 | Z, X) =
eβ0+βzZ+βT
xX
1 + eβ0+βzZ+βTxX ,
then based on the estimators of the coefficients ˆβ0, ˆβz, ˆβx, we have the following
estimator for the average causal effect:
ˆτ = n−1
n
X
i=1
(
e ˆβ0+ ˆβz+ ˆβT
xXi
1 + e ˆβ0+ ˆβz+ ˆβTxXi −
e ˆβ0+ ˆβT
xXi
1 + e ˆβ0+ ˆβTxXi
)
.
This estimator is not simply the coefficient of the treatment in the logistic
model.4 It is a nonlinear function of all the coefficients as well as the em-
pirical distribution of the covariates. In econometrics, this estimator is called
4If the logistic outcome model is correct, then ˆβz estimates the conditional odds ratio of
the treatment on the outcome given covariates, which does not equal τ. Freedman (2008c)
gave a warning of using the logistic regression coefficient to estimate τ in CREs. See Chapter
B for more details of the logistic regression.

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
