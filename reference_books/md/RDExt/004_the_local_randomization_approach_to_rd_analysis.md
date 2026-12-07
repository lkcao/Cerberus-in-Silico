# The Local Randomization Approach to RD Analysis (part 2/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 20-29. Cite as [RDExt/004_the_local_randomization_approach_to_rd_analysis.md p.N].

<!-- p.20 -->
2
LOCAL RANDOMIZATION RD APPROACH
limitation, since most common parameters do not allow for null hypotheses that are sharp.
2.2.2
Large Sample Methods: Neyman and Super-population Estimation and Infer-
ence
In some RD applications, even the smallest windows have many observations. In these cases, al-
though Fisherian methods continue to be valid and can certainly be used, researchers may choose
to use more standard methods that rely on large sample approximations. Compared to Fisherian
methods, the main advantage of large sample methods is that they provide consistent point estima-
tors of parameters of interest, in addition to leading to statistical inferences based on asymptotic
distributional approximations.
All large sample methods assume that the sample size is “large” (the formal requirement is
that the sample size tends to infinity). The application of these methods to the local randomization
RD context thus requires that the number of observations within the window W, NW, be large
enough. The are two kinds of frameworks for large sample methods, Neyman and super-population,
depending on whether the potential outcomes are seen as fixed or random.
In the Neyman framework, the potential outcomes (Yi(0), Yi(1)), i = 1, 2, . . . , n, are non-
stochastic, so all parameters are, in this sense, conditional on the potential outcomes. Neyman envi-
sions an urn model of assignment, where there is one urn per treatment condition and each urn has
the potential outcomes corresponding to that treatment condition for each unit. In the binary treat-
ment case, and proceeding conditionally for those units with Xi ∈W, the treatment urn contains
the NW “balls” Y1(1), Y2(1), . . . , YNW(1), and the control urn contains Y1(0), Y2(0), . . . , YNW(0). Es-
timates of average potential outcomes, µW,+ ≡
1
NW
P
i:Xi∈W Yi(1) and µW,−≡
1
NW
P
i:Xi∈W Yi(0),
are created by drawing balls from the urns. For example, in a fixed margins randomization, NW,+
balls are taken from the treated urn, and NW,−= NW −NW,+ are taken from the control urn,
in such a way that once a ball is taken from one urn, it disappears from the other. Because the
sampling is without replacement, the draws are not independent. The Neyman approach relies on
large sample approximations, imagining that the urn model is used many times to produce different
assignments of units to treatment and control.
In the super-population framework, the units are assumed to be drawn from a larger population
using independently and identically distributed (i.i.d.) sampling. This sampling scheme results in
the potential outcomes (Yi(0), Yi(1)), i = 1, 2, . . . , NW, being random variables rather than fixed
quantities. Thus, there are two sources of randomness: the sampling from the super-population,
and the assignment of the sampled units to treatment or control. In contrast, in the Neyman
framework (and also in Fisher’s) the only source of randomness is the treatment assignment. Table
2.1 compares the three approaches.
Regardless of whether a Fisher, Neyman or super-population approach is adopted, we can now
define parameters of interest. Let EW[·] denote the expectation computed with respect to the
18

