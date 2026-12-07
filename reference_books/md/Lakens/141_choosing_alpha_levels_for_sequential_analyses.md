# Sequential Analysis > Choosing alpha levels for sequential analyses.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 297-298. Cite as [Lakens/141_choosing_alpha_levels_for_sequential_analyses.md p.N].

<!-- p.297 -->
10.1. Choosing alpha levels for sequential analyses.
up to a specific point; that is, you look after 50, 100, and 150 observations, and analyze
all the data that has been collected up to that point. After 50 and 100 observations we
perform an interim analysis, and after 150 observations we perform the final analysis,
after which we always stop. Not all looks have to occur in practice. If the analysis reveals
a statistically significant result at look 1, data collection can be terminated. We can stop
because we reject 𝐻0 (e.g., in a null hypothesis significance test), or because we reject 𝐻1
(e.g., in an equivalence test). We can also stop for curtailment or for futility: It is either
impossible, or very unlikely for the final analysis to yield p < alpha. The overall alpha level
in a sequential design differs from the alpha level at each look. For example, if we want an
overall Type I error rate of 5% for a two-sided test with 3 looks, the alpha level for each look
could be 0.0221 (if we decide to use the correction for the alpha level proposed by Pocock
(1977)). In this chapter we will focus on group sequential designs, where data is collected
in multiple groups, but other sequential approaches exist, as explained in the chapter on
sample size justification.
10.1 Choosing alpha levels for sequential analyses.
If one would analyze the data at multiple looks without correcting the alpha level, the Type
1 error rate would inflate (Armitage et al., 1969). As Armitage and colleagues show, with
equally spaced looks, the alpha level inflates to 0.142 after 5 looks, 0.374 after 100 looks,
and 0.530 after 1000 looks. Looking at the data twice is conceptually similar to deciding if a
result is significant if one of two dependent variables shows a statistically significant effect.
However, an important difference is that in the case of sequential analyses the multiple tests
are not independent, but dependent. A test at look 2 combines the old data collected at
look 1 with the new data at look 2. This means the Type 1 error rate inflates less quickly
compared to independent tests, and we will see below this enables more efficient and flexible
solutions to controlling error rates.
When controlling the Type 1 error rate in sequential analyses, a decision needs to be made
about how to spend the alpha level across all looks at the data. For example, when a researcher
plans a study with one interim look and one final look at the data, boundary critical Z-values
need to be set for the first look (at n out of N observations) and the second look (at N
observations). These two critical values, 𝑐1 and 𝑐2 (for the first and the second analysis) need
to be chosen such that the overall probability (Pr) that the null hypothesis is rejected – when
in the first analysis the observed Z-score is larger than the critical value for the first look, 𝑍𝑛
≥𝑐1, and (if we did not reject the hypothesis in the first analysis, so 𝑍𝑛< 𝑐1, and we continue
data collection) when in the second analysis the observed Z-score is larger than the critical
value for the second look, 𝑍𝑁≥𝑐2 – equals the desired overall alpha level when the null
hypothesis is true. In formal terms, for a directional test:
𝑃𝑟{𝑍𝑛≥𝑐1} + 𝑃𝑟{𝑍𝑛< 𝑐1, 𝑍𝑁≥𝑐2} = 𝛼
287

<!-- p.298 -->
Chapter 10. Sequential Analysis
With more than one interim analysis, additional critical values have to be determined follow-
ing the same rationale. If you combine multiple looks at the data with multiple comparisons,
you would correct the alpha level twice, once for multiple comparisons, and then for multi-
ple looks. Because the alpha level is corrected, it does not matter which statistical test you
perform at each look, all that matters is that the p-value is compared to the corrected alpha
level. The corrections discussed below are valid for any design where the data is normally
distributed, and where each group of observations is independent of the previous group.
10.2 The Pocock correction
The first decision researchers need to make is how they want to correct the Type I error rate
across looks. Four common approaches are the Pocock correction, the O’Brien-Fleming
correction, the Haybittle & Peto correction, and the Wang and Tsiatis approach. Users are
also free to specify their own preferred way to spend the alpha level across looks.
The Pocock correction is the simplest way to correct the alpha level for multiple looks.
Conceptually, it is very similar to the Bonferroni correction. The Pocock correction has
been created such that the alpha level is identical for each look at the data, resulting in
constant critical values (expressed as z values) 𝑢𝑘= 𝑐to reject the null hypothesis, 𝐻0, at look
𝑘. The following code uses the package rpact to design a study for a sequential analysis:
library(rpact)
design <- getDesignGroupSequential(
kMax = 2,
typeOfDesign = "P",
sided = 2,
alpha = 0.05,
beta = 0.1
)
print(summary(design))
Design parameters and output of group sequential design
User defined parameters
• Type of design: Pocock
• Maximum number of stages: 2
• Stages: 1, 2
• Information rates: 0.500, 1.000
• Significance level: 0.0500
• Type II error rate: 0.1000
• Test: two-sided
Derived from user defined parameters
288
