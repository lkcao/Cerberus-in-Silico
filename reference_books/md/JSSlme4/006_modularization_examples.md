# Modularization examples

Source: Bates, Machler, Bolker & Walker (2015) Fitting Linear Mixed-Effects Models Using lme4, Journal of Statistical Software 67(1). PDF pages 42-48. Cite as [JSSlme4/006_modularization_examples.md p.N].

<!-- p.42 -->
42
Linear Mixed Models with lme4
A. Modularization examples
The modularized functions in lme4 allow for ﬁner control of the various steps in ﬁtting mixed
models (Table 1). The main advantage of these functions is the ability to extend the class of
models that lmer is capable of ﬁtting. In general there are three steps to this process.
• Construct a mixed-model formula that is similar to the intended model.
• Using the modular functions, hook into and modify the ﬁtting process so that the desired
model is estimated.
• Use the estimated parameter values to make inferences.
Note that the many tools of the output module become unavailable for suﬃciently extensive
departures from the class of models ﬁtted by lmer. Therefore, this last inference step may
be more involved in the modular approach than with inference from models ﬁtted by lmer.
Here we provide two examples that illustrate this process.
A.1. Zero slope-slope covariance models
Consider the following mixed-model formula,
R> form <- respVar ~ 1 + (explVar1 + explVar2 | groupFac)
in which we have a ﬁxed intercept and two random-eﬀects terms, each with a random slope
and intercept. The lmer function would ﬁt this formula to data by estimating an unstructured
3×3 covariance matrix giving the variances and covariances among the intercept and the two
slopes. It is not possible to use the current version of lmer to ﬁt a model with the following
two properties: (1) the slopes are uncorrelated and (2) the intercept is correlated with both
of the slopes. We illustrate the use of the modular functions in lme4 to ﬁt such a model.
Simulate from a zero slope-slope covariance model
We simulate data from such a model using a balanced design with a single grouping factor.
We use lme4’s utilities for constructing a template from the model formula, with which to
conduct these simulations. We simulate a balanced design with 500 levels to the grouping
factor and 20 observations per group,
R> set.seed(1)
R> dat <- mkDataTemplate(form, nGrps = 500, nPerGrp = 20, rfunc = rnorm)
R> head(dat)
groupFac
respVar
explVar1
explVar2
1
1 -0.6264538 -0.8043316
0.2353485
2
1
0.1836433 -1.0565257
0.2448250
3
1 -0.8356286 -1.0353958 -0.6421869
4
1
1.5952808 -1.1855604 -1.9348085
5
1
0.3295078 -0.5004395
1.0386957
6
1 -0.8204684 -0.5249887 -0.2835501

<!-- p.43 -->
Journal of Statistical Software
43
The initial parameters for this model may be obtained using mkParsTemplate.
R> (pars <- mkParsTemplate(form, dat))
$beta
(Intercept)
0
$theta
groupFac.(Intercept) groupFac.explVar1.(Intercept)
1
0
groupFac.explVar2.(Intercept)
groupFac.explVar1
0
1
groupFac.explVar2.explVar1
groupFac.explVar2
0
1
$sigma
[1] 1
We wish to simulate random eﬀects from the following covariance matrix,
R> vc <- matrix(c(1.0, 0.5, 0.5, 0.5, 1.0, 0.0, 0.5, 0.0, 1.0), 3, 3)
Here the intercept is correlated with each of the two slopes, but the slopes are uncorre-
lated. The theta vector that corresponds to this covariance matrix can be computed using
lme4’s facilities for converting between various representations of (co-)variance structures (see
?vcconv).
R> pars$theta[] <- Vv_to_Cv(mlist2vec(vc))
With these new parameters installed, we simulate a response variable.
R> dat$respVar <- simulate(form, newdata = dat, newparams = pars,
+
family = "gaussian")[[1]]
Indeed this data set appears to contain intercept-slope correlations, but not slope-slope cor-
relations, as we see using the lmList function.
R> formLm <- form
R> formLm[[3]] <- findbars(form)[[1]]
R> print(formLm)
respVar ~ explVar1 + explVar2 | groupFac
R> cor(t(sapply(lmList(formLm, dat), coef)))
(Intercept)
explVar1
explVar2
(Intercept)
1.0000000 0.52889639 0.42648559
explVar1
0.5288964 1.00000000 0.06094783
explVar2
0.4264856 0.06094783 1.00000000

