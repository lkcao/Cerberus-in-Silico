# Error control > Power Analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 70-71. Cite as [Lakens/026_power_analysis.md p.N].

<!-- p.70 -->
Chapter 2. Error control
up predictions in order to not have to correct the alpha level. Distinguishing between these
two scenarios is not a statistical question, but a theoretical question. If only a few of the 45
tests corroborate the prediction, the meager track record of the predictions should make
readers doubt whether the body of work that was used to derive the predictions has anything
going for it.
There are different ways to control for error rates, the easiest being the Bonferroni correction
and the ever-so-slightly less conservative Holm-Bonferroni sequential procedure. When the
number of statistical tests becomes substantial, it is sometimes preferable to control what is
known as the false discovery rate (or the expected proportion of false discoveries), instead
of the false positive error rate (Benjamini & Hochberg, 1995).
2.7 Power Analysis
So far we have largely focused on Type 1 error control. As was clear from Figure 2.7, when
there is a true effect p-values will eventually become smaller than any given alpha level as the
sample size becomes large enough. When designing an experiment, one goal might be to
choose a sample size that provides a desired Type 2 error rate for an effect size of interest.
This can be achieved by performing an a-priori power analysis. The statistical power of a
test (and, hence, the Type 2 error rate) depends on the standardized effect size (or the raw
effect size and the standard deviation), the sample size, and the alpha level. All else equal,
the larger the effect size, the sample size, and alpha level, the higher the statistical power, and
the smaller the effect size, sample size, and alpha level, the lower the statistical power.
It is important to highlight that the goal of an a-priori power analysis is not to achieve suffi-
cient power for the true effect size. The true effect size is always unknown when designing a
study. The goal of an a-priori power analysis is to achieve sufficient power, given a specific
assumption of the effect size a researcher wants to detect. Just as a Type I error rate is the
maximum probability of making a Type I error conditional on the assumption that the
null hypothesis is true, an a-priori power analysis is computed under the assumption of a
specific effect size. It is unknown if this assumption is correct. All a researcher can do is to
make sure their assumptions are well justified. Statistical inferences based on a test where
the Type II error is controlled are conditional on the assumption of a specific effect size.
They allow the inference that, assuming the true effect size is at least as large as that used in
the a-priori power analysis, the maximum Type II error rate in a study is not larger than a
desired value.
In the interactive calculator below we see the expected distribution of observed standardized
effect sizes (Cohen’s d) for an independent t-test with 50 observations in each condition.
The bell-shaped curve on the left represents the expectations if the null is true, and the red
areas in the tail represent Type 1 errors. The bell-shaped curve on the right represents the
expectations if the alternative hypothesis is true, and an effect size of d = 0.5. The vertical
line at d = 0.4 represents the critical effect size. With this sample size and an alpha level of
60

<!-- p.71 -->
2.8. Test Yourself
0.05, observed effect sizes smaller than d = 0.4 will not be statistically significant. The critical
effect size is independent of the true effect size (you can change d = 0.5 to any other value).
If there is a true effect, these outcomes will be Type 2 errors, illustrated by the blue shaded
area. The remainder of the curve reflects true positives, when there is a true effect, and the
observed effect sizes are statistically significant. The power of the test is the proportion of
the distribution on the right that is larger than the critical value.
An interactive Cohen’s d distribution calculator is available in the online version of this book.
The issue of Type 2 error control will be discussed in more detail in Chapter 8 on sample size
justification. Even though the topic of Type 2 error control is only briefly discussed here, it
is at least as important as Type 1 error control. An informative study should have a high
probability of observing an effect if there is an effect. Indeed, the default recommendation
to aim for 80% power leaves a surprisingly large (20%) probability of a Type 2 error. If a
researcher only cares about not making a decision error, but the researcher does not care
about whether this decision error is a false positive or a false negative, an argument could be
made that Type 1 and Type 2 errors are weighed equally. Therefore, desiging a study with
balanced error rates (e.g., a 5% Type 1 error rate and 95% power) would make sense.
2.8 Test Yourself
2.8.1 Questions about the positive predictive value
Q1: In the example at the start of this chapter, we saw that we can control the Type 1 error
rate at 5% by using an alpha of 0.05. Still, when there is a 50% probability that 𝐻0 is true,
the proportion of false positives for all experiments performed turns out to be much lower,
namely 2.5%, or 0.025. Why?
• (A) The proportion of false positives for all experiments we have performed is a
variable with a distribution around the true error rate – sometimes it’s higher,
sometimes it’s lower, due to random variation.
•
(B) The proportion of false positives for all experiments we have performed is only
5% when 𝐻0 is true for all 200 studies.
• (C) The proportion of false positives for all experiments we have performed is
only 5% when you have 50% power – if power increases above 50%, the pro-
portion of false positives for all experiments we have performed becomes smaller.
• (D) The proportion of false positives for all experiments we have performed is only
5% when you have 100% power, and it becomes smaller if power is lower than
100%.
61
