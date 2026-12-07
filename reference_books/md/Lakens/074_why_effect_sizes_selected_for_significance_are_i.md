# Effect Sizes > Why Effect Sizes Selected for Significance are Inflated

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 164-169. Cite as [Lakens/074_why_effect_sizes_selected_for_significance_are_i.md p.N].

<!-- p.164 -->
Chapter 6. Effect Sizes
Cohen’s 𝑓is then 𝑓= √
0.52+(−0.52)+(−0.52)+0.52
4
2
= 0.25
For the ordinal interaction the grand mean is (1 + 0 + 0 + 0) / 4, or 0.25. The marginal
means are a1: 0.5, a2: 0, b1: 0.5, and b2: 0.
Completing the calculation for all four cells for the ordinal interaction gives:
a1b1: 1 - (0.25 + (0.5 - 0.25) + (0.5 - 0.25)) = 0.25
a1b2: 0 - (0.25 + (0.5 - 0.25) + (0.0 - 0.25)) = -0.25
a2b1: 0 - (0.25 + (0.0 - 0.25) + (0.5 - 0.25)) = -0.25
a2b2: 0 - (0.25 + (0.0 - 0.25) + (0.0 - 0.25)) = 0.25
Cohen’s 𝑓is then 𝑓= √
0.252+(−0.252)+(−0.252)+0.252
4
2
= 0.125.
We see the effect size of the cross-over interaction (f = 0.25) is twice as large as the effect
size of the ordinal interaction (f = 0.125). This should make sense if we think about the
interaction as a test of contrasts. In the disordinal interaction we are comparing cells a1b1
and a2b2 against a1b2 and a2b1, or (1+1)/2 vs. (0+0)/2. Thus, if we see this as a t-test for
a contrast, we see the mean difference is 1. For the ordinal interaction, we have (1+0)/2
vs. (0+0)/2, so the mean difference is halved, namely 0.5. This obviously matters for the
statistical power we will have when we examine interaction effects in our experiments.
Just stating that you expect a ‘medium’ Cohen’s f effect size for an interaction effect in
your power analysis is not the best approach. Instead, start by thinking about the pattern of
means and standard deviations (and for within factors, the correlation between dependent
variables) and then compute the effect size from the data pattern. If you prefer not to do
so by hand, you can use Superpower (Lakens & Caldwell, 2021). This also holds for more
complex designs, such as multilevel models. In these cases, it is often the case that power
analyses are easier to perform with simulation-based approaches, than based on plugging a
single effect size in to power analysis software (DeBruine & Barr, 2021).
6.9 Why Effect Sizes Selected for Significance are Inflated
Another way to think about this is through the concept of a truncated distribution. If
effect sizes are only reported if the p-value is statistically significant, then we only have access
to effect sizes that are larger than some minimal value (S. F. Anderson et al., 2017; Taylor
& Muller, 1996). In the calculator above only effects larger than d = 0.4 can be significant,
so all effect sizes below this threshold are censored, and only effect sizes in the gray part of
the distribution will be available to researchers. Without the lower part of the effect size
distribution effect sizes will on average be inflated.
154

<!-- p.165 -->
6.9. Why Effect Sizes Selected for Significance are Inflated
Estimates based on samples from the population will show variability. The larger the
sample, the closer our estimates will be to the true population values, as explained in the
next chapter on confidence intervals. Sometimes we will observe larger estimates than the
population value, and sometimes we will observe smaller values. As long as we have an
unbiased collection of effect size estimates, combining effect sizes estimates through a meta-
analysis can increase the accuracy of the estimate. Regrettably, the scientific literature is
often biased. It is specifically common that statistically significant studies are published (e.g.,
studies with p values smaller than 0.05) while studies with p values larger than 0.05 remain
unpublished (Franco et al., 2014; Sterling, 1959). Instead of having access to all effect sizes,
anyone reading the literature only has access to effects that passed a significance filter. This
will introduce systematic bias in our effect size estimates.
To explain how selection for significance introduces bias, it is useful to understand the
concept of a truncated or censored distribution. If we want to measure the average length of
people in The Netherlands we would collect a representative sample of individuals, measure
how tall they are, and compute the average score. If we collect sufficient data the estimate will
be close to the true value in the population. However, if we collect data from participants
who are on a theme park ride where people need to be at least 150 centimeters tall to enter,
the mean we compute is based on a truncated distribution where only individuals taller
than 150 cm are included. Smaller individuals are missing. Imagine we have measured the
height of two individuals in the theme park ride, and they are 164 and 184 cm tall. Their
average height is (164+184)/2 = 174 cm. Outside the entrance of the theme park ride is
one individual who is 144 cm tall. Had we measured this individual as well, our estimate
of the average length would be (144+164+184)/3 = 164 cm. Removing low values from a
distribution will lead to overestimation of the true value. Removing high values would lead
to underestimation of the true value.
The scientific literature suffers from publication bias. Non-significant test results – based
on whether a p value is smaller than 0.05 or not – are often less likely to be published. When
an effect size estimate is 0 the p value is 1. The further removed effect sizes are from 0, the
smaller the p value. All else equal (e.g., studies have the same sample size, and measures have
the same distribution and variability) if results are selected for statistical significance (e.g.,
p < .05) they are also selected for larger effect sizes. As small effect sizes will be observed
with their corresponding probabilities, their absence will inflate effect size estimates. Every
study in the scientific literature provides it’s own estimate of the true effect size, just as every
individual provides it’s own estimate of the average height of people in a country. When
these estimates are combined – as happens in meta-analyses in the scientific literature – the
meta-analytic effect size estimate will be biased (or systematically different from the true
population value) whenever the distribution is truncated. To achieve unbiased estimates of
population values when combining individual studies in the scientific literature in meta-
analyses researchers need access to the complete distribution of values – or all studies that
are performed, regardless of whether they yielded a p value above or below 0.05.
In the interactive calculator below we see a distribution centered at an effect size of Cohen’s
d = 0.5 for a two-sided t-test with 50 observations in each independent condition. Given
155

