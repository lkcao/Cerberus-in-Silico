# The Fuzzy RD Design (part 2/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 46-55. Cite as [RDExt/007_the_fuzzy_rd_design_part_2_3.md p.N].

<!-- p.46 -->
3
THE FUZZY RD DESIGN
contain an error because the approximation is not exact. This error of approximation (also known as
bias) is controlled by the bandwidth and affects the large sample distribution of the test statistics of
interest. For this reason, it is recommended to employ robust bias-correction methods for inference
when local polynomial methods are used for RD analysis, particularly when the bandwidth is chosen
to be mean-squared-error optimal, as is common (and recommended) in practice. Analogously to
the Sharp RD case, the resulting bias-corrected robust confidence interval is not centered around
ˆτFRD, but rather around ˆτFRD minus its estimated bias. All conceptual issues are the same as those
discussed in Foundations for the case of Sharp RD (Sections 4.2 and 4.3). Similarly, covariate
adjustment for the ITT parameters follows directly the procedures discussed in Foundations and
Section 2, depending on the framework adopted. As discussed in Cattaneo, Keele, and Titiunik
(2023a), covariate adjustment can be used for efficiency gains without altering the parameter of
interest, but not to “fix” RD designs where predetermined covariates are imbalanced at or near the
cutoff.
The main points of our discussion so far can be summarized as follows:
• In the Fuzzy RD design, some units fail to comply with the treatment they are assigned,
which introduces a distinction between the treatment assignment and the treatment received.
Researchers must decide whether they are interested in the effect of the treatment assignment,
the effect of the treatment received, or both.
• When interest is on the effect of the treatment assignment, estimation and inference proceed
analogously to the Sharp RD case. The effect of the treatment assignment (Ti) on both the
outcome (Yi) and the treatment received (Di) can be studied in a straightforward manner
using Sharp RD methods where Ti is seen as the treatment of interest and the outcomes are Yi
and Di. The local randomization and continuity assumptions required are the same as those
discussed in Section 2 and Foundations, respectively, with appropriate extensions. These are
called the intention-to-treat effects and capture the effect of assigning the treatment, not the
effect of receiving the treatment.
• When interest is on the effect of the treatment received, it is common to focus on the Fuzzy
RD parameter, which is the ratio (at or near the cutoff) of the difference in average outcomes
and the difference in the probability of receiving treatment between units above and below
the cutoff. Under appropriate assumptions, this is equal to the effect of the treatment received
for all or a subset of units near or at the cutoff. For example, under monotonicity, it is equal
to the effect of the treatment received near the cutoff for compliers; under local independence,
it is equal to the effect of the treatment received for all units near the cutoff. Moreover, under
appropriate assumptions, the Fuzzy RD parameter can be interpreted as the ratio (at or near
the cutoff) of the ITT effect of the treatment assignment on the outcome and the ITT effect
of the treatment assignment on the treatment received.
44

<!-- p.47 -->
3
THE FUZZY RD DESIGN
3.2.3
Bandwidth and Window Selection
In the continuity-based framework, the bandwidth selection for estimation of the ITT parameters
proceeds exactly as explained in Foundations (Section 4.2.2). The bandwidth for τFRD, however,
requires further consideration. Because this parameter is a ratio, the question arises of whether
researchers should use a different bandwidth for the denominator and numerator, or the same
bandwidth for both. If the focus is on ITT effects, the numerator and denominator parameters will
be of independent interest; in this case, the researcher should estimate these parameters separately,
selecting a separate optimal bandwidth for each. But if the researcher is also (or only) interested in
τFRD, using different bandwidths for the numerator and denominator has the disadvantage that the
estimators will be constructed based on a different set of observations (naturally, one group will be
a subset of the other).
Thus, when interest is on the ratio parameter τFRD, it is sensible to use the same bandwidth
to estimate both the numerator and the denominator. This adds transparency to the analysis,
as researchers can clearly explain which observations are included in the calculations. This is the
approach adopted by rdrobust, where the default is to choose a single mean-squared-error (MSE)
optimal bandwidth by minimizing the MSE of a linear approximation of the ratio estimator ˆτFRD;
the single MSE objective function leads to a single bandwidth for estimation of the Fuzzy RD
parameter, avoiding different bandwidths for numerator and denominator.
This issue does not arise in the local randomization framework, because the local randomization
assumptions are invoked in a single window that applies to all outcomes. The window selection
should be implemented by assessing whether pre-determined covariates are balanced in nested
windows around the cutoff, exactly as discussed in Section 2 for the Sharp RD case. In other words,
window selection in the Fuzzy RD design is unchanged.
3.2.4
Weak Assignment
Because the Fuzzy RD parameter is the ratio of two parameters, it will be undefined if the de-
nominator is zero. Thus, the study of this parameter requires the additional assumption that the
denominator is non-zero. This assumption is equivalent to the notion of “relevant instrument” in
the IV literature and can be studied empirically with a test of the null hypothesis that τD or θD
are zero, which should be the first step in the analysis of any Fuzzy RD design. If the p-value
associated with this hypothesis is smaller than conventional thresholds, the evidence allows us to
conclude that the effect is non-zero.
However, the assumption of a non-zero first-stage effect is not enough. When the RD rule has a
non-zero but very small effect on the probability of receiving the treatment, the standard Gaussian
approximations to the distributions of the RD test statistics (i.e., those based on difference-in-means
in W or limits of local polynomial estimators at the cutoff) are not reliable, and statistical inferences
based on those approximations will be invalid. In the IV literature, this is a well-understood problem
45

