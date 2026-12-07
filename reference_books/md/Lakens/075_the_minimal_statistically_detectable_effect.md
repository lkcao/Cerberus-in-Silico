# Effect Sizes > The Minimal Statistically Detectable Effect

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 169-171. Cite as [Lakens/075_the_minimal_statistically_detectable_effect.md p.N].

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

<!-- p.170 -->
Chapter 6. Effect Sizes
and the corresponding critical standardized mean difference is:
𝑑𝑐𝑟𝑖𝑡= 𝑡𝑐𝑟𝑖𝑡√
1
𝑛1
+ 1
𝑛2
G*Power provides the critical test statistic (such as the critical t value) when performing a
power analysis. For example, Figure 6.10 shows that for a correlation based on a two-sided
test, with 𝛼= 0.05, and N = 30, only effects larger than r = 0.361 or smaller than r = -0.361
can be statistically significant. This reveals that when the sample size is relatively small, the
observed effect needs to be quite substantial to be statistically significant.
160

<!-- p.171 -->
6.10. The Minimal Statistically Detectable Effect
Figure 6.10: The critical correlation of a test based on a total sample size of 30 and alpha =
0.05 calculated in G*Power.
It is important to realize that due to random variation each study has a probability to yield
effects larger than the critical effect size, even if the true effect size is small (or even when the
true effect size is 0, in which case each significant effect is a Type I error). At the same time,
researchers often do not want to perform an experiment where effects they are interested in
can not even become statistically significant, which is why it can be useful to compute the
minimal statistically significant effect as part of a sample size justification.
161
