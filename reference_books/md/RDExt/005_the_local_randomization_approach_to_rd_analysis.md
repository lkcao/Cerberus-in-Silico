# The Local Randomization Approach to RD Analysis (part 3/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 30-36. Cite as [RDExt/005_the_local_randomization_approach_to_rd_analysis.md p.N].

<!-- p.30 -->
2
LOCAL RANDOMIZATION RD APPROACH
[5, 15.3], showing positive effects of Democratic victory on future vote share. To calculate these
confidence intervals, we use the option ci to pass a grid of treatment effect values, each of which
is used as a null hypothesis in a Fisherian test to collect all hypotheses that fail to be rejected.
The procedure of first choosing the window using rdwinselect and then estimating outcome
effects using rdrandinf has the advantage of separating the window selection step from the effect
estimation step. Because rdwinselect will never show outcome results, following the analysis in
this order will reduce the possibility of choosing the window where the outcome results are in the
“expected” direction. In other words, choosing the window without looking at the outcome results
minimizes pre-testing and specification-searching issues.
2.3
Validation and Falsification Analysis
In Foundations, we discussed the importance of conducting falsification tests to provide evidence
in support of the RD assumptions. Falsification and validation analyses are as important in the
local randomization framework as they are in the continuity-based framework; the difference lies
in their implementation. Instead of providing empirical evidence in favor of continuity assumptions
as in the continuity-based approach, the main goal in a local randomization approach is to provide
evidence consistent with the local randomization assumptions.
We now discuss four types of empirical falsification tests for a local randomization RD design,
all of which were discussed in Foundations in the context of the continuity-based approach: (i) tests
of a null treatment effect on pre-treatment covariates or placebo outcomes, (ii) tests to assess the
density of the score around the cutoff, (iii) treatment effect estimation at artificial cutoff values,
and (iv) sensitivity to neighborhood choices.
2.3.1
Predetermined Covariates and Placebo Outcomes
This crucial falsification test focuses on two types of variables: predetermined covariates—variables
that are set and measured before the treatment is assigned, and placebo outcomes—variables that
are determined after the treatment is assigned but are known to be unaffected by the treatment for
scientific reasons. The idea is that, in a valid RD design, there should be no systematic differences
between treated and control groups at or near the cutoff in terms of both placebo outcomes and
predetermined covariates, because these variables could not have been affected by the treatment.
For implementation, the researcher conducts a test of the hypothesis that the treatment effect is
zero for each predetermined covariate and placebo outcome. If the treatment does have an effect
on these variables, the plausibility of the RD assumptions is called into question.
An important principle behind this type of falsification analysis is that all predetermined co-
variates and placebo outcomes should be analyzed in the same way as the outcome of interest.
In the local randomization approach, this means that the null hypothesis of no treatment effect
28

<!-- p.31 -->
2
LOCAL RANDOMIZATION RD APPROACH
should be tested within the window where the assumption of local randomization is assumed to
hold, using the same inference procedures and the same treatment assignment mechanism and test
statistic used for the analysis of the outcome. Since the local randomization assumptions are as-
sumed to hold in W = W0, all covariates and placebo outcomes should be analyzed within this
window. This illustrates a fundamental difference between the approaches: in the continuity-based
approach, estimation and inference requires approximating unknown regression functions, which re-
quires estimating different bandwidths for each covariate or placebo variable analyzed; in contrast,
in the local randomization approach, all analyses occur within the same window.
In order to test if the predetermined covariates are balanced within our chosen window W0 =
[−0.7652, 0.7652], we employ Fisherian methods with a difference-in-means statistic, the same statis-
tic we used for the outcome. Under the local randomization assumptions, we expect the difference-
in-means between treated and control groups for each covariate to be indistinguishable from zero
within W0. Naturally, we already know that the covariates used to choose the window are balanced
in W0. In this sense, the window selector procedure is itself a validation procedure. We note, how-
ever, that it is possible (and indeed common) for researchers to choose the window based on a given
set of covariates, and then assess balance on a different set.
In order to test this formally, we use the rdrandinf function, using each covariate as the outcome
of interest. Table 2.2 contains the results. We cannot conclude that the control and treatment means
are different for any covariate since all p-values are greater than or equal to 0.24. For example,
when we study presdemvoteshlag1, we see that the difference-in-means statistic is relatively small
(46.415−44.463 = 1.952), and the finite sample p-value is large (0.461), showing that this covariate
is balanced inside the chosen window. The number of observations is fixed in all cases (the small
changes are due to missing values for particular covariates) because the window is set to the same
W0 for all covariates.
Variable
Mean of
Mean of
Diff-in-Means
Fisherian
Number of
Controls
Treated
Statistic
p-value
Observations
Democratic presidential vote share at t-1
44.46
46.42
1.95
0.46
41
Democratic vote share at t-1
48.41
52.48
4.07
0.37
40
Democratic vote share at t-2
49.14
50.53
1.39
0.58
40
=1 if Democratic won at t-1
0.47
0.64
0.17
0.47
40
=1 if Democratic won at t-2
0.47
0.52
0.05
0.95
40
=1 if midterm election at t
0.56
0.56
0.00
1.00
41
=1 if presidential election at t
0.50
0.40
−0.10
0.77
41
=1 if open seat
0.38
0.16
−0.22
0.24
41
Table 2.2: Local Randomization Analysis for Covariates—U.S. Senate data
29