<!-- p.48 -->
3
THE FUZZY RD DESIGN
known as weak instruments or, more generally, weak identification, which may persist even if the
number of observations is very large.
Following standard results, it is possible to construct inference procedures that are robust
to the weak instrument problem. For example, in the context of local randomization methods,
Fisherian inference methods continue to be valid in the sense that randomization-based tests of
the sharp null hypothesis are valid even if the treatment assignment is a weak instrument for the
treatment received. Furthermore, all standard super-population approaches based on large sample
approximations under weak-IV asymptotics can be deployed for units with scores within W. Similar
approaches can be implemented within the continuity-based framework based on local polynomial
methods. The applicability of these results is often limited, however, because confidence intervals for
the Fuzzy RD treatment effects often become long and practically uninformative when compliance
with the treatment assignment is very weak.
Although the IV literature has developed methods to obtain valid inferences in the presence of
weak instruments and some of those methods can be extended to the RD context, our practical
recommendation is for researchers to avoid Fuzzy RD designs where the RD treatment assignment
has a weak and small effect on the treatment received. A weak effect implies that the RD assignment
rule failed to induce a large change in the probability of taking the treatment. When this occurs,
any attempt to learn about the effects of the treatment received on the outcome will be severely
limited. Our recommendation is, therefore, to always investigate the first stage effect (τD or θD)
first, and only proceed with the analysis of the ratio parameter if the estimated first stage is strong.
Analogously to IV settings, strength can be measured empirically by the size of the F-statistic in
the first-stage regression. The rule of thumb in the IV literature is to conclude that an instrument
is weak if the F-statistic is less than 10; in the RD context, this threshold is likely to be too low,
and recommendations are a minimum F-statistic of 20 or more. If the first-stage effect is weak,
researchers should report only ITT effects and interpret these parameters carefully in light of the
very weak relationship between treatment assignment and treatment received. An analysis that
reveals a weak first-stage effect, however, can be very valuable, as it will likely offer important
lessons about the design of the program and the strategic compliance decisions of individuals near
the cutoff. In fact, in this case, the ITT effect can be a useful test of the exclusion restriction.
3.2.5
Validation and Falsification
As our discussion has emphasized, the methods of analysis for Fuzzy RD designs largely resemble
those of Sharp RD designs, either exactly (in the case of ITT parameters) or conceptually (in the
case of Fuzzy parameters). Nonetheless, the presence of non-compliance leads to some specific issues
that may be important for implementation. The strategies for validation and falsification in the
Fuzzy RD design are largely the same as those discussed in Foundations (Section 5) and in Section
2 for the Sharp RD design: density test, treatment effects on covariates and placebo outcomes,
artificial cutoffs, and sensitivity to the local neighborhood. In order to avoid repetition, we only
46

