# Sequential Analysis > Stopping for futility

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 314-319. Cite as [Lakens/147_stopping_for_futility.md p.N].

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

<!-- p.315 -->
10.7. Stopping for futility
Alternatively, if the observed effect size is smaller than expected, one might want to stop for
futility. As an illustration of a simple stopping rule for futility, imagine a researcher who
will stop for futility whenever the observed effect size is is either zero, or in the opposite
direction as was predicted. In Figure 10.7 the red line indicates critical values to declare
a significant effect. In essence, this means that if the observed z-score for the interim test
is either 0 or negative, data collection will be terminated. This can be specified by adding
futilityBounds = c(0, 0) to the specification of the sequential design. One can choose in
advance to stop whenever the criteria to stop for futility have been met, (i.e., a binding futility
rule), but it is typically recommended to allow the possibility to continue data collection
(i.e., a non-binding futility rule, specified by setting bindingFutility = FALSE).
design <- getDesignGroupSequential(
sided = 1,
alpha = 0.05,
beta = 0.1,
typeOfDesign = "asP",
futilityBounds = c(0, 0),
bindingFutility = FALSE
)
In Figure 10.7 we see a sequential design where data collection is stopped to reject 𝐻0 when
the observed z-score is larger than the values indicated by the red line, computed based on a
Pocock-like alpha spending function (as in Figure 10.4). In addition, data collection will
stop when at an interim analysis a z-score lower than or equal to 0 is observed, as indicated
by the blue line. If the data collection is not stopped at a look, it will continue to the next
look. At the last look, the red and blue lines meet, because we will either reject 𝐻0 at the
critical value, or fail to reject 𝐻0.
305

<!-- p.316 -->
Chapter 10. Sequential Analysis
qnorm(1 −0.05) = 1.6449
qnorm(1 −0.05) = 1.6449
0.0
0.5
1.0
1.5
2.0
0.333
0.667
1.000
0.333
0.667
1.000
Information Rate
Futility Bound (Non−Binding) and Critical Value
Critical value
Futility bound (non−binding)
Boundaries
Figure 10.7: Pocock-type boundaries for 3 looks to stop when rejecting 𝐻0 (red line) or to
stop for futility (blue line) when the observed effect is in the opposite direction.
Manually specifying the futility bounds is not ideal, as we risk stopping data collection
because we fail to reject 𝐻0, when there is a high probability of a Type 2 error. It is better to
set the futility bounds by directly controlling the Type 2 error across looks at the data. Just
as we are willing to distribute our Type I error rate across interim analyses, we can distribute
our Type II error rate across looks, and decide to stop for futility when we fail to reject the
effect size of interest with a desired Type 2 error rate.
When a study is designed such that the null hypothesis significance test has 90% power to
detect an effect of d = 0.5, 10% of the time 𝐻0 will not be rejected when it should. In these
10% of cases where we make a Type 2 error, the conclusion will be that an effect of 0.5 is not
present, when in reality, there is an effect of d = 0.5 (or larger). In an equivalence against a
smallest effect size of interest of d = 0.5, the conclusion that an effect of 0.5 or larger is not
present, when in reality there is an effect of d = 0.5 (or larger), is called a Type 1 error: We
incorrectly conclude the effect is practically equivalent to zero. Therefore, what is a Type 2
error in NHST when 𝐻0 is d = 0 and 𝐻1 = d = 0.5 is a Type 1 error in an equivalence test
where 𝐻0 is d = 0.5 and 𝐻1 is d = 0 (Jennison & Turnbull, 2000). Controlling the Type
2 error in a sequential design can therefore be seen as controlling the Type 1 error for an
equivalence test against the effect size the study is powered for. If we design a study to have
a 5% Type 1 error rate and equally low Type 2 error rate (e.g., 5%, or 95% power), the study
is an informative test for the presence or the absence of an effect of interest.
If the true effect size is (close to) 0, sequential designs that stop for futility are more efficient
than designs that do not stop for futility. Adding futility bounds based on beta-spending
306

