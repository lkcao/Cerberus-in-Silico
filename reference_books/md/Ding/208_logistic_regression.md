# VII Appendices > Linear and Logistic Regressions > Logistic regression

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 453-456. Cite as [Ding/208_logistic_regression.md p.N].

<!-- p.453 -->
B.6 Logistic regression
427
if Pn
i=1 wixixT
i is invertible.
In R, we can specify weights in the lm function to implement WLS.
B.6
Logistic regression
B.6.1
Model
Technically, we can apply the OLS procedure even if the outcome y is binary.
However, it is a little awkward to have predicted probabilities outside the
range of [0, 1]. This motivates us to consider the following model:
pr(yi = 1 | xi) = g(xT
i β),
where g(·) : R →[0, 1] is a monotone function, and its inverse is often called
the link function. The g(·) function can be any distribution function of a
random variable, but we will focus on the logistic form:
g(z) =
ez
1 + ez = (1 + e−z)−1.
We can also write the logistic model as
pr(yi = 1 | xi) =
exT
iβ
1 + exT
iβ ,
or, equivalently, with the definition logit(z) = log
z
1−z, we have
logit {pr(yi = 1 | xi)} = xT
i β.
Assume that xi1 is binary. Under the logistic model, we have
β1
=
logit {pr(yi = 1 | xi1 = 1, . . .)} −logit {pr(yi = 1 | xi1 = 0, . . .)}
=
log pr(yi = 1 | xi1 = 1, . . .)/pr(yi = 0 | xi1 = 1, . . .)
pr(yi = 1 | xi1 = 0, . . .)/pr(yi = 0 | xi1 = 0, . . .),
where . . . contains all other regressor xi2, . . . , xip. Therefore, the coefficient β1
equals the log of the odds ratio of xi1 on yi conditional on other regressors.

<!-- p.454 -->
428
B Linear and Logistic Regressions
B.6.2
Maximum likelihood estimate
Let pr(yi = 1 | xi) = π(xi, β). To estimate the parameter β, we can maximize
the following likelihood function:
L(β) =
n
Y
i=1
{π(xi, β)}yi {1 −π(xi, β)}1−yi
=
n
Y
i=1

π(xi, β)
1 −π(xi, β)
yi
{1 −π(xi, β)}
=
n
Y
i=1

exT
iβyi
1
1 + exT
iβ
=
n
Y
i=1
eyixT
iβ
1 + exT
iβ .
Let ˆβ denote the maximizer, which is called the maximum likelihood estimate
(MLE). Taking the log of L(β) and differentiating it with respect to β, we can
show that the MLE must satisfy the first-order condition:
n
X
i=1
xi{yi −π(xi, ˆβ)} = 0.
If xi contains the intercept, the MLE must satisfy
n
X
i=1
{yi −π(xi, ˆβ)} = 0,
that is, the average of the observed yi’s must be identical to the average of
the fitted probabilities π(xi, ˆβ)’s.
Using the general theory for the MLE, we can show that it is consistent
for the true parameter β and is asymptotically Normal:
√n(ˆβ −β) →N(0, V )
in distribution, where V = E[π(xi, β){1 −π(xi, β)}xxT]. So we can approxi-
mate the covariance matrix of ˆβ by
n−1
n
X
i=1
π(xi, ˆβ){1 −π(xi, ˆβ)}xixT
i .
In R, the glm function can find the MLE and report the estimated covariance
matrix. We use the lalonde data to illustrate the logistic regression with the
binary outcome indicating positive real earnings in 1978.
> library(Matching)

<!-- p.455 -->
B.6 Logistic regression
429
> data(lalonde)
> logit.re78 = glm(I(re78 >0) ~ ., family = binomial ,
+
data = lalonde)
> summary(logit.re78)
Call:
glm(formula = I(re78 > 0) ~ ., family = binomial , data = lalonde)
Deviance
Residuals:
Min
1Q
Median
3Q
Max
-2.1789
-1.3170
0.7568
0.9413
1.0882
Coefficients:
Estimate
Std. Error z value Pr(>|z|)
(Intercept)
1.910e+00
1.241e+00
1.539
0.1238
age
-2.812e-03
1.533e-02
-0.183
0.8545
educ
-2.179e-02
7.831e-02
-0.278
0.7808
black
-1.060e+00
5.041e-01
-2.103
0.0354 *
hisp
2.741e-01
6.967e-01
0.393
0.6940
married
7.577e-02
3.057e-01
0.248
0.8042
nodegr
-1.984e-01
3.460e-01
-0.573
0.5664
re74
7.857e-06
3.173e-05
0.248
0.8044
re75
4.016e-05
6.058e-05
0.663
0.5074
u74
-6.177e-02
4.095e-01
-0.151
0.8801
u75
1.505e-02
3.518e-01
0.043
0.9659
treat
5.412e-01
2.222e-01
2.435
0.0149 *
B.6.3
Extension to the case-control study
In case-control studies, sampling is conditional on the binary outcome, that is,
units with outcomes yi = 1 and yi = 0 are sampled with different probabilities.
Let si be the sampling indicator. In case-control studies, we have
pr(si = 1 | xi, yi) = pr(si = 1 | yi)
as a function of yi, and we only observe units with si = 1.
Based on the model and the sampling mechanism of the case-control study,
it does not seem obvious whether or not we can still use logistic regression
to estimate the coefficients. Nevertheless, Prentice and Pyke (1979) proved a
positive results. In case-control studies, logistic regression can still consistently
estimate all the coefficients except for the intercept.

<!-- p.456 -->
430
B Linear and Logistic Regressions
B.6.4
Logistic regression with weights
Sometimes, unit i has weight wi. Then we can fit a weighted logistic regression
by solving
n
X
i=1
wixi{yi −π(xi, ˆβ)} = 0.
In R, we can specify weights in the glm function to implement weighted logistic
regression.
B.7
Homework problems
B.1
Sample WLS with the intercept
Assume the regressor xi contains the intercept. Show that
¯yw = ¯xT
w ˆβw
(B.5)
where ¯xw = Pn
i=1 wixi/ Pn
i=1 wi and ¯yw = Pn
i=1 wiyi/ Pn
i=1 wi are the
weighted averages of the xi’s and yi’s.
B.2
Population OLS with a binary regressor
Assume x is binary. Define the population OLS:
(α, β) = arg min
(a,b) E{(y −a −bx)2}.
Show that β = E(y | x = 1) −E(y | x = 0) and α = E(y | x = 0).
B.3
Univariate WLS
As a special case of WLS, define
(ˆαw, ˆβw) = arg min
(a,b)
n
X
i=1
wi(yi −a −bxi)2
where wi ≥0. Show that
ˆβw =
Pn
i=1 wi(xi −¯xw)(yi −¯yw)
Pn
i=1 wi(xi −¯xw)2
(B.6)
and
ˆαw = ¯yw −ˆβw¯xw,
(B.7)
where ¯xw = Pn
i=1 wixi/ Pn
i=1 wi and ¯yw = Pn
i=1 wiyi/ Pn
i=1 wi are the
weighted averages of the xi’s and yi’s.