<!-- p.49 -->
3
THE FUZZY RD DESIGN
focus on the modifications that are required to accommodate imperfect compliance.
For implementation of the density test and estimation of effects on predetermined covariates
and placebo outcomes, researchers should focus on the intention-to-treat effects. Because the goal
of these falsification analyses is to assess whether the observations just above the cutoff are similar
to the observations just below the cutoff, the effects of interest are those of Ti (the treatment
assignment) on the covariates and placebo outcomes. Similarly, because the goal of the density
test is to assess whether the number of observations above the cutoff is similar to the number
of observations below the cutoff, the relevant density test is one that compares the number of
observations with Ti = 1 and Ti = 0 near the cutoff, not those with Di = 1 and Di = 0.
3.3
Fuzzy RD in Practice
We illustrate how to analyze a Fuzzy RD design using the SPP application introduced in Section
3.1. We first implement a continuity-based analysis based on local polynomial methods. Since we
illustrated Sharp RD methods in Foundations, we omit details except when they pertain to issues
that arise specifically due to non-compliance. We then illustrate the use of local randomization
methods.
We start by investigating the ITT (sharp) RD effects of assigning SPP eligibility. The first
step is to analyze the first-stage relationship between the eligibility to receive SPP funding (T)
and the actual receipt of SPP funds (D). Figure 3.2 shows the corresponding RD plot with default
choices, as discussed in Foundations. The figure shows that this application has one-sided non-
compliance: no student whose SISBEN score is below the cutoff receives SPP funding, but some
of the students whose scores are above the cutoff fail to receive funding despite being eligible. The
estimated probability of receiving the treatment of SPP funding thus jumps from zero to around
0.60 at the cutoff.
47

<!-- p.50 -->
3
THE FUZZY RD DESIGN
0.00
0.25
0.50
0.75
1.00
−25
0
25
50
Distance to SISBEN cutoff
SPP recipient
Figure 3.2: RD Plot: First Stage—SPP data
A formal continuity-based analysis of the first stage can be conducted with local polynomial
methods. Using the command rdrobust, we first choose a MSE-optimal bandwidth and then fit two
linear polynomials of Yi on Xi within this bandwidth, separately for observations above and below
the cutoff. The RD effect is the difference between the estimated intercepts in both regressions,
and we build confidence intervals using robust bias-corrected inference—for details, see Section 3 in
Foundations. Because compliance is one-sided and all students with SISBEN score below the cutoff
fail to receive SPP funding, there is no need to fit a polynomial with observations below the cutoff:
all those observations have Di = 0 and thus the intercept is zero. It follows that there is no need to
select a bandwidth below the cutoff either; in fact, the bandwidth selector is undefined when the
observations are constant.
We use rdrobust to estimate the first-stage relationship between SPP eligibility and the actual
receipt of funding.
R Snippet 3.1
> out <- rdrobust(D, X1)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.625
0.012
51.592
0.000
[0.601 , 0.649]
Robust
-
-
43.115
0.000
[0.595 , 0.652]
=============================================================================
The lack of variability below the cutoff leads rdrobust to behave as follows: (i) it prints a warn-
ing (not shown) stating that there is not enough variability in the data, (ii) it sets the bandwidth
48

<!-- p.51 -->
3
THE FUZZY RD DESIGN
below the cutoff equal to the smallest value of the score, and (iii) it implements the bandwidth
selector above the cutoff as usual. Although the output shows that 18.511 is the bandwidth on both
sides, this value corresponds to the MSE-optimal bandwidth above the cutoff. Re-running the com-
mand allowing for different bandwidths above and below the cutoff (option rdbwselect=msetwo)
reports the bandwidth below the cutoff to be 43.480, which is the minimum value of the SPP score
in the data.
The output shows that the first-stage effect is 0.625, consistent with the jump observed in Figure
3.2. The effect is highly statistically significant, with a tight 95% robust confidence interval between
0.595 and 0.652. This is evidence of a very strong effect of eligibility on receiving SPP funding,
showing that approximately 62% of those who are barely eligible to receive SPP funding do in fact
receive it, compared with 0% of those who are barely ineligible—an infinite change!
We continue with the analysis of the ITT effect of SPP eligibility on the outcome of interest,
attending an HEI immediately after becoming eligible (Y). The RD plot of this effect is shown in
Figure 3.3, and we conduct formal estimation and inference with rdrobust.
R Snippet 3.2
> out <- rdrobust(Y, X1)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.269
0.023
11.709
0.000
[0.224 , 0.314]
Robust
-
-
10.047
0.000
[0.221 , 0.328]
=============================================================================
The plot and the formal analysis both show a large effect at the cutoff: students whose SISBEN
scores are barely above the cutoff and are thus barely eligible to receive SPP funding are about 27
percentage points more likely to enroll in a HEI, jumping from near 50% enrollment just below the
cutoff to about 77% just above the cutoff.
In order to point-estimate the fuzzy RD parameter, τFRD, we could simply take the ratio between
the two ITT effects estimated above, 0.269/0.625 = 0.4304. If we follow this approach, each effect
is estimated using a different bandwidth, chosen to be MSE-optimal for each individual effect. The
difference in bandwidths is considerable, 18.511 for the denominator versus 9.041 for the numerator,
implying that many more observations are used to estimate the denominator than the numerator.
Although this poses no problems theoretically, applied researchers may prefer to use the same
observations to estimate both quantities; this can be achieved with the fuzzy option.
49

