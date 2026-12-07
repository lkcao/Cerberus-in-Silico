# III Observational studies > The Central Role of the Propensity Score in Observational Studies for Causal Effects > Propensity score weighting

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 184-189. Cite as [Ding/077_propensity_score_weighting.md p.N].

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

<!-- p.185 -->
11.2 Propensity score weighting
159
Before proving Theorem 11.2, it is important to note the additional as-
sumption 0 < e(X) < 1. It is called the overlap or positivity condition. The
formulas in Theorem 11.2 become infinity if e(X) = 0 or 1 for some values
of X. It is not a requirement only for the identification formulas based on
propensity score weighting. Although it was not stated explicitly in Theorem
10.1, the conditional expectations E(Y | Z = 1, X) and E(Y | Z = 0, X) in
the identification formula of τ in (10.6) is well defined only if 0 < e(X) < 1.
The overlap condition can be viewed as a technical condition to ensure that
the formulas in Theorems 10.1 and 11.2 are well defined. It can also cause some
philosophical issues for causal inference with observational studies. When unit
i has e(Xi) = 1, we always observe its potential outcome under the treatment,
Yi(1), but can never observe its potential outcome under the control, Yi(0). In
this case, the potential outcome Yi(0) may not even be well defined, making
the definition of the causal effect ambiguous for unit i. King and Zeng (2006)
called Yi(0) an extreme counterfactual when e(Xi) = 1, and discussed their
dangers in causal inference. A similar problem arises if unit i has e(Xi) = 0.
In sum, Z
{Y (1), Y (0)} | X requires adequate covariates to ensure
the conditional independence of the treatment and potential outcomes, and
0 < e(X) < 1 requires residual randomness in the treatment conditional on
the covariates. In fact, Rosenbaum and Rubin (1983b)’s definition of strong
ignorability includes both of these conditions. In modern literature, they are
often stated separately.
Proof of Theorem 11.2: I only prove the result for E{Y (1)} because the
proof of the result for E{Y (0)} is similar. We have
E
 ZY
e(X)

=
E
ZY (1)
e(X)

=
E

E
ZY (1)
e(X) | X

(tower property)
=
E

1
e(X)E {ZY (1) | X}

=
E

1
e(X)E(Z | X)E {Y (1) | X}

(strong ignorability)
=
E

1
e(X)e(X)E {Y (1) | X}

=
E [E {Y (1) | X}]
=
E{Y (1)}.
□

<!-- p.186 -->
160
11 Propensity Score
11.2.2
Inverse propensity score weighting estimators
Theorem 11.2 motivates the following moment estimator for the average causal
effect:
ˆτ ht = 1
n
n
X
i=1
ZiYi
ˆe(Xi) −1
n
n
X
i=1
(1 −Zi)Yi
1 −ˆe(Xi) ,
where ˆe(Xi) is the estimated propensity score. This is the inverse propensity
score weighting (IPW) estimator, which is also called the Horvitz–Thompson
(HT) estimator. Horvitz and Thompson (1952) proposed it in survey sampling
and Rosenbaum (1987a) used in causal inference with observational studies.
However, the estimator ˆτ ht has many problems. In particular, it is not in-
variant to the location transformation of the outcome. Proposition 11.1 states
this problem precisely, with the proof relegated to Problem 11.3.
Proposition 11.1 (lack of invariance for the HT estimator) If we change
Yi to Yi +c with a constant c, then the HT estimator ˆτ ht becomes ˆτ ht +c(ˆ1T −
ˆ1C), where
ˆ1T = 1
n
n
X
i=1
Zi
ˆe(Xi),
ˆ1C = 1
n
n
X
i=1
(1 −Zi)
1 −ˆe(Xi)
can be viewed as two different estimates of the constant 1.
In Proposition 11.1, I use the funny notation ˆ1T and ˆ1C because with the
true propensity score these two terms both have expectation 1; see Problem
11.3 for more details. In general, ˆ1T −ˆ1C is not zero in finite samples. Since
adding a constant to every outcome should not change the average causal
effect, the HT estimator is not reasonable because of its dependence on c. A
simple fix to the problem is to normalize the weights by ˆ1T and ˆ1C respectively,
resulting in the following estimator
ˆτ hajek =
Pn
i=1
ZiYi
ˆe(Xi)
Pn
i=1
Zi
ˆe(Xi)
−
Pn
i=1
(1−Zi)Yi
1−ˆe(Xi)
Pn
i=1
1−Zi
1−ˆe(Xi)
.
This is the Hajek estimator due to H´ajek (1971) in the context of survey
sampling with varying probabilities. We can verify that the Hajek estimator
is invariant to the location transformation. That is, if we replace Yi by Yi + c,
then ˆτ hajek remains the same; see Problem 11.3. Moreover, many numerical
studies have found that ˆτ hajek is much more stable than ˆτ ht in finite samples.
11.2.3
A problem of IPW and a fundamental problem of
causal inference
Many asymptotic analyses require a strong overlap condition
0 < αL ≤e(X) ≤αU < 1,

