# VII Appendices > Linear and Logistic Regressions > Linear model

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 450-452. Cite as [Ding/206_linear_model.md p.N].

<!-- p.450 -->
424
B Linear and Logistic Regressions
In Theorem B.1, residualizing x1 is crucial but residualizing y is not.
Theorem B.2 (sample FWL) With data (Y, X1, X2, . . . , Xp) containing
column vectors, the coefficient of X1 in the OLS fit of Y on (X1, X2, . . . , Xp)
equals the coefficient of ˜X1 in the OLS fit of Y or ˜Y on ˜X1, where ˜Y is the
residual vector from the OLS fit of Y on (X2, . . . , Xp) and ˜X1 is the residual
vector from the OLS fit of X1 on (X2, . . . , Xp).
Again, in Theorem B.2, residualizing X1 is crucial but residualizing Y is
not. Ding (2021) gives more numerical properties related to the sample FWL
theorem.
B.4
Linear model
Sometimes, we impose a stronger model assumption which requires the con-
ditional mean of y given x is linear:
E(y | x) = xTβ
or, equivalently,
y = xTβ + ε
with
E(ε | x) = 0,
which is called the restricted mean model. Under this model, the population
OLS coefficient is the true parameter of interest:

E(xxT)
	−1 E(xy) =

E(xxT)
	−1 E {xE(y | x)}
=

E(xxT)
	−1 E(xxTβ)
= β.
Moreover, the population OLS coefficient does not depend on the distribution
of x. The asymptotic inference in Section B.1 applies to this model too.
In the special case with var(ε | x) = σ2, the asymptotic variance of the
OLS coefficient reduces to
V = σ2{E(xxT)}−1
so a simpler moment estimator for the asymptotic variance of ˆβ is
ˆVols = ˆσ2
 n
X
i=1
xixT
i
!−1
(B.4)
where ˆσ2 = (n−p)−1 Pn
i=1 ˆε2
i is an unbiased estimator for σ2, recalling that n

<!-- p.451 -->
B.4 Linear model
425
denotes the sample size and p denotes the dimension of x. This is the standard
covariance estimator from the lm function.
Based on the BostonHousing data, we first obtain the standard output from
the lm function.
> library("mlbench")
> data(BostonHousing)
> ols.fit = lm(medv ~ ., data = BostonHousing )
> summary(ols.fit)
Call:
lm(formula = medv ~ ., data = BostonHousing )
Residuals:
Min
1Q
Median
3Q
Max
-15.595
-2.730
-0.518
1.777
26.199
Coefficients:
Estimate
Std. Error t value Pr(>|t|)
(Intercept)
3.646e+01
5.103e+00
7.144
3.28e-12 ***
crim
-1.080e-01
3.286e-02
-3.287
0.001087 **
zn
4.642e-02
1.373e-02
3.382
0.000778 ***
indus
2.056e-02
6.150e-02
0.334
0.738288
chas1
2.687e+00
8.616e-01
3.118
0.001925 **
nox
-1.777e+01
3.820e+00
-4.651 4.25e-06 ***
rm
3.810e+00
4.179e-01
9.116
< 2e-16 ***
age
6.922e-04
1.321e-02
0.052
0.958229
dis
-1.476e+00
1.995e-01
-7.398 6.01e-13 ***
rad
3.060e-01
6.635e-02
4.613
5.07e-06 ***
tax
-1.233e-02
3.760e-03
-3.280
0.001112 **
ptratio
-9.527e-01
1.308e-01
-7.283 1.31e-12 ***
b
9.312e-03
2.686e-03
3.467
0.000573 ***
lstat
-5.248e-01
5.072e-02
-10.347
< 2e-16 ***
In R, the lm function can compute ˆβ, and the hccm function in the package
car can compute ˆVehw as well as its variants. Below we compare the t-statistics
based on different choices of the standard errors. In this example, the EHW
standard errors differ a lot for some regression coefficients.
> library("car")
> ols.fit.hc0 = sqrt(diag(hccm(ols.fit , type = "hc0")))
> ols.fit.hc1 = sqrt(diag(hccm(ols.fit , type = "hc1")))
> ols.fit.hc2 = sqrt(diag(hccm(ols.fit , type = "hc2")))
> ols.fit.hc3 = sqrt(diag(hccm(ols.fit , type = "hc3")))
> tvalues = summary(ols.fit)$coef [,1]/
+
cbind(summary(ols.fit)$coef [,2],
+
ols.fit.hc0 ,
+
ols.fit.hc1 ,
+
ols.fit.hc2 ,
+
ols.fit.hc3)

<!-- p.452 -->
426
B Linear and Logistic Regressions
> colnames(tvalues) = c("ols", "hc0", "hc1", "hc2", "hc3")
> round(tvalues , 2)
ols
hc0
hc1
hc2
hc3
(Intercept)
7.14
4.62
4.56
4.48
4.33
crim
-3.29
-3.78
-3.73
-3.48
-3.17
zn
3.38
3.42
3.37
3.35
3.27
indus
0.33
0.41
0.41
0.41
0.40
chas1
3.12
2.11
2.08
2.05
2.00
nox
-4.65
-4.76
-4.69
-4.64
-4.53
rm
9.12
4.57
4.51
4.43
4.28
age
0.05
0.04
0.04
0.04
0.04
dis
-7.40
-6.97
-6.87
-6.81
-6.66
rad
4.61
5.05
4.98
4.91
4.76
tax
-3.28
-4.65
-4.58
-4.54
-4.43
ptratio
-7.28
-8.23
-8.11
-8.06
-7.89
b
3.47
3.53
3.48
3.44
3.34
lstat
-10.35
-5.34
-5.27
-5.18
-5.01
B.5
Weighted least squares
Assuming that (wi, xi, yi)
IID
∼(w, x, y) with w ̸= 0. At the population level,
we can define the weighted least squares (WLS) coefficient as
βw = arg min
b
E{w(y −xTb)2},
which satisfies
E{wx(y −xTβw)} = 0
and thus equals
βw = {E(wxxT)}−1E(wxy)
if E(wxxT) is invertible.
At the sample level, we can define the WLS coefficient as
ˆβw = arg min
b
n
X
i=1
wi(yi −xT
i b)2,
which satisfies
n
X
i=1
wixi(yi −xT
i ˆβw) = 0
and thus equals
ˆβw =
 
n−1
n
X
i=1
wixixT
i
!−1  
n−1
n
X
i=1
wixiyi
!