<!-- p.21 -->
2
LOCAL RANDOMIZATION RD APPROACH
Sampling
Potential Outcomes
Sample size
Null hypothesis
Inferences
Fisher
None
Non-random
Fixed
Sharp
Exact
Neyman
Urn model
Non-random
Large
Non-sharp
Approximate
Super-population
i.i.d.
Random
Large
Non-sharp
Approximate
Table 2.1: Comparison of Statistical Frameworks: Fisherian, Neyman, and Super-population
probability PW, that is, the expectation computed conditionally for those units with Xi ∈W. The
local randomization Sharp RD treatment effect is the average treatment effect inside W:
θSRD ≡
1
NW
X
i:Xi∈W
EW[Yi(1) −Yi(0)].
The definition of θSRD is designed to cover both random and non-random potential outcomes under
different sampling schemes. In a Neyman framework, it reduces to θSRD =
1
NW
P
i:Xi∈W[Yi(1)−Yi(0)]
because the potential outcomes are fixed and the (conditional) expectation integrates to one. In
the super-population framework under i.i.d. sampling, we have θSRD = E[Yi(1) −Yi(0)|Xi ∈W].
The parameter θSRD is different from the continuity-based RD parameter τSRD defined in the
introduction and discussed in Foundations. While θSRD is an average effect inside an interval (the
window W), τSRD is an average at a single point (the cutoff c) where the number of observations
is zero whenever the score is continuously distributed. This means that the decision to adopt a
continuity-based approach versus a local randomization approach directly affects the definition of
the parameter of interest. Naturally, the smaller the window W is, the more conceptually similar
θSRD and τSRD become.
Under the local randomization assumptions invoked within W, we have
θSRD =
1
NW
X
i:Xi∈W
EW
h
TiYi
PW[Ti = 1]
i
−
1
NW
X
i:Xi∈W
EW
h
(1 −Ti)Yi
1 −PW[Ti = 1]
i
,
regardless of whether the potential outcomes are fixed or random. This identification result expresses
the counterfactual RD effect θSRD as a function of observed random variables, and suggests the
weighted difference-in-means estimator
bθSRD = ¯YW,+ −¯YW,−,
¯YW,+ =
1
NW,+
X
i:Xi∈W
ωiTiYi,
¯YW,−=
1
NW,−
X
i:Xi∈W
ωi(1 −Ti)Yi,
where ωi denotes an appropriately defined weighting scheme for unit i.
For example, when the assignment mechanism is Bernoulli, we have PW[Ti = 1] = p ∈(0, 1) for
all units with Xi ∈W. In this case, defining the weights as
ωi = NW,+
NW · p · Ti +
NW,−
NW · (1 −p) · (1 −Ti),
19

<!-- p.22 -->
2
LOCAL RANDOMIZATION RD APPROACH
we have EW[bθSRD] = EW[ ¯YW,+] −EW[ ¯YW,−] = θSRD, that is, bθSRD is unbiased for θSRD. This result fol-
lows from EW[TiYi] = EW[Ti]EW[Yi(1)] and EW[(1−Ti)Yi] = EW[Ti]EW[Yi(0)] from fixed potential
outcomes in the Neyman framework or from independence between the treatment assignment and
the potential outcomes in the super-population framework.
The standard difference-in-means estimator is a particular case of bθSRD with ωi = 1 for all units.
When the assignment mechanism follows a fixed-margins randomization, this choice of weighting
scheme makes bθSRD unbiased for θSRD, that is, EW[bθSRD] = θSRD. This follows from EW[Ti] = PW[Ti =
1] = NW,+
NW
for all i with Xi ∈W, and under the specific conditions on the potential outcomes
imposed in each framework. By implication, whenever the assignment mechanism does not follow a
fixed-margins randomization, the unweighted difference-in-means estimator is not unbiased for θSRD,
although it is consistent under standard large sample arguments. Thus, whenever the randomization
mechanism is assumed to be different from a fixed-margins randomization, the use of the unweighted
difference-in-means estimator must be justified based on large sample approximations.
For inference, both the Neyman and the super-population approaches rely on a Gaussian ap-
proximation justified by appropriate central limit theorems. A possibly conservative estimator of the
variance of bθSRD can be constructed using standard least squares results. A 100(1 −α)% confidence
interval can be constructed in the usual way by relying on a Gaussian large sample approximation
to the statistic of interest. For example, an approximate two-sided 95% confidence interval is
CILS =
h
ˆθSRD ± 1.96 ·
p
bV
i
,
where bV denotes an appropriate choice of variance estimator, which can depend on the specific
framework considered. A conservative choice is obtained if the so-called HC2 or HC3 heteroskedastic-
robust variance estimators are used. Hypothesis testing is based on Gaussian approximations as
well. The Neyman or super-population null hypothesis is
H0 :
1
NW
X
i:Xi∈W
EW[Yi(1)] =
1
NW
X
i:Xi∈W
EW[Yi(0)].
In contrast to Fisher’s sharp null hypothesis HF
0, this null hypothesis does not allow us to calculate
the full profile of potential outcomes for every possible realization of the treatment assignment
vector. Thus, unlike the Fisherian approach, the large sample approach to hypothesis testing relies
on an approximation and is therefore not exact but, when valid, it allows us to rely on well-known
methods for estimation and inference based on least squares and related approaches.
2.2.3
Local Randomization Estimation and Inference in Practice
We start the local randomization analysis of the U.S. Senate application using the function rdrandinf,
which is part of the rdlocrand library. The main arguments of rdrandinf include the outcome
variable Y, the running variable X, and the upper and lower limits of the window where inferences
20

