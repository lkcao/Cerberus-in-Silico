# Equivalence Testing and Interval Hypotheses > Minimum Effect Tests

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 263-266. Cite as [Lakens/125_minimum_effect_tests.md p.N].

<!-- p.263 -->
9.2. Reporting Equivalence Tests
large enough to matter), when the larger of the two hypothesis tests rejects the equivalence
bound, so does the other test. Unlike in null hypothesis significance tests it is not common
to report standardized effect sizes for equivalence tests, but there can be situations where
researchers might want to discuss how far the effect is removed from the equivalence bounds
on the raw scale. Prevent the erroneous interpretation to claim there is ‘no effect’, that an
effect is ‘absent’, that the true effect size is ‘zero’, or vague verbal descriptions, such as that
two groups yielded ‘similar’ or ‘comparable’ data. A significant equivalence test rejects effects
more extreme than the equivalence bounds. Smaller true effects have not been rejected, and
thus it remains possible that there is a true effect. Because a TOST procedure is a frequentist
test based on a p-value, all other misconceptions of p-values should be prevented as well.
When summarizing the main result of an equivalence test, for example in an abstract, always
report the equivalence range that the data is tested against. Reading ‘based on an equivalence
test we concluded the absence of a meaningful effect’ means something very different if
the equivalence bounds were d =-0.9 to 0.9 than when the bounds were d =-0.2 to d =0.2.
So instead, write ‘based on an equivalence test with an equivalence range of d =-0.2 to
0.2, we conclude the absence of an effect we deemed meaningful’. Of course, whether
peers agree you have correctly concluded the absence of a meaningful effect depends on
whether they agree with your justification for a smallest effect of interest! A more neutral
conclusion would be a statement such as: ‘based on an equivalence test, we rejected the
presence of effects more extreme than -0.2 to 0.2, so we can act (with an error rate of alpha)
as if the effect, if any, is less extreme than our equivalence range’. Here, you do not use
value-laden terms such as ‘meaningful’. If both a null hypothesis test and an equivalence
test are non-significant, the finding is best described as ‘inconclusive’: There is not enough
data to reject the null, or the smallest effect size of interest. If both the null hypothesis test
and the equivalence test are statistically significant, you can claim there is an effect, but at
the same time claim the effect is too small to be of interest (given your justification for the
equivalence range).
Equivalence bounds can be specified in raw effect sizes, or in standardized mean differences.
It is better to specify the equivalence bounds in terms of raw effect sizes. Setting them in
terms of Cohen’s d leads to bias in the statistical test, as the observed standard deviation
has to be used to translate the specified Cohen’s d into a raw effect size for the equivalence
test (and when you set equivalence bounds in standardized mean differences, TOSTER
will warn: “Warning: setting bound type to SMD produces biased results!”). The bias is in
practice not too problematic in any single equivalence test, and being able to specify the
equivalence bounds in standardized mean differences lowers the threshold to perform an
equivalence test when they do not know the standard deviation of their measure. But as
equivalence testing becomes more popular, and fields establish smallest effect sizes of interest,
they should do so in raw effect size differences, not in standardized effect size differences.
253

<!-- p.264 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
9.3 Minimum Effect Tests
If a researcher has specified a smallest effect size of interest, and is interested in testing
whether the effect in the population is larger than this smallest effect of interest, a minimum
effect test can be performed. As with any hypothesis test, we can reject the smallest effect
of interest whenever the confidence interval around the observed effect does not overlap
with it. In the case of a minimum effect test, however, the confidence interval should be fall
completely beyond the smallest effect size of interest. For example, let’s assume a researcher
performs a minimum effect test with 200 observations per condition against a smallest effect
size of interest of a mean difference of 0.5.
Welch Two Sample t-test
The minimal effect test was significant, t(396.78) = 12.588, p = 4.71e-04
The null hypothesis test was significant, t(396.78) = 7.960, p = 1.83e-14
NHST: reject null significance hypothesis that the effect is equal to zero
TOST: reject null MET hypothesis
TOST Results
t
df p.value
t-test
7.960 396.8 < 0.001
TOST Lower 12.588 396.8
1
TOST Upper
3.332 396.8 < 0.001
Effect Sizes
Estimate
SE
C.I. Conf. Level
Raw
0.8600 0.1080 [0.6819, 1.0381]
0.9
Hedges's g(av)
0.7945 0.1041 [0.6234, 0.9646]
0.9
Note: SMD confidence intervals are an approximation. See vignette("SMD_calcs").
254

