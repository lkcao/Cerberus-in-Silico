# Output module

Source: Bates, Machler, Bolker & Walker (2015) Fitting Linear Mixed-Effects Models Using lme4, Journal of Statistical Software 67(1). PDF pages 25-37. Cite as [JSSlme4/004_output_module.md p.N].

<!-- p.25 -->
Journal of Statistical Software
25
which goes to some lengths to use an unconstrained variance-covariance parameterization
(the log-Cholesky parameterization; Pinheiro and Bates 1996), we instead use the Cholesky
parameterization but require the elements of θ corresponding to the diagonal elements of the
Cholesky factor to be non-negative. With these constraints, the variance-covariance matrix is
singular if and only if any of the diagonal elements is exactly zero. Singular ﬁts are common
in practical data-analysis situations, especially with small- to medium-sized data sets and
complex variance-covariance models, so being able to ﬁt a singular model is an advantage:
when the best ﬁtting model lies on the boundary of a constrained space, approaches that try
to remove the constraints by ﬁtting parameters on a transformed scale will often give rise
to convergence warnings as the algorithm tries to ﬁnd a maximum on an asymptotically ﬂat
surface (Bolker et al. 2013).
In principle the likelihood surfaces we are trying to optimize over are smooth, but in practice
using gradient information in optimization may or may not be worth the eﬀort. In special
cases, we have a closed-form solution for the gradients (Equations 45–47), but in general
we will have to approximate them by ﬁnite diﬀerences, which is expensive and has limited
accuracy. (We have considered using automatic diﬀerentiation approaches to compute the
gradients more eﬃciently, but this strategy requires a great deal of additional machinery, and
would have drawbacks in terms of memory requirements for large problems.) This is the
primary reason for our switching to derivative-free optimizers such as BOBYQA and Nelder-
Mead in the current version of lme4, although as discussed above derivative-based optimizers
based on ﬁnite diﬀerencing are available as an alternative.
There is most likely further room for improvement in the nonlinear optimization module; for
example, some speed-up could be gained by using parallel implementations of derivative-free
optimizers that evaluated several trial points at once (Klein and Neira 2013). In practice
users most often have optimization diﬃculties with poorly scaled or centered data – we are
working to implement appropriate diagnostic tests and warnings to detect these situations.
5. Output module
Here we describe some of the methods in lme4 for exploring ﬁtted linear mixed models (Ta-
ble 8), which are represented as objects of the S4 class ‘lmerMod’. We begin by describing the
theory underlying these methods (Section 5.1) and then continue the sleepstudy example
introduced in Section 1.2 to illustrate these ideas in practice.
5.1. Theory underlying the output module
Covariance matrix of the ﬁxed-eﬀect coeﬃcients
In the lm function, the variance-covariance matrix of the coeﬃcients is the inverse of the
cross-product of the model matrix, times the residual variance (Chambers 1993). The inverse
cross-product matrix is computed by ﬁrst inverting the upper triangular matrix resulting from
the QR decomposition of the model matrix, and then taking its cross-product,
Varθ,σ
 "
µU|Y=yobs
ˆβ
#!
= σ2
"
L⊤
θ
RZX
0
RX
#−1 "
Lθ
0
R⊤
ZX
R⊤
X
#−1
.
(53)

<!-- p.26 -->
26
Linear Mixed Models with lme4
Because of normality, the marginal covariance matrix of ˆβ is just the lower-right p-by-p block
of Varθ,σ
 "
