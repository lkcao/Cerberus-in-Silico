# III Observational studies > The Central Role of the Propensity Score in Observational Studies for Causal Effects > The propensity score as a dimension reduction tool

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 180-184. Cite as [Ding/076_the_propensity_score_as_a_dimension_reduction_to.md p.N].

<!-- p.180 -->
154
11 Propensity Score
the conditional probability of receiving the treatment given the observed covari-
ates.
Rosenbaum and Rubin (1983b) used e(X) = pr(Z = 1 | X) as the defi-
nition of the propensity score because they focused on observational studies
under strong ignorability. It is sometimes helpful to view e(X, Y (1), Y (0)) =
pr{Z = 1 | X, Y (1), Y (0)} as the general definition of the propensity score
even when strong ignorability fails. See Problem 11.1 for more details.
Following Rosenbaum and Rubin (1983b), this chapter will demonstrate
that e(X) is a key quantity in causal inference with observational studies
under ignorability.
11.1
The propensity score as a dimension reduction tool
11.1.1
Theory
Theorem 11.1 If Z
{Y (1), Y (0)} | X, then Z
{Y (1), Y (0)} | e(X).
Theorem 11.1 states that if strong ignorability holds conditional on co-
variates X, then it also holds conditional on the scalar propensity score e(X).
The ignorability requires conditioning on many background characteristics X
of the units, but Theorem 11.1 implies that conditioning on the propensity
score e(X) removes all confounding induced by covariates X. The original co-
variates X can be general and have many dimensions, but the propensity score
e(X) is a one-dimensional scalar variable bounded between 0 and 1. There-
fore, the propensity score reduces the dimension of the original covariates but
still maintains the ignorability. As a statistical terminology, we can view the
propensity score as a dimensional reduction tool. We will first prove Theorem
11.1 below and then give an application of the dimension reduction property
of the propensity score.
Proof of Theorem 11.1: By the definition of conditional independence, we
need to show that
pr{Z = 1 | Y (1), Y (0), e(X)} = pr{Z = 1 | e(X)}.
(11.1)

<!-- p.181 -->
11.1 The propensity score as a dimension reduction tool
155
The left-hand side of (11.1) equals
pr{Z = 1 | Y (1), Y (0), e(X)}
=
E{Z | Y (1), Y (0), e(X)}
=
E
h
E{Z | Y (1), Y (0), e(X), X} | Y (1), Y (0), e(X)
i
(tower property; see Section A.1.5)
=
E
h
E{Z | Y (1), Y (0), X} | Y (1), Y (0), e(X)
i
=
E
n
E(Z | X) | Y (1), Y (0), e(X)
o
(strong ignorability)
=
E
n
e(X) | Y (1), Y (0), e(X)
o
=
e(X).
The right-hand side of (11.1) equals
pr{Z = 1 | e(X)}
=
E{Z | e(X)}
=
E
h
E{Z | e(X), X} | e(X)
i
(tower property)
=
E
n
E(Z | X) | e(X)
o
=
E
n
e(X) | e(X)
o
=
e(X).
So the left-hand side of (11.1) equals the right-hand side of (11.1).
□
11.1.2
Propensity score stratification
Theorem 11.1 motivates a simple method for estimating causal effects: propen-
sity score stratification. Starting from the simple case, we assume that the
propensity score is known and only takes K possible values {e1, . . . , eK} with
K being much smaller than the sample size n. Theorem 11.1 reduces to
Z
{Y (1), Y (0)} | e(X) = ek
(k = 1, . . . , K).
Therefore, we have an SRE, that is, we have K independent CREs within
strata of the propensity score. We can analyze the observational data in the
same way as the SRE stratified on e(X).
In general, the propensity score is not known and is not discrete. We often
fit a statistical model for pr(Z = 1 | X) (for example, a logistic model of
the binary Z given X) to obtain the estimated propensity score ˆe(X). This
estimated propensity score can take as many values as the sample size, but we
can discretize it to approximate the simple case above. For example, we can
discretize the estimated propensity score by its K quantiles to obtain ˆe′(X):