<!-- p.265 -->
9.3. Minimum Effect Tests
Mean Difference
−0.5
0.5
−0.5
0.0
0.5
1.0
Note: green indicates rejection region for null equivalence and MET hypotheses
Figure 9.5: The mean difference and its confidence interval plotted below the t-distributions
used to perform the two-one-sided tests against -0.5 and 0.5 when performing a
minimum effect test.
Below the two curves we again see a line that represents the confidence interval ranging from
0.68 to 1.04, and a dot on the line that indicates the observed mean difference of 0.86. The
entire confidence interval lies well above the minimum effect of 0.5, and we can therefore
not just reject the nil null hypothesis, but also effects smaller than the minimum effect of
interest. Therefore, we can claim that the effect is large enough to be not just statistically
significant, but also practically significant (as long as we have justified our smallest effect size
of interest well). Because we have performed a two-sided minimum effect test, the minimum
effect test would also have been significant if the confidence interval had been completely
on the opposite side of -0.5.
Earlier we discussed how combining traditional NHST and an equivalence test could lead
to more informative results. It is also possible to combine a minimum effect test and an
equivalence test. One might even say that such a combination is the most informative test
of a prediction whenever a smallest effect size of interest can be specified. In principle, this
is true. As long as we are able to collect enough data, we will always get an informative and
straightforward answer when we combine a minimum effect test with an equivalence test:
Either we can reject all effects that are too small to be of interest, or we can reject all effects
that are large enough to be of interest. As we will see below in the section on power analysis
for interval hypotheses, whenever the true effect size is close to the smallest effect size of
interest, a large amount of observations will need to be collected. And if the true effect size
happens to be identical to the smallest effect size of interest, neither the minimum effect test
255

<!-- p.266 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
nor the equivalence test can be correctly rejected (and any significant test would be a Type 1
error). If a researcher can collect sufficient data (so that the test has high statistical power),
and is relatively confident that the true effect size will be larger or smaller than the smallest
effect of interest, then the combination of a minimum effect test and an equivalence test can
be attractive as such a hypothesis test is likely to yield an informative answer to the research
question.
9.4 Power Analysis for Interval Hypothesis Tests
When designing a study it is a sensible strategy to always plan for both the presence and
the absence of an effect. Several scientific journals require a sample size justification for
Registered Reports where the statistical power to reject the null hypothesis is high, but
where the study is also capable of demonstrating the absence of an effect, for example by
also performing a power analysis for an equivalence test. As we saw in the chapter on error
control and likelihoods null results are to be expected, and if you only think about the
possibility of observing a null effect when the data has been collected, it is often too late.
The statistical power for interval hypotheses depend on the alpha level, the sample size,
the smallest effect of interest you decide to test against, and the true effect size. For an
equivalence test, it is common to perform a power analysis assuming the true effect size is 0,
but this might not always be realistic. The closer the expected effect size is to the smallest
effect size of interest, the larger the sample size needed to reach a desired power. Don’t
be tempted to assume a true effect size of 0, if you have good reason to expect a small but
non-zero true effect size. The sample size that the power analysis indicates you need to
collect might be smaller, but in reality you also have a higher probability of an inconclusive
result. Earlier versions of TOSTER only enabled researchers to perform power analyses
for equivalence tests assuming a true effect size of 0, but a new power function by Aaron
Caldwell allows users to specify delta, the expected effect size.
Assume a researchers desired to achieve 90% power for an equivalence test with an equiva-
lence range from -0.5 to 0.5, with an alpha level of 0.05, and assuming a population effect
size of 0. A power analysis for an equivalence test can be performed to examine the required
sample size.
TOSTER::power_t_TOST(power = 0.9, delta = 0,
alpha = 0.05, type = "two.sample",
low_eqbound = -0.5, high_eqbound = 0.5)
Two-sample TOST power calculation
power = 0.9
beta = 0.1
256
