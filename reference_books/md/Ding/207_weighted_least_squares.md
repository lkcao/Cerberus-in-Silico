# VII Appendices > Linear and Logistic Regressions > Weighted least squares

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 452-453. Cite as [Ding/207_weighted_least_squares.md p.N].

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