µU|Y=yobs
ˆβ
#!
. This lower-right block is
Varθ,σ( ˆβ) = σ2R−1
X (R⊤
X)−1,
(54)
which follows from the Schur complement identity (Horn and Zhang 2005, Theorem 1.2).
This matrix can be extracted from a ﬁtted ‘merMod’ object as
R> RX <- getME(fm1, "RX")
R> sigma2 <- sigma(fm1)^2
R> sigma2 * chol2inv(RX)
[,1]
[,2]
[1,] 46.574573 -1.451097
[2,] -1.451097
2.389463
which could be computed with lme4 as vcov(fm1).
The square-root diagonal of this covariance matrix contains the estimates of the standard
errors of ﬁxed-eﬀects coeﬃcients. These standard errors are used to construct Wald conﬁdence
intervals with confint(., method = "Wald"). Such conﬁdence intervals are approximate,
and depend on the assumption that the likelihood proﬁle of the ﬁxed eﬀects is linear on the
ζ scale.
Proﬁling
The theory of likelihood proﬁles is straightforward:
the deviance (or likelihood) proﬁle,
−2Lp(), for a focal model parameter P is the minimum value of the deviance conditioned
on a particular value of P. For each parameter of interest, our goal is to evaluate the de-
viance proﬁle for many points – optimizing over all of the non-focal parameters each time –
over a wide enough range and with high enough resolution to evaluate the shape of the proﬁle
(in particular, whether it is quadratic, which would allow use of Wald conﬁdence intervals and
tests) and to ﬁnd the values of P such that −2Lp(P) = −2L( bP) + χ2(1 −α), which represent
the proﬁle conﬁdence intervals. While proﬁle conﬁdence intervals rely on the asymptotic dis-
tribution of the minimum deviance, this is a much weaker assumption than the log-quadratic
likelihood surface required by Wald tests.
An additional challenge in proﬁling arises when we want to compute proﬁles for quantities
of interest that are not parameters of our PLS function. We have two problems in using the
deviance function deﬁned above to proﬁle linear mixed models. First, a parameterization of
the random-eﬀects variance-covariance matrix in terms of standard deviations and correla-
tions, or variances and covariances, is much more familiar to users, and much more relevant
as output of a statistical model, than the parameters, θ, of the relative covariance factor –
users are interested in inferences on variances or standard deviations, not on θ. Second, the
ﬁxed-eﬀects coeﬃcients and the residual standard deviation, both of which are also of interest
to users, are proﬁled out (in the sense used above) of the deviance function (Section 3.4), so
we have to ﬁnd a strategy for estimating the deviance for values of β and σ2 other than the
proﬁled values.

<!-- p.27 -->
Journal of Statistical Software
27
To handle the ﬁrst problem we create a new version of the deviance function that ﬁrst takes
a vector of standard deviations (and correlations), and a value of the residual standard devi-
ation, maps them to a θ vector, and then computes the PLS as before; it uses the speciﬁed
residual standard deviation rather than the PLS estimate of the standard deviation (Equa-
tion 33) in the deviance calculation. We compute a proﬁle likelihood for the ﬁxed-eﬀects
parameters, which are proﬁled out of the deviance calculation, by adding an oﬀset to the
linear predictor for the focal element of β. The resulting function is not useful for general
nonlinear optimization – one can easily wander into parameter regimes corresponding to in-
feasible (non-positive semideﬁnite) variance-covariance matrices – but it serves for likelihood
proﬁling, where one focal parameter is varied at a time and the optimization over the other
parameters is likely to start close to an optimum.
In practice, the profile method systematically varies the parameters in a model, assessing
the best possible ﬁt that can be obtained with one parameter ﬁxed at a speciﬁc value and
comparing this ﬁt to the globally optimal ﬁt, which is the original model ﬁt that allowed all
the parameters to vary. The models are compared according to the change in the deviance,
which is the likelihood ratio test statistic. We apply a signed square root transformation
to this statistic and plot the resulting function, which we call the proﬁle zeta function or
ζ, versus the parameter value.
The signed aspect of this transformation means that ζ is
positive where the deviation from the parameter estimate is positive and negative otherwise,
leading to a monotonically increasing function which is zero at the global optimum. A ζ
value can be compared to the quantiles of the standard normal distribution. For example,
a 95% proﬁle deviance conﬁdence interval on the parameter consists of the values for which
−1.96 < ζ < 1.96. Because the process of proﬁling a ﬁtted model can be computationally
intensive – it involves reﬁtting the model many times – one should exercise caution with
complex models ﬁt to large data sets.
The standard approach to this computational challenge is to compute ζ at a limited number
of parameter values, and to ﬁll in the gaps by ﬁtting an interpolation spline. Often one is able
to invert the spline to obtain a function from ζ to the focal parameter, which is necessary
in order to construct proﬁle conﬁdence intervals. However, even if the points themselves are
monotonic, it is possible to obtain non-monotonic interpolation curves. In such a case, lme4
falls back to linear interpolation, with a warning.
The last part of the technical speciﬁcation for computing proﬁles is deciding on a strategy
for choosing points to sample. In one way or another one wants to start at the estimated
value for each parameter and work outward either until a constraint is reached (i.e., a value
of 0 for a standard deviation parameter or a value of ±1 for a correlation parameter), or
until a suﬃciently large deviation from the minimum deviance is attained. lme4’s proﬁler
chooses a cutoﬀφ based on the 1 −αmax critical value of the χ2 distribution with a number
of degrees of freedom equal to the total number of parameters in the model, where αmax is
set to 0.05 by default. The proﬁle computation initially adjusts the focal parameter pi by
an amount ϵ = 1.01ˆpi from its ML or REML estimate ˆpi (or by ϵ = 0.001 if ˆpi is zero, as
in the case of a singular variance-covariance model). The local slope of the likelihood proﬁle
(ζ(ˆpi + ϵ) −ζ(ˆpi))/ϵ is used to pick the next point to evaluate, extrapolating the local slope
to ﬁnd a new ϵ that would be expected to correspond to the desired step size ∆ζ (equal to
φ/8 by default, so that 16 points would be used to cover the proﬁle in both directions if the
log-likelihood surface were exactly quadratic). Some fail-safe testing is done to ensure that
the step chosen is always positive, and less than a maximum; if a deviance is ever detected

