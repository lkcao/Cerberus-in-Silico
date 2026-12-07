# Experiments and Quasi-Experiments > Quasi Experiments

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 298-309. Cite as [ITER/087_quasi_experiments.md p.N].

<!-- p.298 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
297
Massachusetts in Chapter 9. It turns out that the estimates are indeed very similar. Please refer to the
aforementioned section in the book for a more detailed discussion.
13.4
Quasi Experiments
In quasi-experiments, “as if” randomness is exploited to use methods similar to those that have been
discussed in the previous chapter. There are two types of quasi-experiments:1
1. Random variations in individual circumstances allow to view the treatment “as if” it was randomly
determined.
2. The treatment is only partially determined by “as if” random variation.
The former allows to estimate the effect using either model (13.2), i.e., the difference estimator with
additional regressors, or, if there is doubt that the “as if” randomness does not entirely ensure that there
are no systematic differences between control and treatment group, using the differences-in-differences
(DID) estimator. In the latter case, an IV approach for estimation of a model like (13.2) which uses the
source of “as if” randomness in treatment assignment as the instrument may be applied.
Some more advanced techniques that are helpful in settings where the treatment assignment is (partially)
determined by a threshold in a so-called running variable are sharp regression discontinuity design
(RDD) and fuzzy regression discontinuity design (FRDD).
We briefly review these techniques and, since the book does not provide any empirical examples in
this section, we will use our own simulated data in a minimal example to discuss how DID, RDD and
FRDD can be applied in R.
The Differences-in-Differences Estimator
In quasi-experiments the source of “as if” randomness in treatment assignment can often not entirely
prevent systematic differences between control and treatment groups. This problem was encountered by
Card and Krueger (1994) who use geography as the “as if” random treatment assignment to study the
effect on employment in fast-food restaurants caused by an increase in the state minimum wage in New
Jersey in the year of 1992. Their idea was to use the fact that the increase in minimum wage applied
to employees in New Jersey (treatment group) but not to those living in neighboring Pennsylvania
(control group).
It is quite conceivable that such a wage hike is not correlated with other determinants of employment.
However, there still might be some state-specific differences and thus differences between control and
treatment group. This would render the differences estimator biased and inconsistent. Card and
Krueger (1994) solved this by using a DID estimator: they collected data in February 1992 (before
the treatment) and November 1992 (after the treatment) for the same restaurants and estimated the
effect of the wage hike by analyzing differences in the differences in employment for New Jersey and
Pennsylvania before and after the increase.2 The DID estimator is
bβdiffs-in-diffs
1
= (Y
treatment,after −Y
treatment,before) −(Y
control,after −Y
control,before)
(13.9)
=∆Y
treatment −∆Y
control,
(13.10)
with
• Y
treatment,before - the sample average in the treatment group before the treatment
1See Chapter 13.4 of the book for some example studies that are based on quasi-experiments.
2Also see the box What is the Effect on Employment of the Minimum Wage? in Chapter 13.4 of the book.

<!-- p.299 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
298
• Y
treatment,after - the sample average in the treatment group after the treatment
• Y
treatment,before - the sample average in the control group before the treatment
• Y
treatment,after - the sample average in the control group after the treatment.
We now use R to reproduce Figure 13.1 of the book.
# initialize plot and add control group
plot(c(0, 1), c(6, 8),
type = "p",
ylim = c(5, 12),
xlim = c(-0.3, 1.3),
main = "The Differences-in-Differences Estimator",
xlab = "Period",
ylab = "Y",
col = "steelblue",
pch = 20,
xaxt = "n",
yaxt = "n")
axis(1, at = c(0, 1), labels = c("before", "after"))
axis(2, at = c(0, 13))
# add treatment group
points(c(0, 1, 1), c(7, 9, 11),
col = "darkred",
pch = 20)
# add line segments
lines(c(0, 1), c(7, 11), col = "darkred")
lines(c(0, 1), c(6, 8), col = "steelblue")
lines(c(0, 1), c(7, 9), col = "darkred", lty = 2)
lines(c(1, 1), c(9, 11), col = "black", lty = 2, lwd = 2)
# add annotations
text(1, 10, expression(hat(beta)[1]ˆ{DID}), cex = 0.8, pos = 4)
text(0, 5.5, "s. mean control", cex = 0.8 , pos = 4)
text(0, 6.8, "s. mean treatment", cex = 0.8 , pos = 4)
text(1, 7.9, "s. mean control", cex = 0.8 , pos = 4)
text(1, 11.1, "s. mean treatment", cex = 0.8 , pos = 4)

