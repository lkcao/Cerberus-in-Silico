# III Observational studies > The Doubly Robust or the Augmented Inverse Propensity Score Weighting Estimator for the Average Causal Effect > Examples

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 199-203. Cite as [Ding/083_examples.md p.N].

<!-- p.199 -->
12.3 Examples
173
If we apply the IPW formula to the first term in the above formula viewing
Y (1) −µ1(X, β1) as a “pseudo potential outcome” under the treatment, we
can rewrite the above formula as
µ1
=
E
Z{Y −µ1(X, β1)}
e(X)

+ E{µ1(X, β1)}
(12.7)
=
E
Z{Y −µ1(X, β1)}
e(X)
+ µ1(X, β1)

,
(12.8)
which holds if the propensity score model is correct without assuming that
the outcome model is correct. Using a working model to improve efficiency
is an old idea from survey sampling. Little and An (2004) and Lumley et al.
(2011) pointed out its connection with the doubly robust estimator.
12.2.2
Reducing the bias of the outcome regression estima-
tor
The discussion in Section 12.2.1 starts with the IPW estimator and improves
its efficiency based on a working outcome model. Alternatively, we can also
start with an outcome regression estimator based on
˜µ1 = E{µ1(X, β1)}
which may not be the same as µ1 since the outcome model may be wrong.
The bias of this estimator is E{µ1(X, β1) −Y (1)}, which can be estimated by
an IPW estimator
B = E
Z{µ1(X, β1) −Y }
e(X)

if the propensity score model is correct. So a de-biased estimator is ˜µ1 −B,
which is identical to (12.8).
12.3
Examples
12.3.1
Summary of some canonical estimators for τ
The following R code implements the outcome regression, HT, Hajek, and
doubly robust estimators for τ. These estimators can be conveniently imple-
mented based on the fitted values of the glm function. The default choice for
the propensity score model is the logistic model, and the default choice for the
outcome model is the linear model with out.family = gaussian2. For binary
outcomes, we can also specify out.family = binomial to fit the logistic model.
2The
glm
function
is
more
general
than
the
lm
function.
With
out.family = gaussian, glm is identical to lm.

<!-- p.200 -->
174
12 Doubly Robust Estimator
OS_est = function(z, y, x, out.family = gaussian ,
truncps = c(0, 1))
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
= mean(outcome1 - outcome0)
## IPW
estimators
y.treat
= mean(z*y/pscore)
y.control
= mean ((1 - z)*y/(1 - pscore ))
one.treat
= mean(z/pscore)
one.control = mean ((1 - z)/(1 - pscore ))
ace.ipw0
= y.treat - y.control
ace.ipw
= y.treat/one.treat - y.control/one.control
## doubly
robust
estimator
res1
= y - outcome1
res0
= y - outcome0
r.treat
= mean(z*res1/pscore)
r.control = mean ((1 - z)*res0/(1 - pscore ))
ace.dr
= ace.reg + r.treat - r.control
return(c(ace.reg , ace.ipw0 , ace.ipw , ace.dr))
}
It is tedious to calculate the analytic formulas for the variances of the
above estimators. The bootstrap provides convenient approximations to the
variances based on resampling from {Zi, Xi, Yi}n
i=1. Building upon the func-
tion OS_est above, the following function returns point estimators as well as
the bootstrap standard errors.
OS_ATE = function(z, y, x, n.boot = 2*10^2 ,
out.family = gaussian , truncps = c(0, 1))
{
point.est
= OS_est(z, y, x, out.family , truncps)
## nonparametric
bootstrap
n
= length(z)
x
= as.matrix(x)
boot.est
= replicate(n.boot , {
id.boot = sample (1:n, n, replace = TRUE)
OS_est(z[id.boot], y[id.boot], x[id.boot , ],
out.family , truncps)

<!-- p.201 -->
12.3 Examples
175
})
boot.se
= apply(boot.est , 1, sd)
res
= rbind(point.est , boot.se)
rownames(res) = c("est", "se")
colnames(res) = c("reg", "HT", "Hajek", "DR")
return(res)
}
12.3.2
Simulation
I will use simulation to evaluate the finite-sample properties of the estimators
under four scenarios:
1.
both the propensity score and outcome models are correct;
2.
the propensity score model is wrong but the outcome model is cor-
rect;
3.
the propensity score model is correct but the outcome model is
wrong;
4.
both the propensity score and outcome models are wrong.
I will report the average bias, the true standard error, and the average esti-
mated standard error of the estimators over simulation.
In case 1, the data generating process is
x
= matrix(rnorm(n*2), n, 2)
x1
= cbind (1, x)
beta.z
= c(0, 1, 1)
pscore
= 1/(1 + exp(- as.vector(x1%*%beta.z)))
z
= rbinom(n, 1, pscore)
beta.y1 = c(1, 2, 1)
beta.y0 = c(1, 2, 1)
y1
= rnorm(n, x1%*%beta.y1)
y0
= rnorm(n, x1%*%beta.y0)
y
= z*y1 + (1 - z)*y0
In case 2, I modify the propensity score model to be nonlinear:
x1
= cbind (1, x, exp(x))
beta.z
= c(-1, 0, 0, 1,
-1)
pscore
= 1/(1 + exp(- as.vector(x1%*%beta.z)))
In case 3, I modify the outcome model to be nonlinear:
beta.y1 = c(1, 0, 0, 0.2,
-0.1)
beta.y0 = c(1, 0, 0,
-0.2, 0.1)
y1
= rnorm(n, x1%*%beta.y1)
y0
= rnorm(n, x1%*%beta.y0)