<!-- p.28 -->
28
Linear Mixed Models with lme4
that is lower than that of the ML deviance, which can occur if the initial ﬁt was wrong due
to numerical problems, the proﬁler issues an error and stops.
Parametric bootstrapping
To avoid the asymptotic assumptions of the likelihood ratio test, at the cost of greatly in-
creased computation time, one can estimate conﬁdence intervals by parametric bootstrapping
– that is, by simulating data from the ﬁtted model, reﬁtting the model, and extracting the
new estimated parameters (or any other quantities of interest). This task is quite straightfor-
ward, since there is already a simulate method, and a refit function which re-estimates the
(RE)ML parameters for new data, starting from the previous (RE)ML estimates and re-using
the previously computed model structures (including the ﬁll-reducing permutation) for eﬃ-
ciency. The bootMer function is thus a fairly thin wrapper around a simulate/refit loop,
with a small amount of additional logic for parallel computation and error-catching. (Some
of the ideas of bootMer are adapted from merBoot (Sánchez-Espigares and Ocaña 2009), a
more ambitious framework for bootstrapping lme4 model ﬁts which unfortunately seems to
be unavailable at present.)
Conditional variances of random eﬀects
It is useful to clarify that the conditional covariance concept in lme4 is based on a simpliﬁ-
cation of the linear mixed model. In particular, we simplify the model by assuming that the
quantities, β, Λθ, and σ, are known (i.e., set at their estimated values). In fact, the only
way to deﬁne the conditional covariance is at ﬁxed parameter values. Our approximation
here is using the estimated parameter values for the unknown “true” parameter values. In
this simpliﬁed case, U is the only quantity in the statistical model that is both random and
unknown.
Given this simpliﬁed linear mixed model, a standard result in Bayesian linear regression mod-
eling (Gelman et al. 2013) implies that the conditional distribution of the spherical random
eﬀects given the observed response vector is Gaussian,
(U|Y = yobs) ∼N(µU|Y=yobs, bσ2V ),
(55)
where
V =

Λ⊤
bθ Z⊤W ZΛbθ + Iq
−1 =

L−1
bθ
⊤
L−1
bθ

(56)
is the unscaled conditional variance and
µU|Y=yobs = V Λ⊤
bθ Z⊤W

yobs −o −X bβ

(57)
is the conditional mean/mode. Note that in practice the inverse in Equation 56 does not get
computed directly, but rather an eﬃcient method is used that exploits the sparse structures.
The random-eﬀects coeﬃcient vector, b, is often of greater interest. The conditional covari-
ance matrix of B may be expressed as
bσ2ΛbθV Λ⊤
bθ .
(58)
The hat matrix
The hat matrix, H, is a useful object in linear model diagnostics (Cook and Weisberg 1982).
In general, H relates the observed and ﬁtted response vectors, but we speciﬁcally deﬁne it as

<!-- p.29 -->
Journal of Statistical Software
29

µY|U=u −o

= H (yobs −o) .
(59)
To ﬁnd H we note that

µY|U=u −o