<!-- p.182 -->
156
11 Propensity Score
ˆe′(Xi) = ek, the k/K-th quantile of ˆe(X), if ˆe(Xi) is between the (k−1)/K-th
and k/K-th quantiles of the ˆe(Xi)’s. Then
Z
{Y (1), Y (0)} | ˆe′(X) = ek
(k = 1, . . . , K).
holds approximately. So we can analyze the observational data in the same
way as the SRE stratified on ˆe′(X). The ignorability holds only approximately
given ˆe′(X). We can further use regression adjustment based on covariates to
remove bias and improve efficiency. To be more specific, we can obtain Lin
(2013)’s estimator within each stratum and construct the final estimator by
a weighted average (see Chapter 6.2.4).
With an unknown propensity score, we need to fit a statistical model to
obtain the estimated propensity score ˆe(X). This makes the final estimator
dependent on the model specification. However, the propensity score stratifi-
cation estimator only requires the correct ordering of the estimated propensity
scores rather than their exact values, which makes it relatively robust com-
pared with other methods. This robustness property of propensity score strat-
ification appeared in many numerical examples but its rigorous quantification
is still missing in the literature.
An important practical question is how to choose K? If K is too small, then
ignorability does not hold conditional on ˆe′(X) even approximately. If K is too
large, then we do not have enough units within each stratum of the estimated
propensity score and many strata have only treated or control units. Therefore,
we face a trade-off. Following Cochran (1968)’s heuristics, Rosenbaum and
Rubin (1983b) and Rosenbaum and Rubin (1984) suggested K = 5 which
removes a large amount of bias in many settings. However, with extremely
large datasets, propensity score stratification leads to biased estimators with
a fixed K (Lunceford and Davidian, 2004). It is thus reasonable to increase
K as long as each stratum still has enough treated and control units. Wang
et al. (2020) suggested a greedy choice of K, which is the maximum number of
strata such that the stratified estimator is well-defined. However, the rigorous
theory for this procedure is not fully established.
Another important practical question is how to compute the standard
errors of the estimators based on propensity score stratification. Some re-
searchers have conditioned on the discretized propensity scores ˆe′(X) and
reported standard errors based on the SRE. This effectively ignores the uncer-
tainty in the estimated propensity scores. This often leads to an overestimation
of the true variance since a surprising result in the literature is that using the
estimated propensity scores decreases the asymptotic variance for estimating
the average causal effect (Su et al., 2023). Other researchers bootstrapped the
whole procedure to account for full uncertainty. However, the theory for the
bootstrap is still unclear due to the discreteness of this estimator.

<!-- p.183 -->
11.1 The propensity score as a dimension reduction tool
157
breaks = 5
0.0
0.2
0.4
0.6
0.8
1.0
breaks = 10
0.0
0.2
0.4
0.6
0.8
1.0
breaks = 30
0.0
0.2
0.4
0.6
0.8
1.0
FIGURE 11.1: Histograms of the estimated propensity scores based on the
nhanes_bmi data: white for the control group and grey for the treatment group
11.1.3
Application
To illustrate the propensity score stratification method, I revisited Example
10.3.
> nhanes_bmi = read.csv("nhanes_bmi.csv")[,
-1]
> z = nhanes_bmi$School_meal
> y = nhanes_bmi$BMI
> x = as.matrix(nhanes_bmi[, -c(1, 2)])
> x = scale(x)
Example 10.3 introduced the covariates in the dataset. The treatment
School_meal is the indicator for participation in the school meal plan, and
the outcome BMI is the BMI.
Figure 11.1 shows the histograms of the estimated propensity scores with
different numbers of bins (K = 5, 10, 30). Based on propensity score stratifica-
tion, we can calculate the point estimators and the standard errors for differ-
ence choice of K ∈{5, 10, 20, 50, 80} as follows (with the function Neyman_SRE
defined in Chapter 5 for analyzing the SRE):
> pscore = glm(z ~ x, family = binomial)$fitted.values
> n.strata = c(5, 10, 20, 50, 80)
> strat.res = sapply(n.strata , FUN = function(nn){
+
q.pscore = quantile(pscore , (1:(nn -1))/nn)
+
ps.strata = cut(pscore , breaks = c(0,q.pscore ,1),
+
labels = 1:nn)
+
Neyman_SRE(z, y, ps.strata )})
>
> rownames(strat.res) = c("est", "se")
> colnames(strat.res) = n.strata

<!-- p.184 -->
158
11 Propensity Score
> round(strat.res , 3)
5
10
20
50
80
est
-0.116
-0.178
-0.200
-0.265
-0.204
se
0.283
0.282
0.279
0.272
NA
Increasing K from 5 to 50 reduces the standard error. However, we cannot go
as extreme as K = 80 because the standard error is not well-defined in some
strata with only one treated or one control unit. The above estimators show
a negative but insignificant effect of the meal program on BMI.
We can also compare the above estimator with the three simple regression
estimators: the one without adjusting for any covariates, and Fisher’s and
Lin’s estimators.
> DiM = lm(y ~ z)
> Fisher = lm(y ~ z + x)
> Lin = lm(y ~ z + x + z*x)
> res.regression = c(coef(DiM )[2] , hccm(DiM)[2, 2]^0.5 ,
+
coef(Fisher )[2] , hccm(Fisher )[2, 2]^0.5 ,
+
coef(Lin )[2] , hccm(Lin)[2, 2]^0.5)
> res.regression = matrix(res.regression ,
+
nrow = 2, ncol = 3)
> rownames(res.regression) = c("est", "se")
> colnames(res.regression) = c("naive", "fisher", "lin")
> round(res.regression , 3)
naive
fisher
lin
est 0.534
0.061
-0.017
se
0.225
0.227
0.226
The naive difference in means differs greatly from the other methods due to
the large imbalance in covariates. Fisher’s estimator still gives a positive point
estimate although it is not significant. Lin’s estimator and the propensity score
stratification estimators give qualitatively the same results. The propensity
score stratification estimators are stable across different choices of K.
11.2
Propensity score weighting
11.2.1
Theory
Theorem 11.2 If Z
{Y (1), Y (0)} | X and 0 < e(X) < 1, then
E{Y (1)} = E
 ZY
e(X)

,
E{Y (0)} = E
(1 −Z)Y
1 −e(X)

,
and
τ = E{Y (1) −Y (0)} = E
 ZY
e(X) −(1 −Z)Y
1 −e(X)

.
