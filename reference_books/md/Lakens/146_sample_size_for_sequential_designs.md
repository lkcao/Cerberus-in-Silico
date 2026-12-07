# Sequential Analysis > Sample Size for Sequential Designs

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 307-314. Cite as [Lakens/146_sample_size_for_sequential_designs.md p.N].

<!-- p.307 -->
10.6. Sample Size for Sequential Designs
vs. 0.0208), in part because we did not miss the planned sample size by a lot. Such small
differences in alpha levels will not really be noticeable in practice, but it is very useful that
there is a formally correct solution to deal with collecting more data than planned, while
controlling the Type 1 error rate. If you use sequential designs, you can use these corrections
whenever you overshoot the sample size you planned to collect in a preregistration.
10.6 Sample Size for Sequential Designs
At the final look, sequential designs require somewhat more participants than a fixed design,
depending on how much the alpha level at this look is lowered due to the correction for
multiple comparisons. That said, due to early stopping, sequential designs will on average
require less participants. Let’s first examine how many participants we would need in a fixed
design, where we only analyze our data once. We have an alpha level of 0.05, and a Type
2 (beta) error of 0.1 - in other words, the desired power is 90%. We will perform one test,
and assuming a normal distribution our critical Z-score would be 1.96, for an alpha level of
5%.
design <- getDesignGroupSequential(
kMax = 1,
sided = 2,
alpha = 0.05,
beta = 0.1
)
power_res <- getSampleSizeMeans(
design = design,
groups = 2,
alternative = 0.5,
stDev = 1,
allocationRatioPlanned = 1,
normalApproximation = FALSE)
print(power_res)
Design plan parameters and output for means
Design parameters
• Critical values: 1.960
• Two-sided power: FALSE
• Significance level: 0.0500
• Type II error rate: 0.1000
• Test: two-sided
297

<!-- p.308 -->
Chapter 10. Sequential Analysis
User defined parameters
• Alternatives: 0.5
Default parameters
• Mean ratio: FALSE
• Theta H0: 0
• Normal approximation: FALSE
• Standard deviation: 1
• Treatment groups: 2
• Planned allocation ratio: 1
Sample size and output
• Number of subjects fixed: 170.1
• Number of subjects fixed (1): 85
• Number of subjects fixed (2): 85
• Lower critical values (treatment effect scale): -0.303
• Upper critical values (treatment effect scale): 0.303
Legend
• (i): values of treatment arm i
We see that we need 85 participants in each group, (or 86, since the sample size is actually
85.03 and the required number of observations is rounded up, and so we need 172 par-
ticipants in total. Other power analysis software, such as G*Power, should yield the same
required sample size. We can now examine our design above with 2 looks and a Pocock-like
alpha spending function for a 2 sided test with an alpha of 0.05. We will look 2 times, and
expect a true effect of d = 0.5 (which we enter by specifying an alternative of 0.5, and a stDev
of 1).
seq_design <- getDesignGroupSequential(
kMax = 2,
typeOfDesign = "asP",
sided = 2,
alpha = 0.05,
beta = 0.1
)
# Compute the sample size we need
power_res_seq <- getSampleSizeMeans(
design = seq_design,
groups = 2,
alternative = 0.5,
stDev = 1,
298

<!-- p.309 -->
10.6. Sample Size for Sequential Designs
allocationRatioPlanned = 1,
normalApproximation = FALSE)
print(power_res_seq)
Design plan parameters and output for means
Design parameters
• Information rates: 0.500, 1.000
• Critical values: 2.157, 2.201
• Futility bounds (non-binding): -Inf
• Cumulative alpha spending: 0.03101, 0.05000
• Local one-sided significance levels: 0.01550, 0.01387
• Two-sided power: FALSE
• Significance level: 0.0500
• Type II error rate: 0.1000
• Test: two-sided
User defined parameters
• Alternatives: 0.5
Default parameters
• Mean ratio: FALSE
• Theta H0: 0
• Normal approximation: FALSE
• Standard deviation: 1
• Treatment groups: 2
• Planned allocation ratio: 1
Sample size and output
• Maximum number of subjects: 188.9
• Maximum number of subjects (1): 94.5
• Maximum number of subjects (2): 94.5
• Number of subjects [1]: 94.5
• Number of subjects [2]: 188.9
• Reject per stage [1]: 0.6022
• Reject per stage [2]: 0.2978
• Early stop: 0.6022
• Expected number of subjects under H0: 186
• Expected number of subjects under H0/H1: 172.7
• Expected number of subjects under H1: 132.1
299

<!-- p.310 -->
Chapter 10. Sequential Analysis
• Lower critical values (treatment effect scale) [1]: -0.451
• Lower critical values (treatment effect scale) [2]: -0.323
• Upper critical values (treatment effect scale) [1]: 0.451
• Upper critical values (treatment effect scale) [2]: 0.323
Legend
• (i): values of treatment arm i
• [k]: values at stage k
The sample size per condition at the first look is 47.24, and at the second look it is 94.47,
which means we are now collecting 190 instead of 172 participants. This is a consequence
of lowering our alpha level at each look (from 0.05 to 0.028). To compensate for the lower
alpha level, we need to increase the sample size of the study to achieve the same power.
However, the maximum sample size is not the expected sample size for this design, because
of the possibility that we can stop data collection at an earlier look in the sequential design.
In the long run, if d = 0.5, and we use an Pocock-like alpha spending function, and ignoring
upward rounding because we can only collect a complete number of observations, we will
sometimes collect 96 participants and stop after the first look, and the remaining time
continue to 190 participants. As we see in the rows ‘Reject per stage’ the data collection is
expected to stop after the first look in 0.6 of the studies because we have observed a significant
result. The remainder of the time (1 - 0.6) = 0.4.
This means that, assuming there is a true effect of d = 0.5, the expected sample size on average
is the probability of stopping at each look, multiplied by the number of observations we
collect at each look, so 0.6 * 96 + 0.3 * 190 = 133.39. The rpact package returns 132.06
under “Expected number of subjects under 𝐻1” - the small difference is due to the fact that
rpact does not round the number of observations up, although it should). So, assuming
the true effect is d = 0.5, in any single study we might need to collect slightly more data than
in a fixed design (where we would collect 172), but on average we will need to collect less
observations in a sequential design.
Because power is a curve, and the true effect size is unknown, it is useful to plot power across
a range of possible effect sizes, so that we can explore the expected sample size, in the long
run, if we use a sequential design, for different true effect sizes.
# Use getPowerMeans and set max N to 190 based on analysis above
sample_res <- getPowerMeans(
design = seq_design,
groups = 2,
alternative = seq(0, 1, 0.01),
stDev = 1,
allocationRatioPlanned = 1,
maxNumberOfSubjects = 190,
normalApproximation = FALSE)
300