<!-- p.317 -->
10.7. Stopping for futility
functions reduces power, which needs to be compensated by increasing the sample size,
but this can be compensated by the fact that studies can stop earlier for futility, which
can make designs more efficient. When specifying a smallest effect size of interest is not
possible, researchers might not want to incorporate stopping for futility into the study
design. To control the Type 2 error rate across looks, a beta-spending function needs to
be chosen, such as a Pocock type beta spending function, an O’Brien-Fleming type beta
spending function, or a user defined beta spending function. For example, a Pocock-like
beta-spending function is added through typeBetaSpending = “bsP”. The beta-spending
function does not need to be the same as the alpha-spending function. In rpact beta-
spending functions can only be chosen for directional (one-sided) tests. After all, you
can consider an effect in both directions support for your hypothesis, and an effect in the
opposite direction as a reason to reject the alternative hypothesis.
design <- getDesignGroupSequential(
kMax = 2,
typeOfDesign = "asP",
sided = 1,
alpha = 0.05,
beta = 0.1,
typeBetaSpending = "bsP",
bindingFutility = FALSE
)
plot(design)
307

<!-- p.318 -->
Chapter 10. Sequential Analysis
qnorm(1 −0.05) = 1.6449
qnorm(1 −0.05) = 1.6449
0.75
1.00
1.25
1.50
1.75
0.5
1.0
0.5
1.0
Information Rate
Futility Bound (Non−Binding) and Critical Value
Critical value
Futility bound (non−binding)
Boundaries
Figure 10.8: Pocock-type boundaries for 3 looks to stop when rejecting 𝐻0 (red line) or to
stop for futility (blue line) based on a Pocock-type beta-spending function.
With a beta-spending function, the expected number of subjects under 𝐻1 will increase, so
if the alternative hypothesis is true, designing a study to be able to stop for futility comes at
a cost. However, it is possible that 𝐻0 is true, and when it is, stopping for futility reduces
the expected sample size. In Figure 10.9 you can see that the probability of stopping (the
green line) is now also high when the true effect size is 0, as we will now stop for futility,
and if we do, the expected sample size (the blue line) is lower compared to Figure 10.6. It is
important to design studies that have a high informational value to reject the presence of a
meaningful effect at the final analysis, but whether stopping for futility early is an option
you want to build into a study is a choice that requires considering the probability that the
null hypothesis is true and a (perhaps small) increase in the sample size.
308

<!-- p.319 -->
10.8. Reporting the results of a sequential analysis
0
50
100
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
Figure 10.9: Power curve for a sequential design with 2 looks with stopping for futility.
10.8 Reporting the results of a sequential analysis
Group sequential designs have been developed to efficiently test hypotheses using the
Neyman-Pearson approach for statistical inference, where the goal is to decide how to
act, while controlling error rates in the long run. Group sequential designs do not have the
goal to quantify the strength of evidence, or provide accurate estimates of the effect size
(Proschan et al., 2006). Nevertheless, after having reached a conclusion about whether a
hypothesis can be rejected or not, researchers will often want to also interpret the effect size
estimate when reporting results.
A challenge when interpreting the observed effect size in sequential designs is that whenever
a study is stopped early when 𝐻0 is rejected, there is a risk that the data analysis was stopped
because, due to random variation, a large effect size was observed at the time of the interim
analysis. This means that the observed effect size at these interim analyses over-estimates
the true effect size. As Schou & Marschner (2013) and Schönbrodt et al. (2017) show, a
meta-analysis of studies that used sequential designs will yield an accurate effect size, because
studies that stop early have smaller sample sizes, and are weighted less, which is compensated
by the smaller effect size estimates in those sequential studies that reach the final look, and
are weighted more because of their larger sample size. However, researchers might want to
interpret effect sizes from single studies before a meta-analysis can be performed, and in this
case, reporting an adjusted effect size estimate can be useful. Although sequential analysis
software only allows one to compute adjusted effect size estimates for certain statistical tests,
309