<!-- p.32 -->
2
LOCAL RANDOMIZATION RD APPROACH
2.3.2
Density of Running Variable
Another important falsification test analyzes whether the number of observations just above the
cutoff is roughly similar to the number of observations just below the cutoff—the so-called density
test. The idea is that, if units lack the ability to control precisely the value of the score they receive,
they should be just as likely to receive a score value just above the cutoff as they are to receive a
score value just below it. In a local randomization approach, it is implemented by testing the null
hypothesis that, within the window W where the treatment is assumed to be randomly assigned,
the number of treated and control observations is consistent with whatever assignment mechanism
is assumed inside W.
For example, assuming a simple “coin flip” or Bernoulli trial with probability of success q, we
would expect the control sample size, NW,−, and treatment sample size, NW,+, within W to be
compatible with the numbers generated by these NW,−+NW,+ = NW Bernoulli trials. In this case,
the number of treated units in W follows a binomial distribution, and the null hypothesis of the
test is that the probability of success in the NW Bernoulli experiments is q. As discussed, the true
probability of treatment is unknown. In practice, researchers can choose q = 1/2 (a choice that can
be justified from a large sample perspective when the score is continuous).
The binomial test is implemented in all common statistical software and is also part of the
rdlocrand package via the rdwinselect command. Using the Senate data, we can implement this
falsification test in our selected window W0 = [−0.7652, 0.7652], where there are 16 control obser-
vations and 25 treated observations. The p-value of a binomial test that uses a success probability
equal to 1/2 is 0.211, so we find no evidence against the null hypothesis: the difference in the
number of treated and control observations is generally consistent with what would be expected if
states were assigned to a Democratic win or loss by the flip of an unbiased coin inside the window.
2.3.3
Placebo Cutoffs
This falsification test chooses one or more artificial cutoff values at which the probability of treat-
ment assignment does not change, and analyzes the outcome of interest at these cutoffs using the
same methods used to conduct the analysis at the actual cutoff. The expectation is that no effect
should be found at any of the artificial cutoffs. To avoid contamination from the actual treatment
effect, only treated observations are included for artificial cutoffs above the actual cutoff, and only
control observations are included for cutoffs below the actual cutoff.
In the local-randomization approach, one possible implementation is to choose several artificial
cutoff values, and then conduct an analysis of the outcome using a symmetric window of the same
length as the original window W0 around each of the cutoffs. Another possibility is to choose a
symmetric window around the artificial cutoff with at least the same number of observations as
the window chosen for the main analysis. Since our chosen window in the U.S. Senate application
is W0 = [−0.7652, 0.7652], we consider windows of length ±0.7652 around each artificial cutoff.
30