<!-- p.311 -->
10.6. Sample Size for Sequential Designs
plot(sample_res, type = 6)
0
50
100
150
0.00
0.25
0.50
0.75
1.00
0.00
0.25
0.50
0.75
1.00
Effect
Expected Subjects
Overall Reject and Early Stop
Overall reject
Expected subjects
Early stop
Expected Sample Size and Power / Early Stop
 Nmax =190, standard deviation =c(1, 1), H0: mean difference =0
Figure 10.6: Power curve for a sequential design with 2 looks.
The blue line in Figure 10.6 indicates the expected number of observations we need to
collect. Not surprisingly, when the true effect size is 0, we will almost always continue data
collection to the end. We will only stop if we observe a Type 1 error, which is rare, and
thus the expected number of observations is very close to the maximum sample size we are
willing to collect. On the other side of the graph we see the scenario for when the true effect
size is d = 1. With such a large effect size, we will have high power at our first look, and we
will almost always be able to stop at the first look. The red line indicates the power at the
final look, and the green line indicates the probability of stopping early.
The Pocock correction leads to a substantially lower alpha level at the last look, which
requires an increase in sample size to compensate. As we saw before, the O’Brien-Fleming
spending function does not require such a severe reduction in the alpha level at the last look.
As the power analysis below shows, with 2 looks, this design would not need an increase in
sample size at all in practice.
seq_design <- getDesignGroupSequential(
kMax = 2,
typeOfDesign = "asOF",
sided = 2,
301

<!-- p.312 -->
Chapter 10. Sequential Analysis
alpha = 0.05,
beta = 0.1
)
# Compute the sample size we need
power_res_seq <- getSampleSizeMeans(
design = seq_design,
groups = 2,
alternative = 0.5,
stDev = 1,
allocationRatioPlanned = 1,
normalApproximation = FALSE)
print(summary(power_res_seq))
Design plan parameters and output for means
Design parameters
• Information rates: 0.500, 1.000
• Critical values: 2.963, 1.969
• Futility bounds (non-binding): -Inf
• Cumulative alpha spending: 0.003051, 0.050000
• Local one-sided significance levels: 0.001525, 0.024500
• Two-sided power: FALSE
• Significance level: 0.0500
• Type II error rate: 0.1000
• Test: two-sided
User defined parameters
• Alternatives: 0.5
Default parameters
• Mean ratio: FALSE
• Theta H0: 0
• Normal approximation: FALSE
• Standard deviation: 1
• Treatment groups: 2
• Planned allocation ratio: 1
Sample size and output
• Maximum number of subjects: 170.6
• Maximum number of subjects (1): 85.3
302