<!-- p.300 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
299
The Differences−in−Differences Estimator
Period
Y
before
after
β^
1
DID
s. mean control
s. mean treatment
s. mean contr
s. mean treatm
The DID estimator (13.10) can also be written in regression notation: bβDID
1
is the OLS estimator of β1
in
∆Yi = β0 + β1Xi + ui,
(13.11)
where ∆Yi denotes the difference in pre- and post-treatment outcomes of individual i and Xi is the
treatment indicator.
Adding additional regressors that measure pre-treatment characteristics to (13.11) we obtain
∆Yi = β0 + β1Xi + β2W1i + · · · + β1+rWri + ui,
(13.12)
the difference-in-differences estimator with additional regressors. The additional regressors may lead
to a more precise estimate of β1.
We keep things simple and focus on estimation of the treatment effect using DID in the simplest case,
that is a control and a treatment group observed for two time periods — one before and one after the
treatment. In particular, we will see that there are three different ways to proceed.
First, we simulate pre- and post-treatment data using R.
# set sample size
n <- 200
# define treatment effect
TEffect <- 4
# generate treatment dummy
TDummy <- c(rep(0, n/2), rep(1, n/2))
# simulate pre- and post-treatment values of the dependent variable
y_pre <- 7 + rnorm(n)
y_pre[1:n/2] <- y_pre[1:n/2] - 1
y_post <- 7 + 2 + TEffect * TDummy + rnorm(n)
y_post[1:n/2] <- y_post[1:n/2] - 1

<!-- p.301 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
300
Next we plot the data. The function jitter() is used to add some artificial dispersion in the horizontal
component of the points so that there is less overplotting. The function alpha() from the package
scales allows to adjust the opacity of colors used in plots.
library(scales)
pre <- rep(0, length(y_pre[TDummy==0]))
post <- rep(1, length(y_pre[TDummy==0]))
# plot control group in t=1
plot(jitter(pre, 0.6),
y_pre[TDummy == 0],
ylim = c(0, 16),
col = alpha("steelblue", 0.3),
pch = 20,
xlim = c(-0.5, 1.5),
ylab = "Y",
xlab = "Period",
xaxt = "n",
main = "Artificial Data for DID Estimation")
axis(1, at = c(0, 1), labels = c("before", "after"))
# add treatment group in t=1
points(jitter(pre, 0.6),
y_pre[TDummy == 1],
col = alpha("darkred", 0.3),
pch = 20)
# add control group in t=2
points(jitter(post, 0.6),
y_post[TDummy == 0],
col = alpha("steelblue", 0.5),
pch = 20)
# add treatment group in t=2
points(jitter(post, 0.6),
y_post[TDummy == 1],
col = alpha("darkred", 0.5),
pch = 20)

<!-- p.302 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
301
0
5
10
15
Artificial Data for DID Estimation
Period
Y
before
after
After the treatment, both the control and treatment groups have a higher mean, but the increase is
stronger in the treatment group. Using DID we may estimate how much of that difference is due to the
treatment.
It is straightforward to compute the DID estimate in the fashion of (13.10).
# compute the DID estimator for the treatment effect 'by hand'
mean(y_post[TDummy == 1]) - mean(y_pre[TDummy == 1]) -
(mean(y_post[TDummy == 0]) - mean(y_pre[TDummy == 0]))
#> [1] 3.960268
Notice that the estimate is close to 4, the value chosen as the treatment effect TEffect above. Since
(13.11) is a simple linear model, we may perform OLS estimation of this regression specification using
lm().
# compute the DID estimator using a linear model
lm(I(y_post - y_pre) ~ TDummy)
#>
#> Call:
#> lm(formula = I(y_post - y_pre) ~ TDummy)
#>
#> Coefficients:
#> (Intercept)
TDummy
#>
2.104
3.960
We find that the estimates coincide. Furthermore, one can show that the DID estimate obtained by
estimating specification (13.11) is the same as the OLS estimate of βT E in
Yi =β0 + β1Di + β2Periodi + βT E(Periodi × Di) + εi,
(13.13)
where Di is the binary treatment indicator, Periodi is a binary indicator for the after-treatment period
and the Periodi × Di is the interaction of both.
As for (13.11), estimation of (13.13) using R is straightforward. See Chapter 8 for a discussion of
interaction terms.