<!-- p.23 -->
2
LOCAL RANDOMIZATION RD APPROACH
will be performed (wr and wl). We first choose the ad-hoc window [−2.5, 2.5], postponing the dis-
cussion of automatic data-driven window selection until the next section. To make inferences in
W = [−2.5, 2.5], we set wl = −2.5 and wr = 2.5. Since the implementation of Fisherian methods is
based on simulations, in order to ensure the replicability of the results at a later time, we set the
random seed using the seed argument.
R Snippet 2.2
> out <- rdrandinf(Y, X, wl = -2.5, wr = 2.5, seed = 50)
Cutoff c =
0.000
Left of c
Right of c
Number of obs
595
702
Eff. number of obs
63
57
Mean of outcome
44.068
53.235
S.d. of outcome
10.627
8.289
Window
-2.500
2.500
================================================================================
Finite sample
Large sample
------------------
-----------------------------
Statistic
T
P>|T|
P>|T|
Power vs d =
5.313
================================================================================
Diff. in means
9.167
0.000
0.000
0.866
================================================================================
By default, rdrandinf uses the following specifications: a polynomial of order zero (outcomes
are not transformed), a uniform kernel (the test statistic is computed using the unweighted obser-
vations), 1,000 simulations for Fisherian inference, null hypothesis set to τ0 = 0 (i.e. a test of HF
0
and H0), a fixed margins randomization mechanism, and a difference-in-means test statistic.
Although there is a total of 595 control observations and 702 treated observations, the number
of observations in the window [−2.5, 2.5] is much smaller, with only 63 elections below the cutoff
and 57 elections above it.
The last panel reports the results. The first column reports the type of test statistic employed
for testing the Fisherian sharp null hypothesis, and the column labeled T reports its value. In
this case, the difference-in-means is 9.167; given the information in the Mean of outcome row,
we see that this is the difference between a Democratic vote share of 53.235 percentage points in
elections where the Democratic party barely wins and 44.068 percentage points in elections where
the Democratic party barely loses. The Finite sample column reports the p-value (pF) associated
with a randomization-based test of the Fisherian sharp null hypothesis HF
0 (or the alternative sharp
null hypothesis HF
τ0 based on a constant treatment effect model if the user sets τ0̸ = 0 via the option
nulltau). This p-value is 0.000, which means we reject the sharp null hypothesis at 5%, 1%, 0.1%,
and even lower levels.
Finally, the Large sample columns in the bottom panel report inferences based on the large
sample approximate behavior of the (distribution of the) statistic—based on Neyman or superpop-
ulation approaches discussed above. The p-value reported here is thus the one associated with a
21

<!-- p.24 -->
2
LOCAL RANDOMIZATION RD APPROACH
test of the null hypothesis H0 that the average treatment effect is zero. The last column reports the
power of the test to reject a true average treatment effect equal to d, where by default d is set to
one half of the standard deviation of the outcome variable for the control group, which in this case
is 10.627 percentage points. As for the p-value, the calculation of the power versus the alternative
hypothesis d is based on the Gaussian approximation. The large sample p-value is 0.000, indicating
that this null hypothesis is also easily rejected at conventional levels. The estimated average effect
of 9.167 is large, approximately similar to one standard deviation of the control outcome.
We note the different interpretations of the difference-in-means test statistic in the Fisherian
versus large sample framework. In Fisherian inference, the difference-in-means is simply one of
the various test statistics that can be chosen to test the sharp null hypothesis, and should not be
interpreted as an estimated effect; this is because the focus is on hypothesis testing, not on point
estimation. In contrast, in the large sample framework (Neyman or super-population), the focus
is on the sample average treatment effect; since the difference-in-means is a consistent estimator
of this parameter under the assumptions we have made, it can be appropriately interpreted as an
estimated effect under those assumptions.
To illustrate how robust Fisherian inferences can be to the choice of randomization mechanism
and test statistic, we modify our call to randinf to use a binomial randomization mechanism, where
every unit in the ad-hoc window [−2.5, 2.5] has a 1/2 probability of being assigned to treatment.
For this, we first create an auxiliary variable that contains the treatment assignment probability of
every unit in the window; this variable is then passed as an argument to rdrandinf.
R Snippet 2.3
> bern_prob <- numeric(length(X))
> bern_prob[abs(X) > 2.5] <- NA
> bern_prob[abs(X) <= 2.5] <- 1/2
> out <- rdrandinf(Y, X, wl = -2.5, wr = 2.5, seed = 50, bernoulli = bern_prob)
We omit the output to conserve space, as the Fisherian inference results do not change. The
Fisherian p-value is again 0.000, the same p-value obtained above under the assumption of a fixed
margins randomization. The conclusion of rejection of HF
0 is therefore unchanged. This robustness
of the Fisherian p-value to the choice of fixed margins versus Bernoulli randomization is typical in
applications. The large sample results are of course exactly the same as before, since the choice of
randomization mechanism does not affect the large sample inferences.
We could also change the test statistics used to test the Fisherian sharp null hypothesis. For
example, to use the Kolmogorov-Smirnov test statistic instead of the difference-in-means, we can
use the option statistic = "ksmirnov" (not shown).
To obtain confidence intervals, we must specify a grid Gτ0 of treatment effect values to invert
tests of the sharp null hypothesis. The function rdrandinf tests the null hypotheses HF
τ0 : Yi(1) −
Yi(0) = τ0 for all values of τ0 in the grid and collects in the confidence interval all the hypotheses that
22