<!-- p.52 -->
3
THE FUZZY RD DESIGN
0.00
0.25
0.50
0.75
1.00
−25
0
25
50
Distance to SISBEN cutoff
Enrollment in any HEI
Figure 3.3: RD Plot: Intention-to-treat (p = 3)—SPP data
R Snippet 3.3
> out <- rdrobust(Y, X1, fuzzy = D)
> summary(out)
First-stage estimates.
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.619
0.017
35.857
0.000
[0.585 , 0.653]
Robust
-
-
29.885
0.000
[0.575 , 0.656]
=============================================================================
Treatment effect estimates.
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.434
0.034
12.773
0.000
[0.368 , 0.501]
Robust
-
-
11.026
0.000
[0.366 , 0.524]
=============================================================================
When the fuzzy option is specified, rdrobust first computes a single optimal bandwidth and
then uses this bandwidth to estimate the denominator, the numerator, and the ratio. When non-
compliance is one-sided as in our SPP example, rdrobust uses the optimal bandwidth for estimation
of the Sharp ITT effect τY. When compliance is imperfect on both sides of the cutoff, it chooses
a bandwidth that is optimal for point-estimation of the linearized ratio τY/τD. In both cases, the
result is a single optimal bandwidth that is used to estimate all effects. An additional advantage
of using the fuzzy option is that it reports robust bias-corrected confidence intervals for the fuzzy
RD effect τY/τD.
50

<!-- p.53 -->
3
THE FUZZY RD DESIGN
The estimated fuzzy RD effect using the fuzzy option is 0.434, very similar to the ratio of
0.430 obtained above using different bandwidths (the difference occurs because the first-stage point
estimate changes from 0.625 within the 18.511 bandwidth to 0.619 within the 9.041 bandwidth).
As discussed before, the interpretation of this parameter depends on the assumptions invoked.
Under appropriate continuity and monotonicity conditions, it is showing that receiving SPP funding
resulted in an increase at the cutoff of roughly 43 percentage points in the probability of enrolling
in a HEI for the subset of students who are compliers.
We now present the analysis based on local randomization methods. The first step is to se-
lect the local randomization window W using the four covariates presented above: icfes female,
icfes age, icfes urm, icfes stratum, icfes privatehs, and icfes famsize.
R Snippet 3.4
> Z <- data[, c("icfes_female", "icfes_age", "icfes_urm", "icfes_stratum", "icfes_famsize")]
> out <- rdwinselect(X1, Z)
================================================================================
Window
p-value
Var. name
Bin.test
Obs<c
Obs>=c
================================================================================
-0.0400
0.0400
0.213
icfes_stratum
0.720
14
17
-0.0700
0.0700
0.442
icfes_urm
0.471
21
27
-0.0700
0.0700
0.364
icfes_stratum
0.526
28
34
-0.1000
0.1000
0.322
icfes_stratum
1.000
44
43
-0.1200
0.1200
0.354
icfes_stratum
1.000
52
51
-0.1300
0.1300
0.204
icfes_female
0.582
63
56
-0.1400
0.1400
0.111
icfes_female
0.386
72
61
-0.1800
0.1800
0.611
icfes_famsize
0.630
81
74
-0.2100
0.2100
0.369
icfes_female
0.554
96
87
-0.2400
0.2400
0.275
icfes_female
0.259
109
92
================================================================================
Recommended window is [-0.13;0.13] with 119 observations (63 below, 56 above).
The minimum p-value is above 0.200 in the first six windows, dropping to 0.111 in the seventh
window. The chosen window is therefore [−0.13, 0.13], which has a total of 63 control and 56 treated
observations. Once the window is selected, we use rdrandinf to estimate the first-stage parameter,
to assess whether the RD eligibility rule (T) did in fact have the effect of changing the probability
of receiving SPP funding (D) for students with scores within this window. We perform this analysis
by selecting (D) as the outcome of interest in our call to rdrandinf.
51