<!-- p.166 -->
Chapter 6. Effect Sizes
an alpha level of 0.05 in this test only effect sizes larger than d = 0.4 will be statistically
significant (i.e., all observed effect sizes in the grey area). The threshold for which observed
effect sizes will be statistically significant is determined by the sample size and the alpha level
(and not influenced by the true effect size). Play around with the values in the calculator
to confirm this. The white area under the curve illustrates Type 2 errors – non-significant
results that will be observed if the alternative hypothesis is true.
An interactive Cohen’s d distribution calculator is available in the online version of this book.
If researchers only have access to the effect sizes estimates in the grey area – a truncated
distribution where non-significant results are removed – a weighted average effect size from
only these studies will be upwardly biased.
We can see this in the two forest plots visualizing meta-analyses in Figure 6.9. In the top
meta-analysis all 5 studies are included, even though study C and D yield non-significant
results (as can be seen from the fact that the 95% CI overlaps with 0). The estimated effect
size based on all 5 studies is d = 0.4. In the bottom meta-analysis the two non-significant
studies are removed - as would happen when there is publication bias. Without these two
studies the estimated effect size in the meta-analysis, d = 0.5, is inflated. The extent to which
meta-analyses are inflated depends on the true effect size and the sample size of the studies.
156

<!-- p.167 -->
6.9. Why Effect Sizes Selected for Significance are Inflated
Random−Effects Model
−0.2
0.1
0.4
0.7
1
Cohen's d
E
D
C
B
A
0.53 [ 0.18, 0.88]
0.31 [−0.05, 0.67]
0.22 [−0.13, 0.57]
0.45 [ 0.06, 0.84]
0.52 [ 0.14, 0.90]
0.40 [ 0.24, 0.56]
Study
Estimate [95% CI]
Random−Effects Model
−0.2
0.1
0.4
0.7
1
Cohen's d
E
B
A
0.53 [0.18, 0.88]
0.45 [0.06, 0.84]
0.52 [0.14, 0.90]
0.50 [0.29, 0.72]
Study
Estimate [95% CI]
Figure 6.9: Two forest plots, the top with all studies reported, the bottom only reporting
statistically significant effects.
157