<!-- p.25 -->
2
LOCAL RANDOMIZATION RD APPROACH
fail to be rejected in a randomization-based test of the desired level (default is 0.05). To calculate
these confidence intervals, we create the grid, and then call rdrandinf with the ci option. For this
example, we choose a grid of values for τ0 between −20 and 20, with 0.10 increments. Thus, we
test Hτ0 for all τ0 ∈Gτ0 = {−20, −19.90, −19.80, . . . , 19.80, 19.90, 20}.
R Snippet 2.4
> ci_vec <- c(0.05, seq(from = -20, to = 20, by = 0.1))
> out <- rdrandinf(Y, X, wl = -2.5, wr = 2.5, seed = 50, ci = ci_vec)
95% confidence interval: [5.7,12.6]
The Fisherian 95% confidence interval is [5.7, 12.6]. This confidence interval assumes a constant
treatment effect model. The interpretation is therefore that, given the assumed randomization
mechanism and the constant treatment effect model Yi(1) = Yi(0) + τ, all values of τ between 5.7
and 12.6 fail to be rejected with a 5%-level randomization-based Fisherian test.
2.2.4
How to Choose the Window
In practice, the window W is almost always unknown and must be chosen; this is an important
step in the implementation of the local randomization RD approach. For simplicity, the windows we
consider are symmetric around the cutoff, i.e. W = [c−w, c+w] for w ≥0. One option is to choose
W in an ad hoc way. For example, a scholar may believe that elections decided by 0.5 percentage
points or less are essentially decided as if by the flip of a coin, and choose W = [c −0.5, c + 0.5].
The disadvantage of an ad-hoc method is that it lacks transparency and objectivity.
A preferred alternative is to use a principled data-driven procedure. A leading example is based
on predetermined covariates—variables that capture important characteristics of the units and
whose values are determined before the treatment is assigned and received. This approach requires
assuming that there exists at least one predetermined covariate, Zi, that is associated with the run-
ning variable only outside the window W = W0 where the local randomization assumptions hold.
Specifically, the requirement is that Zi be associated with the score in windows larger than W0,
possibly due to correlation between the score and another characteristic that also affects Zi, but
independent of the score in W0 and all smaller windows. Moreover, because Zi is a predetermined
covariate, the effect of the treatment on Zi is zero by construction. Figure 2.4 shows a hypothetical
illustration based on the conditional expectation of Zi given the score. (We focus on the condi-
tional expectation of a random covariate for illustration purposes only, but the idea applies more
generally.)
This motivates a data-driven method to choose W. We define a generic null hypothesis H0
stating that the treatment is unrelated to Zi (or that Zi is “balanced” between the groups). This
hypothesis could be the Fisherian hypothesis HF
0 or the large sample hypothesis H0. The procedure
starts with the smallest possible window—W1 in Figure 2.4—and tests H0. Since there is no treat-
ment effect inside W1, H0 will fail to be rejected. A larger window W2 is selected, and the null
23

