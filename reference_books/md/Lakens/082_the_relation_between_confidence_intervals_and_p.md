# Confidence Intervals > The relation between confidence intervals and p-values

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 180-182. Cite as [Lakens/082_the_relation_between_confidence_intervals_and_p.md p.N].

<!-- p.180 -->
Chapter 7. Confidence Intervals
population. If a lot of data has been collected (say thousands of observations) this problem
practically disappears, because the remaining uncertainty is too small to matter.
One useful way to think of a confidence interval is as an indication of the resolution with
which an effect is estimated. If the resolution is low, it is difficult to get a clear picture, but
if the resolution is extremely high, the picture is clear enough for all practical use cases. If
we have estimated an effect in a very narrow range, say a M = 0.52, 95% CI [0.49; 0.55],
and we feel warranted to assume that no one cares about differences less than 0.05 on
the measure, a confidence interval communicates that the data have been estimated with
sufficient precision. Similarly, if the sample size is small, and the confidence is very wide,
say a M = 0.52, 95% CI [0.09; 0.95], and we feel warranted to assume that differences
of almost 1 on the measure matter for situations in which the estimate would be used,
the confidence interval communicates that the effect size estimate is not precise enough.
This evaluation of the resolution of the estimate can be useful, and is missing if only a
p-value or effect size are reported. For this reason, it is recommended to report confidence
intervals around estimates. Confidence intervals are often reported within brackets, but an
interesting alternative (especially for tables) is to use subscripts: 0.090.520.95 (Louis & Zeger,
2009).
It is tempting to use a Bayesian interpretation of a single confidence interval, where one
would say “I believe there is a 95% probability that this interval contains the true population
parameter”. A Bayesian interpretation has lost frequentist error control which means that
depending on the prior this belief might be misguided in much more than 5% of the studies.
This is not something a Bayesian worries about, as the focus of their inferences is not on
limiting errors in the long run, but on quantifying beliefs. A frequentist can not make
probability claims for single observations. After the data has been collected, a frequentist can
only state that the current confidence interval either contains the true population parameter,
or it does not. In the long run, 𝛼% of the confidence intervals will not include the true
population parameter, and this single confidence interval could be one of these flukes. Even
though a frequentist and Bayesian confidence interval can be identical under certain priors
(Albers et al., 2018), the different definitions of probability lead to different interpretations
of a single confidence interval. A frequentist can easily interpret a confidence procedure, but
it is not so easy to interpret a single confidence interval (Richard D. Morey et al., 2016).
This should not surprise us, because it is difficult to interpret any single study (which is
why we need to perform replication studies). When confidence intervals are interpreted as a
long-run procedure, they are directly related to p-values.
7.4 The relation between confidence intervals and p-values
There is a direct relationship between the CI around an effect size and statistical significance
of a null-hypothesis significance test. For example, if an effect is statistically significant (p
< 0.05) in a two-sided independent t-test with an alpha of .05, the 95% CI for the mean
difference between the two groups will not include zero. Confidence intervals are sometimes
170

<!-- p.181 -->
7.4. The relation between confidence intervals and p-values
said to be more informative than p-values, because they not only provide information about
whether an effect is statistically significant (i.e., when the confidence interval does not overlap
with the value representing the null hypothesis), but also communicate the precision of
the effect size estimate. This is true, but as mentioned in the chapter on p-values it is still
recommended to add exact p-values, which facilitates the re-use of results for secondary
analyses (Appelbaum et al., 2018), and allows other researchers to compare the p-value to
an alpha level they would have preferred to use (Lehmann & Romano, 2005).
In order to maintain the direct relationship between a confidence interval and a p-value
it is necessary to adjust the confidence interval level whenever the alpha level is adjusted.
For example, if an alpha level of 5% is corrected for three comparisons to 0.05/3 = 0.0167,
the corresponding confidence interval would be a 1 - 0.0167 = 0.9833 confidence interval.
Similarly, if a p-value is computed for a one-sided t-test, there is only an upper or lower limit
of the interval, and the other end of the interval ranges to −∞or ∞.
To maintain a direct relationship between an F-test and its confidence interval, a 90% CI
for effect sizes from an F-test should be provided. The reason for this is explained by
Karl Wuensch. Where Cohen’s d can take both positive and negative values, r² or η² are
squared, and can therefore only take positive values. This is related to the fact that F-tests (as
commonly used in ANOVA) are one-sided. If you calculate a 95% CI, you can get situations
where the confidence interval includes 0, but the test reveals a statistical difference with a p
< .05 (for a more mathematical explanation, see Steiger (2004)). This means that a 95% CI
around Cohen’s d in an independent t-test equals a 90% CI around η² for exactly the same
test performed as an ANOVA. As a final detail, because eta-squared cannot be smaller than
zero, the lower bound for the confidence interval cannot be smaller than 0. This means that
a confidence interval for an effect that is not statistically different from 0 has to start at 0.
You report such a CI as 90% CI [.00; .XX] where the XX is the upper limit of the CI.
Confidence intervals are often used in forest plots that communicate the results from a
meta-analysis. In the plot below, we see 4 rows. Each row shows the effect size estimate from
one study (in Hedges’ g). For example, study 1 yielded an effect size estimate of 0.53, with
a confidence interval around the effect size from 0.12 to 0.94. The horizontal black line,
similarly to the visualization we played around with before, is the width of the confidence
interval. When it does not touch the effect size 0 (indicated by a black vertical dotted line)
the effect is statistically significant.
171

<!-- p.182 -->
Chapter 7. Confidence Intervals
Fixed−Effect Model
−0.2
0.1
0.4
0.7
1
Hedges' g
Study 4
Study 3
Study 2
Study 1
0.35 [−0.03, 0.74]
0.64 [ 0.21, 1.07]
0.30 [−0.06, 0.66]
0.53 [ 0.12, 0.94]
0.44 [ 0.24, 0.64]
Study
Estimate [95% CI]
Forest plot for a simulated meta−analysis
Figure 7.2: Meta-analysis of 4 studies.
We can see, based on the fact that the confidence intervals do not overlap with 0, that studies
1 and 3 were statistically significant. The diamond shape named the FE model (Fixed Effect
model) is the meta-analytic effect size. Instead of using a black horizontal line, the upper
limit and lower limit of the confidence interval are indicated by the left and right points of
the diamond, and the center of the diamond is the meta-analytic effect size estimate. A meta-
analysis calculates the effect size by combining and weighing all studies. The confidence
interval for a meta-analytic effect size estimate is always narrower than that for a single study,
because of the combined sample size of all studies included in the meta-analysis.
In the preceding section, we focused on examining whether the confidence interval over-
lapped with 0. This is a confidence interval approach to a null-hypothesis significance test.
Even though we are not computing a p-value, we can directly see from the confidence inter-
val whether p < 𝛼. The confidence interval approach to hypothesis testing makes it quite
intuitive to think about performing tests against non-zero null hypotheses (Bauer & Kieser,
1996). For example, we could test whether we can reject an effect of 0.5 by examining if the
95% confidence interval does not overlap with 0.5. We can test whether an effect is smaller
than 0.5 by examining if the 95% confidence interval falls completely below 0.5. We will
see that this leads to a logical extension of null-hypothesis testing where, instead of testing
to reject an effect of 0, we can test whether we can reject other effects of interest in range
predictions and equivalence tests.
172