=
h
ZΛ
X
i "
µU|Y=yobs
bβθ
#
.
(60)
Next we get an expression for
"
µU|Y=yobs
bβθ
#
by solving the normal equations (Equation 17),
"
µU|Y=yobs
bβθ
#
=
"
L⊤
θ
RZX
0
RX
#−1 "
Lθ
0
R⊤
ZX
R⊤
X
#−1 "
Λ⊤
θ Z⊤
X⊤
#
W (yobs −o).
(61)
By the Schur complement identity (Horn and Zhang 2005),
"
L⊤
θ
RZX
0
RX
#−1
=



L⊤
θ
−1
−

L⊤
θ
−1 RZXR−1
X
0
R−1
X

.
(62)
Therefore, we may write the hat matrix as
H = (C⊤
L CL + C⊤
RCR),
(63)
where
LθCL = Λ⊤
θ Z⊤W 1/2
(64)
and
R⊤
XCR = X⊤W 1/2 −R⊤
ZXCL.
(65)
The trace of the hat matrix is often used as a measure of the eﬀective degrees of freedom
(e.g., Vaida and Blanchard 2005). Using a relationship between the trace and vec operators,
the trace of H may be expressed as
tr(H) = ∥vec(CL)∥2 + ∥vec(CR)∥2 .
(66)
5.2. Using the output module
The user interface for the output module largely consists of a set of methods (Table 8) for
objects of class ‘merMod’, which is the class of objects returned by lmer. In addition to these
methods, the getME function can be used to extract various objects from a ﬁtted mixed model
in lme4. Here we illustrate the use of several of these methods.
Updating ﬁtted mixed models
To illustrate the update method for ‘merMod’ objects we construct a random intercept only
model. This task could be done in several ways, but we choose to ﬁrst remove the random-
eﬀects term (Days | Subject) and add a new term with a random intercept,
R> fm3 <- update(fm1, . ~ . - (Days | Subject) + (1 | Subject))
R> formula(fm3)

<!-- p.30 -->
30
Linear Mixed Models with lme4
Generic
Brief description of return value
anova
Decomposition of ﬁxed-eﬀects contributions
or model comparison.
as.function
Function returning proﬁled deviance or REML criterion.
coef
Sum of the random and ﬁxed eﬀects for each level.
confint
Conﬁdence intervals on linear mixed-model parameters.
deviance
Minus twice maximum log-likelihood.
(Use REMLcrit for the REML criterion.)
df.residual
Residual degrees of freedom.
drop1
Drop allowable single terms from the model.
extractAIC
Generalized Akaike information criterion
fitted
Fitted values given conditional modes (Equation 13).
fixef
Estimates of the ﬁxed-eﬀects coeﬃcients, bβ
formula
Mixed-model formula of ﬁtted model.
logLik
Maximum log-likelihood.
model.frame
Data required to ﬁt the model.
model.matrix
Fixed-eﬀects model matrix, X.
ngrps
Number of levels in each grouping factor.
nobs
Number of observations.
plot
Diagnostic plots for mixed-model ﬁts.
predict
Various types of predicted values.
print
Basic printout of mixed-model objects.
profile
Proﬁled likelihood over various model parameters.
ranef
Conditional modes of the random eﬀects.
refit
A model (re)ﬁtted to a new set of observations of the response variable.
refitML
A model (re)ﬁtted by maximum likelihood.
residuals
Various types of residual values.
sigma
Residual standard deviation.
simulate
Simulated data from a ﬁtted mixed model.
summary
Summary of a mixed model.
terms
Terms representation of a mixed model.
update
An updated model using a revised formula or other arguments.
VarCorr
Estimated random-eﬀects variances, standard deviations, and correlations.
vcov
Covariance matrix of the ﬁxed-eﬀects estimates.
weights
Prior weights used in model ﬁtting.
Table 8: List of currently available methods for objects of the class ‘merMod’.
Reaction ~ Days + (1 | Subject)
Model summary and associated accessors
The summary method for ‘merMod’ objects provides information about the model ﬁt. Here
we consider the output of summary(fm1) in four steps. The ﬁrst few lines of output indicate
that the model was ﬁtted by REML as well as the value of the REML criterion (Equation 39)
at convergence (which may also be extracted using REMLcrit(fm1)). The beginning of the