<!-- p.187 -->
11.2 Propensity score weighting
161
that is, the true propensity score is bounded away from 0 and 1. However,
D’Amour et al. (2021) pointed out that this is a rather strong assumption,
especially with many covariates. Chapter 20 will discuss this problem in detail.
Even if the strong overlap condition holds for the true propensity score,
the estimated propensity scores can be close to 0 or 1. When this happens, the
weighting estimators blow up to infinity, which results in extremely unstable
behavior in finite samples. We can either truncate the estimated propensity
score by changing it to
max
h
αL, min{ˆe(Xi), αU}
i
,
or trim the observations by dropping units with ˆe(Xi) outside the interval
[αL, αU]. Crump et al. (2009) suggested αL = 0.1 and αU = 0.9, and Kurth
et al. (2005) suggested αL = 0.05 and αU = 0.95. Yang and Ding (2018b)
established some asymptotic theory for trimming. Overall, although trimming
often stabilizes the IPW estimators, it also injects additional arbitrariness into
the procedure.
11.2.4
Application
The following functions can compute the IPW estimators and their bootstrap
standard errors.
ipw.est = function(z, y, x, truncps = c(0, 1))
{
## fitted
propensity
score
pscore
= glm(z ~ x, family = binomial)$fitted.values
pscore
= pmax(truncps [1], pmin(truncps [2], pscore ))
ace.ipw0 = mean(z*y/pscore - (1 - z)*y/(1 - pscore ))
ace.ipw
= mean(z*y/pscore)/mean(z/pscore) -
mean ((1 - z)*y/(1 - pscore ))/mean ((1 - z)/(1 - pscore ))
return(c(ace.ipw0 , ace.ipw))
}
ipw.boot = function(z, y, x, n.boot = 500, truncps = c(0, 1))
{
point.est
= ipw.est(z, y, x, truncps)
## nonparametric
bootstrap
n.sample
= length(z)
x
= as.matrix(x)
boot.est
= replicate(n.boot , {
id.boot = sample (1:n.sample , n.sample , replace = TRUE)
ipw.est(z[id.boot], y[id.boot], x[id.boot , ], truncps)
})

<!-- p.188 -->
162
11 Propensity Score
boot.se
= apply(boot.est , 1, sd)
res = cbind(point.est , boot.se)
colnames(res) = c("est", "se")
rownames(res) = c("HT", "Hajek")
return(res)
}
Revisiting Example 10.3, we can obtain the IPW estimators based on
different truncations of the estimated propensity scores. The following results
are the two weighting estimators with the bootstrap standard errors, with
truncations at (0, 1), (0.01, 0.99), (0.05, 0.95), and (0.1, 0.9):
> trunc.list = list(trunc0 = c(0,1),
+
trunc .01 = c(0.01 , 0.99) ,
+
trunc .05 = c(0.05 , 0.95) ,
+
trunc .1 = c(0.1 , 0.9))
> trunc.est = lapply(trunc.list ,
+
function(t){
+
est = ipw.boot(z, y, x, truncps = t)
+
round(est , 3)
+
})
> trunc.est
$trunc0
est
se
HT
-1.516 0.496
Hajek
-0.156 0.258
$trunc .01
est
se
HT
-1.516 0.501
Hajek
-0.156 0.254
$trunc .05
est
se
HT
-1.499 0.501
Hajek
-0.152 0.255
$trunc .1
est
se
HT
-0.713 0.425
Hajek
-0.054 0.246
The HT estimator gives results far away from all other estimators we discussed
so far. The point estimates seem too large and they are negatively significant
unless we truncate the estimated propensity scores at (0.1, 0.9). This is an
example showing the instability of the HT estimator.

<!-- p.189 -->
11.3 The balancing property of the propensity score
163
11.3
The balancing property of the propensity score
11.3.1
Theory
Theorem 11.3 The propensity score satisfies
Z
X | e(X).
Moreover, for any function h(·), we have
E
Zh(X)
e(X)

= E
(1 −Z)h(X)
1 −e(X)

(11.2)
provided the existence of the moments on both sides of (11.2).
Theorem 11.3 does not require the ignorability assumption. It is about
the treatment Z and covariates X only. The first part of Theorem 11.3 states
that conditional on the propensity score, the treatment indicator, and the
covariates are independent. Therefore, within the same level of the propensity
score, the covariate distributions are balanced across the treatment and control
groups. The second part of Theorem 11.3 states that an equivalent form of
covariate balance based on the weighting form. I give a proof of Theorem 11.3
below.
Proof of Theorem 11.3: First, we show Z
X | e(X), that is,
pr{Z = 1 | X, e(X)} = pr{Z = 1 | e(X)}.
(11.3)
Following similar steps as the proof of Theorem 11.1, we can show that the
left-hand side of (11.3) equals
pr{Z = 1 | X, e(X)} = pr(Z = 1 | X) = e(X),
and the right-hand side of (11.3) equals
pr{Z = 1 | e(X)}
=
E{Z | e(X)}
=
E
h
E{Z | X, e(X)} | e(X)
i
=
E
h
E{Z | X} | e(X)
i
=
E
h
e(X) | e(X)
i
=
e(X).
Therefore, (11.3) holds.
Second, we show (11.2). We can use similar steps as the proof of Theorem
11.2. But given Theorem 11.2, we have a simpler proof. If we view h(X) as an
outcome, then its two potential outcomes are identical and ignorability holds:
Z
{h(X), h(X)} | X. The difference between the left-hand and right-hand
sides of (11.2) is the average causal effect of Z on h(X), which is zero.
□