<!-- p.313 -->
10.6. Sample Size for Sequential Designs
• Maximum number of subjects (2): 85.3
• Number of subjects [1]: 85.3
• Number of subjects [2]: 170.6
• Reject per stage [1]: 0.2525
• Reject per stage [2]: 0.6475
• Early stop: 0.2525
• Expected number of subjects under H0: 170.4
• Expected number of subjects under H0/H1: 167.7
• Expected number of subjects under H1: 149.1
• Lower critical values (treatment effect scale) [1]: -0.661
• Lower critical values (treatment effect scale) [2]: -0.304
• Upper critical values (treatment effect scale) [1]: 0.661
• Upper critical values (treatment effect scale) [2]: 0.304
Legend
• (i): values of treatment arm i
• [k]: values at stage k
Sample size calculation for a continuous endpoint
Sequential analysis with a maximum of 2 looks (group sequential design), two-sided overall
significance level 5%, power 90%. The results were calculated for a two-sample t-test, H0:
mu(1) - mu(2) = 0, H1: effect = 0.5, standard deviation = 1.
Stage
1
2
Planned information rate
50%
100%
Cumulative alpha spent
0.0031
0.0500
Stage levels (two-sided)
0.0031
0.0490
Efficacy boundary (z-value scale)
2.963
1.969
Lower efficacy boundary (t)
-0.661
-0.304
Upper efficacy boundary (t)
0.661
0.304
Cumulative power
0.2525
0.9000
Number of subjects
85.3
170.6
Expected number of subjects under H1
149.1
Exit probability for efficacy (under H0)
0.0031
Exit probability for efficacy (under H1)
0.2525
Legend:
303

<!-- p.314 -->
Chapter 10. Sequential Analysis
• (t): treatment effect scale
This design meets the desired power when we collect 172 participants - exactly as many
as when we would not look at the data once. We basically get a free look at the data, with
the expected number of participants (assuming d = 0.5) dropping to 149.1. Increasing
the number of looks to 4 comes at only a very small required increase in the number of
participants to maintain the same statistical power, but further decreases the expected sample
size. Especially for a conservative a-priori power analysis, or when performing an a-priori
power analysis for a smallest effect size of interest, and there is a decent probability that the
true effect size is larger, using sequential analysis is a very attractive option.
10.7 Stopping for futility
So far, the sequential designs we have discussed would only stop at an interim analysis if
we can reject 𝐻0. A well-designed study also takes into account the possibility that there is
no effect, as we discussed in the chapter on equivalence testing. In the sequential analysis
literature, stopping to reject the presence of the smallest effect size of interest is called
stopping for futility. In the most extreme case, it could be impossible after an interim
analysis that the final analysis will yield a statistically significant result. To illustrate this
in a hypothetical scenario, imagine that after collecting 182 out of 192 observations, the
observed mean difference between two independent conditions is 0.1, while the study was
designed with the idea that the smallest effect deemed worthwhile is a mean difference of
0.5. If the primary dependent variable is measured on a 7 point Likert scale, it might be that
even if every of the remaining 5 participants in the control condition answers 1, and every
of the remaining participants in the experimental condition answers 7, the effect size after
192 observations will not yield p < 𝛼. If the goal of your study was to detect whether there
was an effect of at least a mean difference of 0.5, at this point a researcher knows that goal
will not be reached. Stopping a study at an interim analysis because the final result cannot
yield a significant effect is called non-stochastic curtailment.
In less extreme but more common situations, it might still be possible for the study to
observe a significant effect, but the probability might be very small. The probability of
finding a significant result, given the data that have been observed up to an interim analysis,
is called conditional power. Performing the conditional power analysis on the effect size
that was originally expected might be too optimistic, but it is also undesirable to use the
observed effect size, which typically has quite some uncertainty. One proposal is to update
the expected effect size based on the observed data. If a Bayesian updating procedure is
used, this is called predictive power (D. J. Spiegelhalter et al., 1986). It is possible to use
adaptive designs that allow researchers to increase the final number of observations based
on an interim analysis without inflating the Type 1 error rate (see Wassmer & Brannath
(2016)).
304