<!-- p.54 -->
3
THE FUZZY RD DESIGN
R Snippet 3.5
> out <- rdrandinf(D, X1, wl = -0.13000107, wr = 0.13000107)
Cutoff c =
0.000
Left of c
Right of c
Number of obs
7709
15423
Eff. number of obs
63
56
Mean of outcome
0.000
0.571
S.d. of outcome
0.000
0.499
Window
-0.130
0.130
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
0.000
================================================================================
Diff. in means
0.571
0.000
0.000
0.050
================================================================================
Consistent with the continuity-based analysis, the output shows a very strong first stage: within
the window, 57.1% of students above the cutoff received SPP, and no students below the cutoff
received it (from Mean of outcome row). This leads to a difference-in-means of 57.1%, as shown
in the main output row, an extremely large effect that is statistically different from zero according
to both Fisherian and large sample tests. Using both continuity-based and local randomization
methods, the evidence is clear that SPP eligibility induces a large take-up of the program near the
cutoff. The local randomization first-stage point estimate is very similar to the value of 0.625 that
we estimated above using continuity-based methods. This similarity shows that the first-stage effect
in this application is remarkably robust, as the conclusions from the empirical analysis are similar
whether we use continuity-based methods with approximately 8, 000 observations in a bandwidth
of ±18.5 or local randomization methods with just 130 observations in a ±0.13 window.
We continue by considering the ITT effect of being eligible to receive SPP (Ti) on our outcome
of interest, HEI enrollment. We estimate it inside the chosen window using rdrandinf, this time
using Y as the outcome of interest.
R Snippet 3.6
> out <- rdrandinf(Y, X1, wl = -0.13000107, wr = 0.13000107)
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
0.252
================================================================================
Diff. in means
0.171
0.064
0.056
0.804
================================================================================
The results estimate the effect of being barely eligible to receive SPP on HEI enollment within
[−0.13, 0.13], the ITT parameter θITT. This effect is estimated to be 0.171, with a Fisherian p-value
52

<!-- p.55 -->
3
THE FUZZY RD DESIGN
of 0.064 and a large sample p-value of 0.056. This estimated effect is lower than the 0.269 effect
estimated with continuity-based methods, and the p-values are larger. The increase in p-values
is expected, as the number of effective observations decreases from over 8, 000 to just 130. The
decrease in the point estimate is considerable. Nevertheless, the overall conclusion is the same:
becoming just eligible to receive SPP funding increases enrollment in HEI.
In order to study the ratio parameter θFRD, we call rdrandinf using the option fuzzy = c(D,
"tsls"), where the first argument (D) is the indicator for treatment received and the second
argument requests the two-stage least-squares (TSLS) statistic—the estimate of the ratio θY/θD.
R Snippet 3.7
> out <- rdrandinf(Y, X1, wl = -0.13000107, wr = 0.13000107, fuzzy = c(D, "tsls"))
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
0.252
================================================================================
TSLS
0.299
NA
0.038
0.416
================================================================================
When the tsls option is chosen, available inference results are only based on large sample
approximations, and the finite sample p-value is not returned. The column labeled T reports the
test statistic, which is 0.299. This number is the ratio between the two ITT effects reported above:
the effect of SPP eligibility on HEI enrollment (θY), 0.171, over the effect of SPP eligibility on SPP
funding (θD), 0.571. The effect is estimated to be 0.299 with p-value 0.038. This point estimate
is smaller than the continuity-based estimate of 0.434, a difference mostly due to the smaller θY
estimate (0.171 versus 0.269).
We now briefly illustrate falsification in local randomization and continuity frameworks. As
discussed above, in a Fuzzy RD design, the main falsification analyses should be implemented
based on the treatment assignment and not on the treatment received; in other words, falsification
should follow the same procedures as in the Sharp RD design.
For the density tests, we use the rddensity command, which tests the (continuity-based) hy-
pothesis that the densities of assigned-to-treatment (T = 1) and assigned-to-control (T = 0) obser-
vations are the same at the cutoff. This command now also reports results from a binomial test in
several windows around the cutoff, which allows researchers to easily implement the density test in
a local randomization framework.
R Snippet 3.8
> out <- rddensity(X1, binoW = 0.13000107, binoNW = 1)
The results (not shown) indicate that, in both frameworks, the null hypothesis fails to be rejected
(with p-values of 0.4243 and 0.5825) and there is therefore no evidence of ‘sorting’ around the cutoff
based on this measure.
53