<!-- p.31 -->
Journal of Statistical Software
31
summary also reproduces the model formula and the scaled Pearson residuals,
Linear mixed model fit by REML ['lmerMod']
Formula: Reaction ~ Days + (Days | Subject)
Data: sleepstudy
REML criterion at convergence: 1743.6
Scaled residuals:
Min
1Q
Median
3Q
Max
-3.9536 -0.4634
0.0231
0.4634
5.1793
This information may also be obtained using standard accessor functions,
R> formula(fm1)
R> REMLcrit(fm1)
R> quantile(residuals(fm1, "pearson", scaled = TRUE))
The second piece of the summary output provides information regarding the random eﬀects
and residual variation,
Random effects:
Groups
Name
Variance Std.Dev. Corr
Subject
(Intercept) 612.09
24.740
Days
35.07
5.922
0.07
Residual
654.94
25.592
Number of obs: 180, groups:
Subject, 18
which can also be accessed using,
R> print(vc <- VarCorr(fm1), comp = c("Variance", "Std.Dev."))
R> nobs(fm1)
R> ngrps(fm1)
R> sigma(fm1)
The print method for objects returned by VarCorr hides the internal structure of these
‘VarCorr.merMod’ objects.
The internal structure of an object of this class is a list of
matrices, one for each random-eﬀects term. The standard deviations and correlation ma-
trices for each term are stored as attributes, stddev and correlation, respectively, of the
variance-covariance matrix, and the residual standard deviation is stored as attribute sc. For
programming use, these objects can be summarized diﬀerently using their as.data.frame
method,
R> as.data.frame(VarCorr(fm1))
grp
var1 var2
vcov
sdcor
1
Subject (Intercept) <NA> 612.089963 24.74045195
2
Subject
Days <NA>
35.071661
5.92213312
3
Subject (Intercept) Days
9.604306
0.06555113
4 Residual
<NA> <NA> 654.941028 25.59181564

<!-- p.32 -->
32
Linear Mixed Models with lme4
which contains one row for each variance or covariance parameter. The grp column gives
the grouping factor associated with this parameter. The var1 and var2 columns give the
names of the variables associated with the parameter (var2 is <NA> unless it is a covariance
parameter). The vcov column gives the variances and covariances, and the sdcor column
gives these numbers on the standard deviation and correlation scales.
The next chunk of output gives the ﬁxed-eﬀects estimates,
Fixed effects:
Estimate Std. Error t value
(Intercept)
251.405
6.825
36.84
Days
10.467
1.546
6.77
Note that there are no p values. The ﬁxed-eﬀects point estimates may be obtained separately
via fixef(fm1). Conditional modes of the random-eﬀects coeﬃcients can be obtained with
ranef (see Section 5.1 for information on the theory).
Finally, we have the correlations
between the ﬁxed-eﬀects estimates
Correlation of Fixed Effects:
(Intr)
Days -0.138
The full variance-covariance matrix of the ﬁxed-eﬀects estimates can be obtained in the usual
R way with the vcov method (Section 5.1). Alternatively, coef(summary(fm1)) will return
the full ﬁxed-eﬀects parameter table as shown in the summary.
Diagnostic plots
lme4 provides tools for generating most of the standard graphical diagnostic plots (with the
exception of those incorporating inﬂuence measures, e.g., Cook’s distance and leverage plots),
in a way modeled on the diagnostic graphics of nlme (Pinheiro and Bates 2000). In particular,
the familiar plot method in base R for linear models (objects of class ‘lm’) can be used to
create the standard ﬁtted vs. residual plots,
R> plot(fm1, type = c("p", "smooth"))
scale-location plots,
R> plot(fm1, sqrt(abs(resid(.))) ~ fitted(.), type = c("p", "smooth"))
and quantile-quantile plots (from lattice),
R> qqmath(fm1, id = 0.05)
In contrast to the plot method for ‘lm’ objects, these scale-location and Q-Q plots are based
on raw rather than standardized residuals.
In addition to these standard diagnostic plots, which examine the validity of various assump-
tions (linearity, homoscedasticity, normality) at the level of the residuals, one can also use
the dotplot and qqmath methods for the conditional modes (i.e., ‘ranef.mer’ objects gen-
erated by ranef(fit)) to check for interesting patterns and normality in the conditional