<!-- p.33 -->
2
LOCAL RANDOMIZATION RD APPROACH
For example, for the cutoff c = 1, we analyze the outcome in the window [0.235, 1.765] (only using
treated observations). We perform a similar analysis for the artificial cutoff c = −1 with a window
given by the cutoff −1 ± 0.7652, this time only using control observations.
We summarize the results in Table 2.3, where we see that the point estimate of roughly 10
percentage points that we saw around the real cutoff is dramatically reduced to 2.30 and −0.33 at
the artificial cutoffs, with very large Fisherian p-values. Reassuringly, in contrast to the true cutoff,
there is no evidence of a treatment effect at the artificial cutoffs.
Cutoff
Mean of
Mean of
Diff-in-Means
Fisherian
Number of
Controls
Treated
Statistic
p-value
Observations
Cutoff at -1
42.17
41.84
−0.33
0.93
42
Cutoff at 1
50.65
52.94
2.30
0.35
37
Table 2.3: Local Randomization Analysis for Placebo Cutoffs—U.S. Senate data
2.3.4
Sensitivity to Window Choice
Just like in a continuity-based approach researchers are interested in the sensitivity of the results
to the bandwidth choice, in a local randomization approach we are often interested in sensitivity
to the window choice. To assess this sensitivity, researchers can consider different windows and
repeat the randomization-based analysis for the outcome of interest as conducted in the original
window—that is, using the same test-statistic, same randomization mechanism, etc.
This analysis should be implemented carefully, however. If W0 was chosen based on covariate
balance as we recommend, results in windows larger than W0 will not be reliable because in such
windows the treated and control groups will be imbalanced in important covariates. Thus, the
sensitivity analysis should only consider windows smaller than W0; unfortunately, in many appli-
cations, this analysis will be limited by the small number of observations that are likely to occur in
these windows. In the Senate example, our chosen window W0 = [−0.7652, 0.7652] has only 25 and
16 observations on either side of the cutoff, so our ability to explore smaller windows is limited.
Nonetheless, we consider the smaller window W = [−0.6934, 0.6934]. The results (omitted) show
that the conclusion of a positive party advantage remains unchanged when this smaller window is
considered (the effect is 9.124, with large-sample and Fisherian p-values well below 0.01.
R Snippet 2.7
> out <- rdrandinf(Y, X, wl = -0.6934, wr = 0.6934, seed = 50)
31

<!-- p.34 -->
2
LOCAL RANDOMIZATION RD APPROACH
2.4
When To Use The Local Randomization Approach
The RD treatment assignment rule 1(Xi ≥c) does not imply that the treatment is randomly as-
signed within some window. Like the continuity assumptions, the local randomization assumptions
must be made in addition to the RD assignment mechanism, and are inherently untestable. When
the score is continuous, the local randomization assumptions are strictly stronger than the conti-
nuity assumptions, in the sense that if there is a window around c in which the regression functions
are constant functions of the score, these regression functions will also be continuous functions of
the score at c. However, the converse is not true: there may be applications where the regression
functions satisfy the continuity assumptions even though there is no window around the cutoff
that satisfies the local randomization assumptions. Why, then, would researchers want to impose
stronger assumptions to make their inferences?
Although the continuity-based approach relies on the weaker condition of continuity, it unavoid-
ably requires extrapolation because there are no observations with score exactly equal to the cutoff.
The extrapolation consists of using observations in a neighborhood of the cutoff to approximate the
unknown regression functions, and then calculating the value of the regression functions exactly
at the cutoff using the approximated functional form. Although the smoothness assumptions re-
quired for this approximation to be valid do not impose parametric restrictions, the approximation
does introduce an error that is only negligible if the sample size is large enough. This makes the
continuity-based approach more appealing when there are enough observations near the cutoff to
approximate the regression functions with reasonable accuracy—but possibly inadequate when the
number of observations is small. In applications with few observations, the local randomization
approach has the advantage of requiring minimal extrapolation and avoiding the use of smoothing
methods. In addition, local randomization can also be useful in cases when the number of observa-
tions is not prohibitively small, but researchers are interested in assessing the robustness of their
continuity-based analysis. Our Senate example belongs to this category: although it has enough
observations to conduct a continuity-based analysis, our analysis shows that the continuity-based
conclusions remain generally the same even after discarding most observations and imposing local
randomization conditions.
Finally, a situation in which a local randomization approach may be preferable to a continuity-
based approach is when the running variable is discrete—i.e., when multiple units share the same
value of the score. When the score is discrete, the continuity-based approach is not directly appli-
cable, and local randomization is often a natural and useful alternative. We consider this issue in
Section 4, where we discuss the analysis of RD designs with discrete scores.
2.5
Further Reading
Textbook reviews of Fisherian and Neyman estimation and inference methods in the context of
the analysis of experiments are given by Rosenbaum (2010) and Imbens and Rubin (2015); the
32

<!-- p.35 -->
2
LOCAL RANDOMIZATION RD APPROACH
latter also discusses super-population approaches and their connections to finite population in-
ference methods. Ernst (2004) discusses the connection and distinctions between randomization
and permutation inference methods. Cattaneo, Frandsen, and Titiunik (2015) propose Fisherian
randomization-based inference to analyze RD designs based on a local randomization assumption,
and the window selection procedure based on covariate balance tests. Cattaneo, Titiunik, and
Vazquez-Bare (2017) use transformations of the potential outcomes to relax the local randomiza-
tion assumption and allow for a weaker exclusion restriction; they also compare RD analysis in
continuity-based and randomization-based approaches. See also Cattaneo, Titiunik, and Vazquez-
Bare (2016). The interpretation of the RD design as a local experiment and its connection to the
continuity-based framework is also discussed by Sekhon and Titiunik (2016, 2017). Other refine-
ments are surveyed in Cattaneo and Titiunik (2022). For an RD application where the treatment
is truly randomized in a window around the cutoff, see Hyytinen, Meril¨ainen, Saarimaa, Toivanen,
and Tukiainen (2018).
33

<!-- p.36 -->
3
THE FUZZY RD DESIGN
3
The Fuzzy RD Design
We now discuss how to modify the analysis and interpretation of the RD design when some units fail
to comply with the treatment condition that is assigned to them. In all RD designs, the assignment
of treatment follows the rule Ti = 1(Xi ≥c), which assigns all units whose score is below the cutoff
c to the control condition, and all units whose score is above c to the treatment condition. In the
Sharp RD design, all units assigned to the treatment condition do in fact take the treatment, and
no units assigned to the control condition take the treatment. In this case, the rule Ti = 1(Xi ≥c)
indicates not only the treatment assigned to the units, but also the treatment received by the units.
However, it is common in practice to encounter RD designs where either some of the units with
Xi ≥c fail to receive the treatment or some of the units with Xi < c receive the treatment anyway—
or both. The phenomenon of units receiving a treatment condition different from the condition that
is originally assigned to them is generally known as imperfect compliance or non-compliance. The
RD design with imperfect compliance is usually referred to as the Fuzzy RD design, to distinguish
it from the Sharp RD design where compliance is perfect. Imperfect compliance is common in
randomized experiments, and is no less common in RD designs.
The Fuzzy RD treatment assignment rule is still Ti = 1(Xi ≥c) but compliance with this
assignment is imperfect. As a consequence, although the probability of receiving treatment still
jumps abruptly at the cutoff, it no longer changes from 0 to 1 as in the Sharp RD case. (Naturally,
the probability of being assigned to treatment still jumps from 0 to 1 at c.) We use the binary
variable Di to denote whether the treatment was actually received by unit i. Our notation now
distinguishes between the treatment assigned, Ti, and the treatment received, Di. We can thus say
that the key characteristic of the Fuzzy RD design is that there are some units for which Ti̸ = Di.
We illustrate the difference between the Sharp and Fuzzy RD designs in Figure 3.1, where we
plot the conditional probability of receiving treatment given the score, P(Di = 1|Xi = x), for
different values of the running variable Xi. As shown in Figure 3.1(a), in a Sharp RD design the
probability of receiving treatment changes exactly from zero to one at the cutoff. In contrast, in a
Fuzzy RD design, the change in the probability of being treated at the cutoff is always less than
one. Figure 3.1(b) illustrates a Fuzzy RD design with so-called two-sided non-compliance: near
the cutoff, some control units receive the treatment, and some treated units fail to receive the
treatment.
The treatment received Di, also known as the treatment take-up, has two potential values:
Di(1) is the treatment received by i when this unit is assigned to the treatment condition (i.e,
when Xi ≥c and Ti = 1) and Di(0) is the treatment received when this unit is assigned to the
control condition (i.e, when Xi < c and Ti = 0), with Di(1), Di(0) ∈{0, 1}. For example, if unit
i receives the treatment when assigned to the control condition, we write Di(0) = 1, and if this
unit complies with the control assignment, we write Di(0) = 0. The observed treatment taken is
Di = Ti · Di(1) + (1 −Ti) · Di(0) and the fundamental problem of causal inference now extends to
34