<!-- p.26 -->
2
LOCAL RANDOMIZATION RD APPROACH
hypothesis is tested again inside W2. The procedure keeps increasing the length of the window and
re-testing H0 in each larger window until a window is reached where H0 is rejected at the chosen
significance level α⋆∈(0, 1). In the figure, assuming the test has perfect power, H0 will not be
rejected in W0, nor will it be rejected in W2 or W1. The chosen window is the largest window such
that H0 fails to be rejected inside that window and in all windows contained in it.1
E[Z|X=x]
W6
W5
W4
W3
W0
W2
W1
H0 is true
H0 is false
H0 is false
c−w6
c−w5
c−w4
c−w3
c−w0
c−w1
c
c + w1
c + w0
c + w3
c + w4
c + w5
c + w6
Score (x)
Covariate
Figure 2.4: Window Selector Based on Covariate Balance
The practical implementation of the procedure requires several choices:
• Null hypothesis. Since the procedure will typically involve some windows with very few ob-
servations and point estimation is not the goal, we recommend using the Fisherian methods
for the sharp null hypothesis, HF
0 : Zi(1) = Zi(0) for all i.
• Relevant covariates. The covariates employed should be related to both the outcome and the
treatment assignment. If multiple covariates are chosen, the procedure can be applied using
either the p-value of an omnibus test statistic, or by testing H0 for each covariate separately
and using the minimum p-value across all covariates.
• Test statistic. Typical choices of the statistic used to test H0 include the difference-in-means,
the Kolmogorov-Smirnov statistic, and the Wilcoxon rank-sum statistic.
1It is possible to imagine a covariate that is related with the potential outcomes outside of W in such a way that
the relationship above c + w is identical to the relationship below c −w, and the hypothesis of balance fails to be
rejected. This does not invalidate the method. For practical purposes, a covariate that behaves in this way is not
a confounder, and would correctly lead to a choice of window equal to the entire support of the score. We thank a
reviewer for this observation.
24

<!-- p.27 -->
2
LOCAL RANDOMIZATION RD APPROACH
• Randomization mechanism. If Fisherian inference is used, typical choices of randomization
mechanisms are complete randomization and Bernoulli assignment. Large sample methods
do not require the full specification of the assignment mechanism, but do require general
assumptions about the type of assignment such as no stratification.
• Minimum number of observations in the smallest window. If the smallest window where H0 is
tested is too small, it will contain too few observations and the power to reject the null hypoth-
esis when it is false will be too low. The smallest window should contain a minimum number
of observations to ensure acceptable power; we recommend at least roughly ten observations
on either side of the cutoff.
• Level α⋆. Because the main concern is failing to reject a false H0, the threshold significance
level that determines when H0 is rejected should be higher than the usual 0.05. When we test
H0 at a higher level, we tolerate a higher probability of Type I error and a lower probability
of concluding that the covariate is unrelated to the treatment assignment when in fact it is.
We recommend setting α⋆≥0.15 if possible, and ideally no smaller than 0.10.
We use this procedure to select a window in the U.S. Senate application using the predetermined
covariates described above. We use the function rdwinselect, which is part of the rdlocrand
library. The main arguments are the score variable X, the matrix of predetermined covariates,
and the sequence of nested windows. By default, rdwinselect starts with the smallest symmetric
window that has at least 10 observations on either side of the cutoff. To control the sequence of
windows where we test H0, we set the option wobs=2, which uses a sequence of symmetric windows
where the number of observations in each step increases by at least two observations on either side
of the cutoff.
R Snippet 2.5
> Z <- data[, 4:11]
> out <- rdwinselect(X, Z, seed = 50, wobs = 2)
Mass points detected in running variable
Window
p-value
Var. name
Bin.test
Obs<c
Obs>=c
================================================================================
-0.5287
0.5287
0.186
demvoteshlag2
0.327
10
16
-0.5907
0.5907
0.404
dopen
0.362
12
18
-0.6934
0.6934
0.464
dopen
0.311
14
21
-0.7652
0.7652
0.241
dopen
0.154
15
25
-0.9694
0.9694
0.076
dopen
0.135
17
28
-1.0800
1.0800
0.034
dopen
0.119
19
31
-1.1834
1.1834
0.097
dopen
0.134
21
33
-1.2960
1.2960
0.115
dopen
0.245
25
35
-1.3289
1.3289
0.225
dmidterm
0.382
28
36
-1.4174
1.4174
0.126
dmidterm
0.396
30
38
================================================================================
Recommended window is [-0.7652;0.7652] with 40 observations (15 below, 25 above).
25