<!-- p.33 -->
Journal of Statistical Software
33
modes. lme4 does not provide inﬂuence diagnostics, but these (and other useful diagnostic
procedures) are available in the dependent packages HLMdiag and inﬂuence.ME (Loy and
Hofmann 2014; Nieuwenhuis, Te Grotenhuis, and Pelzer 2012).
Finally, posterior predictive simulation (Gelman and Hill 2006) is a generally useful diagnostic
tool, adapted from Bayesian methods, for exploring model ﬁt. Users pick some summary
statistic of interest. They then compute the summary statistic for an ensemble of simulations,
and see where the observed data falls within the simulated distribution; if the observed data is
extreme, we might conclude that the model is a poor representation of reality. For example,
using the sleep study ﬁt and choosing the interquartile range of the reaction times as the
summary statistic:
R> iqrvec <- sapply(simulate(fm1, 1000), IQR)
R> obsval <- IQR(sleepstudy$Reaction)
R> post.pred.p <- mean(obsval >= c(obsval, iqrvec))
The (one-tailed) posterior predictive p value of 0.78 indicates that the model represents the
data adequately, at least for this summary statistic. In contrast to the full Bayesian case,
the procedure described here does not allow for the uncertainty in the estimated parameters.
However, it should be a reasonable approximation when the residual variation is large.
Sequential decomposition and model comparison
Objects of class ‘merMod’ have an anova method which returns F statistics corresponding to
the sequential decomposition of the contributions of ﬁxed-eﬀects terms. In order to illustrate
this sequential ANOVA decomposition, we ﬁt a model with orthogonal linear and quadratic
Days terms,
R> fm4 <- lmer(Reaction ~ polyDays[ , 1] + polyDays[ , 2] +
+
(polyDays[ , 1] + polyDays[ , 2] | Subject),
+
within(sleepstudy, polyDays <- poly(Days, 2)))
R> anova(fm4)
Analysis of Variance Table
Df
Sum Sq Mean Sq F value
polyDays[, 1]
1 23874.5 23874.5 46.0757
polyDays[, 2]
1
340.3
340.3
0.6567
The relative magnitudes of the two sums of squares indicate that the quadratic term explains
much less variation than the linear term. Furthermore, the magnitudes of the two F statistics
strongly suggest signiﬁcance of the linear term, but not the quadratic term. Notice that this
is only an informal assessment of signiﬁcance as there are no p values associated with these
F statistics, an issue discussed in more detail in the next subsection (“Computing p values”,
p. 29).
To understand how these quantities are computed, let Ri contain the rows of RX (Equa-
tion 18) associated with the ith ﬁxed-eﬀects term. Then the sum of squares for term i is
SSi = bβ⊤R⊤
i Ri bβ.
(67)

<!-- p.34 -->
34
Linear Mixed Models with lme4
If DFi is the number of columns in Ri, then the F statistic for term i is
Fi =
SSi
bσ2DFi
.
(68)
For multiple arguments, the anova method returns model comparison statistics.
R> anova(fm1, fm2, fm3)
refitting model(s) with ML (instead of REML)
Data: sleepstudy
Models:
fm3: Reaction ~ Days + (1 | Subject)
fm2: Reaction ~ Days + ((1 | Subject) + (0 + Days | Subject))
fm1: Reaction ~ Days + (Days | Subject)
Df
AIC
BIC
logLik deviance
Chisq Chi Df Pr(>Chisq)
fm3
4 1802.1 1814.8 -897.04
1794.1
fm2
5 1762.0 1778.0 -876.00
1752.0 42.0754
1
8.782e-11
fm1
6 1763.9 1783.1 -875.97
1751.9
0.0639
1
0.8004
The output shows χ2 statistics representing the diﬀerence in deviance between successive
models, as well as p values based on likelihood ratio test comparisons.
In this case, the
sequential comparison shows that adding a linear eﬀect of time uncorrelated with the intercept
leads to an enormous and signiﬁcant drop in deviance (∆deviance ≈42, p ≈10−10), while
the further addition of correlation between the slope and intercept leads to a trivial and non-
signiﬁcant change in deviance (∆deviance ≈0.06). For objects of class ‘lmerMod’ the default
behavior is to reﬁt the models with ML if ﬁtted with REML = TRUE, which is necessary in
order to get sensible answers when comparing models that diﬀer in their ﬁxed eﬀects; this
can be controlled via the refit argument.
Computing p values
One of the more controversial design decisions of lme4 has been to omit the output of p values
associated with sequential ANOVA decompositions of ﬁxed eﬀects. The absence of analytical
results for null distributions of parameter estimates in complex situations (e.g., unbalanced
or partially crossed designs) is a long-standing problem in mixed-model inference. While the
null distributions (and the sampling distributions of non-null estimates) are asymptotically
normal, these distributions are not t distributed for ﬁnite size samples – nor are the corre-
sponding null distributions of diﬀerences in scaled deviances F distributed. Thus approximate
methods for computing the approximate degrees of freedom for t distributions, or the denom-
inator degrees of freedom for F statistics (Satterthwaite 1946; Kenward and Roger 1997), are
at best ad hoc solutions.
However, computing ﬁnite-size-corrected p values is sometimes necessary. Therefore, although
the package does not provide them (except via parametric bootstrapping, Section 5.1), we
have provided a help page to guide users in ﬁnding appropriate methods:
R> help("pvalues")