<!-- p.303 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
302
# prepare data for DID regression using the interaction term
d <- data.frame("Y" = c(y_pre,y_post),
"Treatment" = TDummy,
"Period" = c(rep("1", n), rep("2", n)))
# estimate the model
lm(Y ~ Treatment * Period, data = d)
#>
#> Call:
#> lm(formula = Y ~ Treatment * Period, data = d)
#>
#> Coefficients:
#>
(Intercept)
Treatment
Period2
Treatment:Period2
#>
5.858
1.197
2.104
3.960
As expected, the estimate of the coefficient on the interaction of the treatment dummy and the time
dummy coincide with the estimates obtained using (13.10) and OLS estimation of (13.11).
Regression Discontinuity Estimators
Consider the model
Yi =β0 + β1Xi + β2Wi + ui
(13.14)
and let
Xi =
(
1,
Wi ≥c
0,
Wi < c,
so that the receipt of treatment, Xi, is determined by some threshold c of a continuous variable Wi,
the so called running variable. The idea of regression discontinuity design is to use observations with a
Wi close to c for estimation of β1. β1 is the average treatment effect for individuals with Wi = c which
is assumed to be a good approximation to the treatment effect in the population. (13.14) is called a
sharp regression discontinuity design because treatment assignment is deterministic and discontinuous
at the cutoff: all observations with Wi < c do not receive treatment and all observations where Wi ≥c
are treated.
The subsequent code chunks show how to estimate a linear SRDD using R and how to produce plots in
the way of Figure 13.2 of the book.
# generate some sample data
W <- runif(1000, -1, 1)
y <- 3 + 2 * W + 10 * (W>=0) + rnorm(1000)
# load the package 'rddtools'
library(rddtools)
# construct rdd_data
data <- rdd_data(y, W, cutpoint = 0)
# plot the sample data
plot(data,
col = "steelblue",
cex = 0.35,

<!-- p.304 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
303
xlab = "W",
ylab = "Y")
−1.0
−0.5
0.0
0.5
1.0
0
5
10
15
W
Y
h=0.0198/0.0198,		n bins=102 (51/51)
The argument nbins sets the number of bins the running variable is divided into for aggregation. The
dots represent bin averages of the outcome variable.
We may use the function rdd_reg_lm() to estimate the treatment effect using model (13.14) for the
artificial data generated above. By choosing slope = "same" we restrict the slopes of the estimated
regression function to be the same on both sides of the jump at the cutpoint W = 0.
# estimate the sharp RDD model
rdd_mod <- rdd_reg_lm(rdd_object = data,
slope = "same")
summary(rdd_mod)
#>
#> Call:
#> lm(formula = y ~ ., data = dat_step1, weights = weights)
#>
#> Residuals:
#>
Min
1Q
Median
3Q
Max
#> -3.2361 -0.6779 -0.0039
0.7113
3.0096
#>
#> Coefficients:
#>
Estimate Std. Error t value Pr(>|t|)
#> (Intercept)
2.93889
0.07082
41.50
<2e-16 ***
#> D
10.12692
0.12631
80.18
<2e-16 ***
#> x
1.88249
0.11074
17.00
<2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
#>
#> Residual standard error: 1.019 on 997 degrees of freedom
#> Multiple R-squared:
0.972,
Adjusted R-squared:
0.972
#> F-statistic: 1.732e+04 on 2 and 997 DF,
p-value: < 2.2e-16
The coefficient estimate of interest is labeled D. The estimate is very close to the treatment effect chosen
in the DGP above.

<!-- p.305 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
304
It is easy to visualize the result: simply call plot() on the estimated model object.
# plot the RDD model along with binned observations
plot(rdd_mod,
cex = 0.35,
col = "steelblue",
xlab = "W",
ylab = "Y")
−1.0
−0.5
0.0
0.5
1.0
2
4
6
8
12
16
W
Y
h=0.9961/0.9961,		n bins=3 (1/2)
As above, the dots represent averages of binned observations.
So far we assumed that crossing of the threshold determines receipt of treatment so that the jump of the
population regression functions at the threshold can be regarded as the causal effect of the treatment.
When crossing the threshold c is not the only cause for receipt of the treatment, treatment is no a
deterministic function of Wi. Instead, it is useful to think of c as a threshold where the probability of
receiving the treatment jumps.
This jump may be due to unobservable variables that have impact on the probability of being treated.
Thus, Xi in (13.14) will be correlated with the error ui and it becomes more difficult to consistently
estimate the treatment effect. In this setting, using a fuzzy regression discontinuity design which is
based an IV approach may be a remedy: take the binary variable Zi as an indicator for crossing of the
threshold,
Zi =
(
1,
Wi ≥c
0,
Wi < c,
and assume that Zi relates to Yi only through the treatment indicator Xi. Then Zi and ui are
uncorrelated but Zi influences receipt of treatment so it is correlated with Xi. Thus, Zi is a valid
instrument for Xi and (13.14) can be estimated using TSLS.
The following code chunk generates sample data where observations with a value of the running variable
Wi below the cutoff c = 0 do not receive treatment and observations with Wi ≥0 do receive treatment
with a probability of 80% so that treatment status is only partially determined by the running variable
and the cutoff. Treatment leads to an increase in Y by 2 units. Observations with Wi ≥0 that do not
receive treatment are called no-shows: think of an individual that was assigned to receive the treatment
but somehow manages to avoid it.

<!-- p.306 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
305
library(MASS)
# generate sample data
mu <- c(0, 0)
sigma <- matrix(c(1, 0.7, 0.7, 1), ncol = 2)
set.seed(1234)
d <- as.data.frame(mvrnorm(2000, mu, sigma))
colnames(d) <- c("W", "Y")
# introduce fuzziness
d$treatProb <- ifelse(d$W < 0, 0, 0.8)
fuzz <- sapply(X = d$treatProb, FUN = function(x) rbinom(1, 1, prob = x))
# treatment effect
d$Y <- d$Y + fuzz * 2
sapply() applies the function provided to FUN to every element of the argument X. Here, since
d$treatProb is a vector, the result is a vector, too.
We plot all observations and use blue color to mark individuals that did not receive the treatment and
use red color for those who received the treatment.
# generate a colored plot of treatment and control group
plot(d$W, d$Y,
col = c("steelblue", "darkred")[factor(fuzz)],
pch= 20,
cex = 0.5,
xlim = c(-3, 3),
ylim = c(-3.5, 5),
xlab = "W",
ylab = "Y")
# add a dashed vertical line at cutoff
abline(v = 0, lty = 2)
#add legend
legend("topleft",pch=20,col=c("steelblue","darkred"),
legend=c("Do not receive treatment","Receive treatment"))

<!-- p.307 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
306
−3
−2
−1
0
1
2
3
−2
0
2
4
W
Y
Do not receive treatment
Receive treatment
Obviously, receipt of treatment is no longer a deterministic function of the running variable W. Some
observations with W ≥0 did not receive the treatment. We may estimate a FRDD by additionally
setting treatProb as the assignment variable z in rdd_data().
Then rdd_reg_lm() applies the
following TSLS procedure: treatment is predicted using Wi and the cutoff dummy Zi, the instrumental
variable, in the first stage regression. The fitted values from the first stage regression are used to obtain
a consistent estimate of the treatment effect using the second stage where the outcome Y is regressed
on the fitted values and the running variable W.
# estimate the Fuzzy RDD
data <- rdd_data(d$Y, d$W,
cutpoint = 0,
z = d$treatProb)
frdd_mod <- rdd_reg_lm(rdd_object = data,
slope = "same")
frdd_mod
#> ### RDD regression: parametric ###
#>
Polynomial order:
1
#>
Slopes:
same
#>
Number of obs: 2000 (left: 999, right: 1001)
#>
#>
Coefficient:
#>
Estimate Std. Error t value
Pr(>|t|)
#> D 1.981297
0.084696
23.393 < 2.2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The estimate is close to 2, the population treatment effect. We may call plot() on the model object to
obtain a figure consisting of binned data and the estimated regression function.
# plot estimated FRDD function
plot(frdd_mod,
cex = 0.5,
lwd = 0.4,
xlim = c(-4, 4),
ylim = c(-3.5, 5),
xlab = "W",

<!-- p.308 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
307
ylab = "Y")
−4
−2
0
2
4
−2
0
2
4
W
Y
h=3.3374/3.3374,		n bins=4 (2/2)
What if we used a SRDD instead, thereby ignoring the fact that treatment is not perfectly determined
by the cutoff in W? We may get an impression of the consequences by estimating an SRDD using the
previously simulated data.
# estimate SRDD
data <- rdd_data(d$Y,
d$W,
cutpoint = 0)
srdd_mod <- rdd_reg_lm(rdd_object = data,
slope = "same")
srdd_mod
#> ### RDD regression: parametric ###
#>
Polynomial order:
1
#>
Slopes:
same
#>
Number of obs: 2000 (left: 999, right: 1001)
#>
#>
Coefficient:
#>
Estimate Std. Error t value
Pr(>|t|)
#> D 1.585038
0.067756
23.393 < 2.2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The estimate obtained using a SRDD is suggestive of a substantial downward bias. In fact, this
procedure is inconsistent for the true causal effect so increasing the sample would not alleviate the bias.
The book continues with a discussion of potential problems with quasi-experiments. As for all empirical
studies, these potential problems are related to internal and external validity. This part is followed by a
technical discussion of treatment effect estimation when the causal effect of treatment is heterogeneous
in the population. We encourage you to work on these sections on your own.

<!-- p.309 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
308
Summary
This chapter has introduced the concept of causal effects in randomized controlled experiments and
quasi-experiments where variations in circumstances or accidents of nature are treated as sources of
“as if” random assignment to treatment. We have also discussed methods that allow for consistent
estimation of these effects in both settings. These included the differences estimator, the differences-
in-differences estimator as well as sharp and fuzzy regression discontinuity design estimators. It was
shown how to apply these estimation techniques in R.
In an empirical application we have shown how to replicate the results of the analysis of the STAR data
presented in Chapter 13.3 of the book using R. This study uses a randomized controlled experiment to
assess whether smaller classes improve students’ performance on standardized tests. Being related to a
randomized controlled experiment, the data of this study is fundamentally different to those used in the
cross-section studies in Chapters 4 to 8. We therefore have motivated usage of a differences estimator.
Chapter 12.4 demonstrated how estimates of treatment effects can be obtained when the design of the
study is a quasi-experiment that allows for differences-in-differences or regression discontinuity design
estimators. In particular, we have introduced functions of the package rddtools that are convenient
for estimation as well as graphical analysis when estimating a regression discontinuity design.
13.5
Exercises
The subsequent exercises guide you in reproducing some of the results presented in one of the most
famous DID studies by Card and Krueger (1994). The authors use geography as the “as if” random
treatment assignment to study the effect on employment in fast food restaurants caused by an increase
in the state minimum wage in New Jersey in the year of 1992, see Chapter 13.4.
The study is based on survey data collected in February 1992 and in November 1992, after New Jersey’s
minimum wage rose by $0.80 from $4.25 to $5.05 in April 1992.
Estimating the effect of the wage increase simply by computing the change in employment in New
Jersey (as you are asked to do in Exercise 3) would fail to control for omitted variables. By using
Pennsylvania as a control in a difference-in-differences (DID) model one can control for variables with a
common influence on New Jersey (treatment group) and Pennsylvania (control group). This reduces
the risk of omitted variable bias enormously and even works when these variables are unobserved.
For the DID approach to work we must assume that New Jersey and Pennsylvania have parallel trends
over time, i.e., we assume that the (unobserved) factors influence employment in Pennsylvania and New
Jersey in the same manner. This allows to interpret an observed change in employment in Pennsylvania
as the change New Jersey would have experienced if there was no increase in minimum wage (and vice
versa).
Against to what standard economic theory would suggest, the authors did not find evidence that the
increased minimum wage induced an increase in unemployment in New Jersey using the DID approach:
quite the contrary, their results suggest that the $0.80 minimum wage increase in New Jersey led to a
2.75 full-time equivalent (FTE) increase in employment.