<!-- p.44 -->
44
Linear Mixed Models with lme4
This lmList function computes ordinary linear models for each level of the grouping factor.
Next we show how to ﬁt a proper mixed model to these data.
Fitting a zero slope-slope covariance model
The main challenge with ﬁtting a zero slope-slope model is the need to ﬁgure out which
Cholesky decompositions correspond to variance-covariance matrices with structural zeros
between the slopes. There are two general approaches to solving this problem. The ﬁrst is to
reorder the rows and columns of the covariance matrix so that the intercept column comes
last. In this case, setting the second component of the covariance parameter vector, θ, to
zero will achieve the desired covariance structure. However, we consider a second approach,
which retains the ordering produced by the lFormula function: (1) intercept, (2) ﬁrst slope,
and (3) second slope. The covariance structure for the random eﬀects in this model is given
by the following covariance matrix and its associated Cholesky decomposition.


σ2
1
σ12
σ13
σ21
σ2
2
0
σ31
0
σ2
3

=


θ1
0
0
θ2
θ4
0
θ3
θ5
θ6




θ1
θ2
θ3
0
θ4
θ5
0
0
θ6


(69)
where the σ parameters give the standard deviations and covariances, and the θ parameters
are the elements of the Cholesky decomposition. The key feature of this covariance matrix is
the structural zero indicating no covariance between the two slopes. Therefore, in order to
ensure the structural zero, we must have
θ5 = −θ2θ3
θ4
.
(70)
To represent this restriction in R we introduce a length ﬁve vector, phi, which we convert
into an appropriate theta vector using the following function.
R> phiToTheta <- function(phi) {
+
theta5 <- -(phi[2] * phi[3])/phi[4]
+
c(phi[1:4], theta5, phi[5])
+
}
We may therefore optimize the structured model by optimizing over phi instead of theta.
We begin to construct an appropriate objective function for such an optimization by taking
the ﬁrst two modular steps, resulting in a deviance function of theta.
R> lf <- lFormula(formula = form, data = dat, REML = TRUE)
R> devf <- do.call(mkLmerDevfun, lf)
This deviance function is a function of the unconstrained theta vector, but we require a
deviance function of the constrained phi vector. We therefore construct a wrapper around
the deviance function as follows.
R> devfWrap <- function(phi) devf(phiToTheta(phi))
Finally, we optimize the deviance function,

<!-- p.45 -->
Journal of Statistical Software
45
R> opt <- bobyqa(par = lf$reTrms$theta[-5], fn = devfWrap,
+
lower = lf$reTrms$lower[-5])
To extract and label the estimated covariance matrix of the random eﬀects, we may use the
conversion functions (?vcconv) and the column names of the random-eﬀects model matrix
(cnms). We construct this estimated matrix and compare it with the true matrix used to
simulate the data.
R> vcEst <- vec2mlist(Cv_to_Vv(phiToTheta(opt$par)))[[1]]
R> dimnames(vcEst) <- rep(lf$reTrms$cnms, 2)
R> round(vcEst, 2)
groupFac
groupFac
(Intercept) explVar1 explVar2
(Intercept)
1.00
0.57
0.42
explVar1
0.57
1.11
0.00
explVar2
0.42
0.00
0.99
R> vc
[,1] [,2] [,3]
[1,]
1.0
0.5
0.5
[2,]
0.5
1.0
0.0
[3,]
0.5
0.0
1.0
We see that the estimated covariance matrix provides a good estimate of the true matrix.
A.2. Additive models
It is possible to interpret additive models as a particular class of mixed models (Wood and
Scheipl 2014).
The main beneﬁt of this approach is that it bypasses the need to select
a smoothness parameter using cross-validation or generalized cross-validation. However, it
is inconvenient to specify additive models using the lme4 formula interface.
The gamm4
package wraps the modularized functions of lme4 within a more convenient interface (Wood
and Scheipl 2014). In particular, the strategy involves the following steps:
1. Convert a gamm4 formula into an lme4 formula that approximates the intended model.
2. Parse this formula using lFormula.
3. Modify the resulting transposed random-eﬀects model matrix, Z⊤, so that the intended
additive model results.
4. Fit the resulting model using the remaining modularized functions (Table 1).
Here we illustrate this general strategy using a simple simulated data set,