<!-- p.35 -->
Journal of Statistical Software
35
This help page provides pointers to other packages that provide machinery for calculating
p values associated with ‘merMod’ objects. It also suggests framing the inference problem as
a likelihood ratio test, achieved by supplying multiple ‘merMod’ objects to the anova method,
as well as alternatives to p values such as conﬁdence intervals.
Previous versions of lme4 provided the mcmcsamp function, which generated a Markov chain
Monte Carlo sample from the posterior distribution of the parameters (assuming ﬂat priors).
Due to diﬃculty in constructing a version of mcmcsamp that was reliable even in cases where
the estimated random-eﬀects variances were near zero, mcmcsamp has been withdrawn.
Computing conﬁdence intervals
As described above (Section 5.1), lme4 provides conﬁdence intervals (using confint) via
Wald approximations (for ﬁxed-eﬀects parameters only), likelihood proﬁling, or parametric
bootstrapping (the boot.type argument selects the bootstrap conﬁdence interval type).
As is typical for computationally intensive proﬁle conﬁdence intervals in R, the intervals can
be computed either directly from ﬁtted ‘merMod’ objects (in which case proﬁling is done
as an interim step), or from a previously computed likelihood proﬁle (of class ‘thpr’, for
“theta proﬁle”). Parametric bootstrapping conﬁdence intervals use a thin wrapper around
the bootMer function that passes the results to boot.ci from the boot package (Canty and
Ripley 2015; Davison and Hinkley 1997) for conﬁdence interval calculation.
In the running sleep study example, the 95% conﬁdence intervals estimated by all three
methods are quite similar.
The largest change is a 26% diﬀerence in conﬁdence interval
widths between proﬁle and parametric bootstrap methods for the correlation between the
intercept and slope random eﬀects ({−0.54,0.98} vs. {−0.48,0.68}).
General proﬁle zeta and related plots
lme4 provides several functions (built on lattice graphics, Sarkar 2008) for plotting the proﬁle
zeta functions (Section 5.1) and other related quantities.
• The proﬁle zeta plot (Figure 2; xyplot) is simply a plot of the proﬁle zeta function
for each model parameter; linearity of this plot for a given parameter implies that the
likelihood proﬁle is quadratic (and thus that Wald approximations would be reasonably
accurate).
• The proﬁle density plot (Figure 3; densityplot) displays an approximation of the
probability density function of the sampling distribution for each parameter. These
densities are derived by setting the cumulative distribution function (c.d.f) to be Φ(ζ)
where Φ is the c.d.f. of the standard normal distribution. This is not quite the same as
evaluating the distribution of the estimator of the parameter, which for mixed models
can be very diﬃcult, but it gives a reasonable approximation. If the proﬁle zeta plot is
linear, then the proﬁle density plot will be Gaussian.
• The proﬁle pairs plot (Figure 4; splom) gives an approximation of the two-dimensional
proﬁles of pairs of parameters, interpolated from the univariate proﬁles as described in
Bates and Watts (1988, Chapter 6). The proﬁle pairs plot shows two-dimensional 50%,
80%, 90%, 95% and 99% marginal conﬁdence regions based on the likelihood ratio, as
well as the proﬁle traces, which indicate the conditional estimates of each parameter