<!-- p.168 -->
Chapter 6. Effect Sizes
The inflation will be greater the larger the part of the distribution is truncated, and the
closer the true population effect size is to 0. In our example about the height of individuals
the inflation would be greater had we truncated the distribution by removing everyone
smaller than 170 cm instead of 150 cm. If the true average height of individuals was 194 cm,
removing the few people that are expected to be smaller than 150 (based on the assumption
of normally distributed data) would have less of an effect on how much our estimate is
inflated than when the true average height was 150 cm, in which case we would remove 50%
of individuals. In statistical tests where results are selected for significance at a 5% alpha level
more data will be removed if the true effect size is smaller, but also when the sample size is
smaller. If the sample size is smaller, statistical power is lower, and more of the values in the
distribution (those closest to 0) will be non-significant.
Any single estimate of a population value will vary around the true population value. The
effect size estimate from a single study can be smaller than the true effect size, even if studies
have been selected for significance. For example, it is possible that the true effect size is 0.5,
you have observed an effect size of 0.45, but only effect sizes smaller than 0.4 are truncated
when selecting studies based on statistical significance (as in the figure above). At the same
time, this single effect size estimate of 0.45 is inflated. What inflates the effect size is the
long-run procedure used to generate the value. In the long run effect sizes estimates based
on a procedure where estimates are selected for significance will be upwardly biased. This
means that a single observed effect size of d = 0.45 will be inflated if it is generated based
on a procedure where all non-significant effects are truncated, but it will be unbiased if it is
generated based on a distribution where all observed effect sizes are reported, regardless of
whether they are significant or not. This also means that a single researcher can not guarantee
that the effect sizes they contribute to a literature will contribute to an unbiased effect sizes
estimate: There needs to be a system in place where all researchers report all observed effect
sizes to prevent bias. An alternative is to not have to rely on other researchers, and collect
sufficient data in a single study to have a highly accurate effect size estimate. Multi-lab
replication studies are an example of such an approach, where dozens of researchers collect
a large number (up to thousands) of observations.
The most extreme consequence of the inflation of effect size estimates occurs when the true
effect size in the population is 0, but due to selection of statistically significant results, only
significant effects in the expected direction are published. Note that if all significant results
are published (and not only effect sizes in the expected direction) 2.5% of Type 1 error rates
will be in the positive direction, and 2.5% will be in the negative direction, and the average
effect size would be actually be 0. Thus, as long as the true effect size is exactly 0, and all
Type 1 errors are published, the effect size estimate would be unbiased. In practice, we see
scientists often do not simply publish all results, but only statistically significant results in
the desired direction. An example of this is the literature on ego-depletion, where hundreds
of studies were published, most showing statistically significant effects, but unbiased large
scale replication studies revealed effect sizes of 0 (Hagger et al., 2016; Vohs et al., 2021).
What can be done about the problem of biased effect sizes estimates if we mainly have access
to the studies that passed a significance filter? Statisticians have developed approaches to
158

<!-- p.169 -->
6.10. The Minimal Statistically Detectable Effect
adjust biased effect size estimates by taking a truncated distribution into account (Taylor &
Muller, 1996). This approach has recently been implemented in R (S. F. Anderson et al.,
2017). Implementing this approach in practice is difficult, because we never know for sure
if an effect size estimate is biased, and if it is biased, how much bias there is. Furthermore,
selection based on significance is only one form of bias, whereas researchers who selectively
report significant results may engage in additional problematic research practices, such as
selectively reporting results, which are not accounted for in the adjustment. Nevertheless, it
can be used as a more conservative approach to estimate effect sizes in a biased literature.
Other researchers have referred to this problem as a Type M error (Gelman & Carlin, 2014)
and have suggested that researchers always report the average inflation factor of effect sizes.
I do not believe this approach is useful. The Type M error is not an error, but a bias in
estimation, and it is more informative to compute the adjusted estimate based on a truncated
distribution as proposed by Taylor and Muller (1996), than to compute the average inflation
for a specific study design. If effects are on average inflated by a factor of 1.3 (the Type M
error)itdoesnotmeanthat theobservedeffectsizeisinflatedbythisfactor, andthetruncated
effect sizes estimator by Taylor and Muller will provide researchers with an actual estimate
based on their observed effect size. Type M errors might have a function in education, but
they are not useful for scientists.
Of course the real solution to bias in effect size estimates due to significance filters that lead to
truncated or censored distributions is to stop selectively reporting results. Designing highly
informative studies that have high power to both reject the null, as a smallest effect size of
interest in an equivalence test, is a good starting point. Publishing research as Registered
Reports is even better. Eventually, if we do not solve this problem ourselves, it is likely that
we will face external regulatory actions that force us to include all studies that have received
ethical review board approval to a public registry, and update the registration with the effect
size estimate, as is done for clinical trials.
6.10 The Minimal Statistically Detectable Effect
Given any alpha level and sample size it is possible to directly compute the minimal statis-
tically detectable effect, or the critical effect size, which is the smallest effect size that, if
observed, would be statistically significant given a specified alpha level and sample size (A.
Perugini et al., 2025). As explained in the previous section, if researchers selectively have
access to only significant results, all effect sizes should be larger than the minimal statistically
detectable effect, and the average effect size estimate will be upwardly inflated. For any
critical t value (e.g., t = 1.96 for 𝛼= 0.05, for large sample sizes) we can compute a critical
mean difference (Phillips et al., 2001), or a critical standardized effect size. For a two-sided
independent t test the critical mean difference is:
𝑀𝑐𝑟𝑖𝑡= 𝑡𝑐𝑟𝑖𝑡√
𝑠𝑑2
1
𝑛1
+ 𝑠𝑑2
2
𝑛2
159