<!-- p.202 -->
176
12 Doubly Robust Estimator
In case 4, I modify both the propensity score and the outcome model.
We set the sample size to be n = 500 and generate 500 independent data
sets according to the data-generating processes above. In case 1,
reg
HT Hajek
DR
ave.bias 0.00 0.02
0.03 0.01
true.se
0.11 0.28
0.26 0.13
est.se
0.10 0.25
0.23 0.12
All estimators are nearly unbiased. The two weighting estimators have larger
variances. In case 2,
reg
HT Hajek
DR
ave.bias 0.00
-0.76
-0.75
-0.01
true.se
0.12
0.59
0.47
0.18
est.se
0.13
0.50
0.38
0.18
The two weighting estimators are severely biased due to the misspecification
of the propensity score model. The outcome regression and doubly robust
estimators are nearly unbiased.
In case 3,
reg
HT Hajek
DR
ave.bias
-0.05 0.00
-0.01 0.00
true.se
0.11 0.15
0.14 0.14
est.se
0.11 0.14
0.13 0.14
The outcome regression estimator has a larger bias than the other three esti-
mators due to the misspecification of the outcome model. The weighting and
doubly robust estimators are nearly unbiased.
In case 4,
reg
HT Hajek
DR
ave.bias
-0.08 0.11
-0.07 0.16
true.se
0.13 0.32
0.20 0.41
est.se
0.13 0.25
0.16 0.26
All estimators are biased because both the propensity score and outcome
models are wrong. The HT and doubly robust estimator has the largest bias.
When both models are wrong, the doubly robust estimator appears to be
doubly fragile.
In all the cases above, the bootstrap standard errors are close to the true
ones when the estimators are nearly unbiased for the true average causal effect.
12.3.3
Applications
Revisiting Example 10.3, we obtain the following estimators and bootstrap
standard errors:
reg
HT
Hajek
DR
est
-0.017
-1.516
-0.156
-0.019
se
0.230
0.492
0.246
0.233

<!-- p.203 -->
12.5 Some further discussion
177
The two weighting estimators are much larger than the other two estimators.
Truncating the estimated propensity score at [0.1, 0.9], we obtain the following
estimators and bootstrap standard errors:
reg
HT
Hajek
DR
est
-0.017
-0.713
-0.054
-0.043
se
0.223
0.422
0.235
0.231
The Hajek estimator becomes much closer to the outcome regression and
doubly robust estimators, while the Horvitz–Thompson estimator is still an
outlier.
12.4
Some further discussion
Recall the proof of Theorem 12.1, the key for the double robustness property
is the product structure in
˜µdr
1 −E{Y (1)} = E
e(X) −e(X, α)
e(X, α)
× {µ1(X) −µ1(X, β1)}

,
which ensures that the estimation error is zero if either e(X) = e(X, α) or
µ1(X) = µ1(X, β1). This delicate structure renders the doubly robust estima-
tor possibly doubly fragile when both the propensity score and the outcome
models are misspecified. The product of two errors multiply to yield poten-
tially much larger errors. The simulation in Chapter 12.3.2 confirms this point.
Kang and Schafer (2007) criticized the doubly robust estimator based on
simulation studies. They found that the finite-sample performance of the dou-
bly robust estimator can be even wilder than the simple outcome regression
and IPW estimators. Despite the critique from Kang and Schafer (2007), the
doubly robust estimator has been a standard strategy in causal inference since
the seminal work of Scharfstein et al. (1999). Recently, it was resurrected in the
theoretical statistics and econometrics literature with a fancier name “double
machine learning” (Chernozhukov et al., 2018). The basic idea is to replace
the working models for the propensity score and outcome with machine learn-
ing tools which can be viewed as more flexible models than the traditional
parametric models.