<!-- p.28 -->
2
LOCAL RANDOMIZATION RD APPROACH
The default method of inference is Fisherian, though this can be changed with the approximate
option. Our results use the difference-in-means as the test statistic, but this can be changed with
the statistic option; the available options are the Kolmogorov-Smirnov statistic (ksmirnov),
the Wilcoxon-Mann-Whitney studentized statistic (ranksum), and Hotelling’s T-squared statistic
(hotelling).
For every window, the p-value column reports the minimum of all the p-values associated
with the tests of the null hypothesis performed for each covariate (pmin). The column Var. name
reports the covariate associated with the minimum p-value—that is, the covariate Zk such that
pk = pmin. The Bin. test column uses a Binomial test to calculate the probability of observing
NW,+ successes out of NW trials; we postpone the discussion of this test until the upcoming section
on falsification.
The output indicates that the p-values are above 0.15 in all windows between the minimum
window [−0.5287, 0.5287] and the window [−0.7652, 0.7652]. In the window immediately after
[−0.7652, 0.7652], the p-value drops to 0.076, considerably below the suggested 0.15 threshold.
The chosen data-driven window is, therefore, W0 = [−0.7652, 0.7652]. After this window, the p-
values start decreasing, albeit initially this decrease is not monotonic. By default, rdwinselect
only shows the first 20 windows, but this number can be increased with the option nwindows. We
can also set the option plot=TRUE to create a plot of the minimum p-values associated with the
length of each window considered; we show the plot in Figure 2.5 for the first 200 windows.
Figure 2.5 shows that the minimum p-value decreases sharply with window length, staying below
0.10 for all windows approximately larger than [−2.5, 2.5]. Although the p-values increase above 0.10
for some windows between [−1, 1] and [−2.5, 2.5], they decrease sharply once windows larger than
[−3, 3] are considered. The pattern in this plot is common in most applications: a strong negative
relationship between p-values and window length, with high p-values for the smallest windows that
decrease rapidly (albeit not necessarily monotonically) and stay at zero once the window length is
large enough. Although in this example the absolute value of the running variable ranges from 0
to 100, the p-values become approximately zero for windows larger than [−3, 3]. This shows that
there are sharp differences between states where the Democratic party wins and states where the
Democratic party loses even for elections decided by moderate margins. For this reason, the window
selector chose [−0.7652, 0.7652], suggesting that the local randomization assumptions, if they hold
at all, hold in a very small window near the cutoff.
To assess the sensitivity of the window selector, we can call rdwinselect with wstep=0.1. This
option starts at the minimum window and increases the length by 0.1. The suggested window in this
case is [−0.8287, 0.8287], very similar to the [−0.7652, 0.7652] window chosen above with wobs=2.
We omit the output to conserve space.
We can now use rdrandinf to perform a local randomization analysis in the chosen window,
using the options wl and wr to input, respectively, the lower and upper limits of the window.
We also use the option d = 7.414 to calculate the power of a large sample test to reject the null
26

<!-- p.29 -->
2
LOCAL RANDOMIZATION RD APPROACH
0
10
20
30
0.0
0.1
0.2
0.3
0.4
wlist_right
Pvals
Figure 2.5: P-value for Different Windows—U.S. Senate data
hypothesis of a zero average treatment effect when the true average difference is 7.414, which is the
continuity-based point estimate shown in R Snippet 2.1.
R Snippet 2.6
> ci_vec <- c(0.05, seq(from = -20, to = 20, by = 0.1))
> out <- rdrandinf(Y, X, wl = -0.7652, wr = 0.7652, seed = 50,
ci = ci_vec, d = 7.414)
================================================================================
Finite sample
Large sample
------------------
-----------------------------
Statistic
T
P>|T|
P>|T|
Power vs d =
7.414
================================================================================
Diff. in means
10.203
0.000
0.000
0.872
================================================================================
95% confidence interval: [5,15.3]
The difference-in-means in W0 = [−0.7652, 0.7652] is 10.203, larger than the continuity-based
local linear point estimate of 7.414 but leading to the same conclusion of a positive advantage. Both
the large sample and Fisherian approaches reject the null hypothesis of, respectively, no average
treatment effect and no treatment effect for any unit. As shown in the last column, the large sample
power to detect a difference of around 7 percentage points is high, at 87.2%. In accordance with
these results, the Fisherian 95% confidence interval under a constant treatment effect model is
27