<!-- p.46 -->
46
Linear Mixed Models with lme4
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
−2
−1
0
1
2
−1.0
−0.5
0.0
0.5
1.0
x
y
fitted
generating
Figure 5: Data and predictions from the generating and ﬁtted model.
R> library("gamm4")
R> library("splines")
R> set.seed(1)
R> n <- 100
R> pSimulation <- 3
R> pStatistical <- 8
R> x <- rnorm(n)
R> Bsimulation <- ns(x, pSimulation)
R> Bstatistical <- ns(x, pStatistical)
R> beta <- rnorm(pSimulation)
R> y <- as.numeric(Bsimulation %*% beta + rnorm(n, sd = 0.3))
where pSimulation is the number of columns in the simulation model matrix and pStatistical
is the number of columns in the statistical model matrix.
We plot the resulting data along with the predictions from the generating model (see Figure 6),
R> par(mar = c(4, 4, 1, 1), las = 1, bty = "l")
R> plot(x, y, las = 1)
R> lines(x[order(x)], (Bsimulation %*% beta)[order(x)])
We now set up an approximate lme4 model formula, and parse it using lFormula,
R> pseudoGroups <- as.factor(rep(1:pStatistical, length = n))
R> parsedFormula <- lFormula(y ~ x + (1 | pseudoGroups))
We now insert a spline basis into the parsedFormula object,
R> parsedFormula$reTrms <- within(parsedFormula$reTrms, {
+
Bt <- t(as.matrix(Bstatistical))[]

<!-- p.47 -->
Journal of Statistical Software
47
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
−2
−1
0
1
2
−1.0
−0.5
0.0
0.5
1.0
x
y
Figure 6: Data and predictions from the generating model.
+
cnms$pseudoGroups <- "spline"
+
Zt <- as(Bt, class(Zt))
+
})
Finally we continue with the remaining modular steps,
R> devianceFunction <- do.call(mkLmerDevfun, parsedFormula)
R> optimizerOutput <- optimizeLmer(devianceFunction)
R> mSpline <- mkMerMod(rho = environment(devianceFunction),
+
opt = optimizerOutput, reTrms = parsedFormula$reTrms,
+
fr = parsedFormula$fr)
R> mSpline
Linear mixed model fit by REML ['lmerMod']
REML criterion at convergence: 60.734
Random effects:
Groups
Name
Std.Dev.
pseudoGroups spline 0.2930
Residual
0.3001
Number of obs: 100, groups:
pseudoGroups, 8
Fixed Effects:
(Intercept)
x
-0.03712
-0.17137
Computing the ﬁtted values of this additive model requires some custom code, and illustrates
the general principle that methods for ‘merMod’ objects constructed from modular ﬁts should
only be used if the user knows what she is doing,

<!-- p.48 -->
48
Linear Mixed Models with lme4
R> xNew <- seq(min(x), max(x), length = 100)
R> newBstatistical <- predict(Bstatistical, xNew)
R> yHat <-
cbind(1, xNew) %*% getME(mSpline, "fixef") +
+
newBstatistical %*% getME(mSpline, "u")
R> par(mar = c(4, 4, 1, 1), las = 1, bty = "l")
R> plot(x, y); lines(xNew, yHat)
R> lines(x[order(x)], (Bsimulation %*% beta)[order(x)], lty = 2)
R> legend("topright", bty = "n", c("fitted", "generating"), lty = 1:2,
+
col = 1)
For the resulting plot see Figure 5.
Aﬃliation:
Douglas Bates
Department of Statistics, University of Wisconsin
1300 University Ave.
Madison, WI 53706, United States of America
E-mail: bates@stat.wisc.edu
Martin Mächler
Seminar für Statistik, HG G 16
ETH Zurich
8092 Zurich, Switzerland
E-mail: maechler@stat.math.ethz.ch
Benjamin M. Bolker
Departments of Mathematics & Statistics and Biology
McMaster University
1280 Main Street W
Hamilton, ON L8S 4K1, Canada
E-mail: bolker@mcmaster.ca
Steven C. Walker
Department of Mathematics & Statistics
McMaster University
1280 Main Street W
Hamilton, ON L8S 4K1, Canada
E-mail: scwalker@math.mcmaster.ca
Journal of Statistical Software
http://www.jstatsoft.org/
published by the Foundation for Open Access Statistics
http://www.foastat.org/
October 2015, Volume 67, Issue 1
Submitted: 2014-06-30
doi:10.18637/jss.v067.i01
Accepted: 2015-01-23