<!-- p.36 -->
36
Linear Mixed Models with lme4
ζ
−2
−1
0
1
2
20
30
40
σ1
−0.5
0.0
0.5
σ2
4
6
8
10
σ3
22
24
26
28
30
σ
240
250
260
270
(Intercept)
6
8
10
12
14
−2
−1
0
1
2
Days
Figure 2: Proﬁle zeta plot: xyplot(prof.obj)
for ﬁxed values of the other parameters. While panels above the diagonal show proﬁles
with respect to the original parameters (with random-eﬀects parameters on the standard
deviation/correlation scale, as for all proﬁle plots), the panels below the diagonal show
plots on the (ζi, ζj) scale. The below-diagonal panels allow us to see distortions from an
elliptical shape due to nonlinearity of the traces, separately from the one-dimensional
distortions caused by a poor choice of scale for the parameters. The ζ scales provide, in
some sense, the best possible set of single-parameter transformations for assessing the
contours. On the ζ scales the extent of a contour on the horizontal axis is exactly the
same as the extent on the vertical axis and both are centered about zero.
For users who want to build their own graphical displays of the proﬁle, there is a method for
as.data.frame that converts proﬁle (‘thpr’) objects to a more convenient format.
Computing ﬁtted and predicted values; simulating
Because mixed models involve random coeﬃcients, one must always clarify whether predic-
tions should be based on the marginal distribution of the response variable or on the distri-
bution that is conditional on the modes of the random eﬀects (Equation 12). The fitted
method retrieves ﬁtted values that are conditional on all of the modes of the random eﬀects;
the predict method returns the same values by default, but also allows for predictions to be
made conditional on diﬀerent sets of random eﬀects. For example, if the re.form argument
is set to NULL (the default), then the predictions are conditional on all random eﬀects in the
model; if re.form is ~ 0 or NA, then the predictions are made at the population level (all
random-eﬀects values set to zero). In models with multiple random eﬀects, the user can give
re.form as a formula that speciﬁes which random eﬀects are conditioned on.
lme4 also provides a simulate method, which allows similar ﬂexibility in conditioning on

<!-- p.37 -->
Journal of Statistical Software
37
density
0.00
0.02
0.04
0.06
10
20
30
40
50
σ1
0.0 0.2 0.4 0.6 0.8 1.0 1.2
−0.5
0.0
0.5
1.0
σ2
0.0
0.1
0.2
0.3
4
6
8
10
σ3
0.00 0.05 0.10 0.15 0.20 0.25
22
24
26
28
30
σ
0.000.010.020.030.040.050.06
230
240
250
260
270
(Intercept)
0.00 0.05 0.10 0.15 0.20 0.25
6
8
10
12
14
16
Days
Figure 3: Proﬁle density plot: densityplot(prof.obj).
random eﬀects; in addition it allows the user to choose (via the use.u argument) between
conditioning on the ﬁtted conditional modes or choosing a new set of simulated condi-
tional modes (zero-mean Normal deviates chosen according to the estimated random-eﬀects
variance-covariance matrices). Finally, the simulate method has a method for ‘formula’
objects, which allows for de novo simulation in the absence of a ﬁtted model. In this case,
the user must specify the random eﬀects (θ), ﬁxed eﬀects (β), and residual standard devia-
tion (σ) parameters via the newparams argument. The standard simulation method (based
on a ‘merMod’ object) is the basis of parametric bootstrapping (Section 5.1) and posterior
predictive simulation (Section 5.2); de novo simulation based on a formula provides a ﬂexible
framework for power analysis.
6. Conclusion
Mixed modeling is an extremely useful but computationally intensive technique. Computa-
tional limitations are especially important because mixed models are commonly applied to
moderately large data sets (104–106 observations). By developing an eﬃcient, general, and
(now) well-documented platform for ﬁtted mixed models in R, we hope to provide both a
practical tool for end users interested in analyzing data and a reusable, modular framework
for downstream developers interested in extending the class of models that can be easily and
eﬃciently analyzed in R.
We have learned much about linear mixed models in the process of developing lme4, both from
our own attempts to develop robust and reliable procedures and from the broad community
of lme4 users; we have attempted to describe many of these lessons here. In moving forward,
our main priorities are (1) to maintain the reference implementation of lme4 on the Compre-
