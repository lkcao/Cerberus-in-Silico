# Bias detection > Test Yourself

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 390-396. Cite as [Lakens/171_test_yourself.md p.N].

<!-- p.390 -->
Chapter 12. Bias detection
statistically from the observed discovery rate, as indicated by the fact that the confidence
interval of the EDR does not overlap with the ODR of 0.96. This means there is clear
indication of selection bias based on the z-curve analysis. The expected replicability rate for
these studies is only 0.052, which is in line with the expectation that we will only observe
5% Type 1 errors, as there was no true effect in this simulation. Thus, even though we only
entered significant p-values, z-curve analysis correctly suggests that we should not expect
these results to replicate at a higher frequency than the Type 1 error rate.
12.6 Conclusion
Publication bias is a big problem in science. It is present in almost all meta-analyses per-
formed on the primary hypothesis test in scientific articles, because these articles are much
more likely to be submitted and accepted for publication if the primary hypothesis test is
statistically significant. Meta-analytic effect size estimates that are not adjusted for bias will
almost always overestimate the true effect size, and bias-adjusted effect sizes might still be
misleading. Having messed up the scientific literature through publication bias, there is no
way for us to know whether we are computing accurate meta-analytic effect sizes estimates
from the literature. Publication bias inflates the effect size estimate to an unknown extent,
and there have already have been several cases where the true effect size turned out to be zero.
The publication bias tests in this chapter might not provide certainty about the unbiased
effect size, but they can function as a red flag to indicate when bias is present, and provide
adjusted estimates that, if the underlying model of publication bias is correct, might well be
closer to the truth.
There is a lot of activity in the literature on tests for publication bias. There are many
different tests, and you need to carefully check the assumptions of each test before applying
it. Most tests don’t work well when there is large heterogeneity, and heterogeneity is quite
likely. A meta-analysis should always examine whether there is publication bias, preferably
using multiple publication bias tests, and therefore it is useful to not just code effect sizes,
but also code test statistics or p-values. None of the bias detection techniques discussed
in this chapter will be a silver bullet, but they will be better than naively interpreting the
uncorrected effect size estimate from the meta-analysis.
Foranotheropeneducationalresourceontestsforpublicationbias, seeDoingMeta-Analysis
in R.
12.7 Test Yourself
Q1: What happens when there is publication bias because researchers only publish statisti-
cally significant results (p < 𝛼), and you calculate the effect size in a meta-analysis?
380

<!-- p.391 -->
12.7. Test Yourself
• (A) The meta-analytic effect size estimate is identical whether there is publication
bias (where researchers publish only effects with p < 𝑎𝑙𝑝ℎ𝑎) or no publication
bias.
•
(B) The meta-analytic effect size estimate is closer to the true effect size when
there is publication bias (where researchers publish only effects with p < 𝑎𝑙𝑝ℎ𝑎)
compared to when there is no publication bias.
• (C) The meta-analytic effect size estimate is inflated when there is publication bias
(where researchers publish only effects with p < 𝑎𝑙𝑝ℎ𝑎) compared to when there
is no publication bias.
• (D) The meta-analytic effect size estimate is lower when there is publication bias
(where researchers publish only effects with p < 𝑎𝑙𝑝ℎ𝑎) compared to when there
is no publication bias.
Q2: The forest plot in the figure below looks quite peculiar. What do you notice?
Random−Effects Model
0
0.5
1
1.5
Standardized Mean Difference
Study 10
Study 9
Study 8
Study 7
Study 6
Study 5
Study 4
Study 3
Study 2
Study 1
0.29 [0.09, 0.50]
0.44 [0.03, 0.86]
0.50 [0.09, 0.91]
0.27 [0.00, 0.53]
0.37 [0.06, 0.67]
0.31 [0.07, 0.55]
0.68 [0.06, 1.30]
0.34 [0.03, 0.66]
0.36 [0.03, 0.70]
0.30 [0.00, 0.59]
0.34 [0.24, 0.43]
Study
SMD [95% CI]
• (A) All effect sizes are quite similar, suggesting large sample sizes and highly accurate
effect size measures.
•
(B) The studies look as if they were designed based on perfect a-priori power
analyses, all yielding just significant results.
381

<!-- p.392 -->
Chapter 12. Bias detection
• (C) The studies have confidence intervals that only just fail to include 0, suggesting
most studies are only just statistically significant. This suggests publication bias.
• (D) All effects are in the same direction, which suggests that one-sided tests have
been performed, even though these might not have been preregistered.
Q3: Which statement is true?
• (A) With extreme publication bias, all individual studies in a literature can be
significant, but the standard errors are so large that the meta-analytic effect size
estimate is not significantly different from 0.
•
(B) With extreme publication bias, all individual studies in a literature can be
significant, but the meta-analytic effect size estimate will be severely inflated,
giving the impression there is overwhelming support for 𝐻1 when actually the
true effect size is either small, or even 0.
• (C) With extreme publication bias, all individual studies are significant, but
meta-analytic effect size estimates are automatically corrected for publication
bias in most statistical packages, and the meta-analytic effect size estimate is
therefore quite reliable.
• (D) Regardless of whether there is publication bias, the meta-analytic effect size
estimate is severely biased, and it should never be considered a reliable estimate
of the population.
Q4: Which statement is true based on the plot below, visualizing a PET-PEESE meta-
regression?
382

<!-- p.393 -->
12.7. Test Yourself
FE d = 0.34 PET d = 0.08 PEESE d = 0.23
Standardized Mean Difference
Standard Error
0.317
0.159
0
−0.5
0
0.5
Figure 12.15: Funnel plot with PETPEESE regression lines for the same studies as in Q2.
• (A) Using PET-PEESE meta-regression we can show that the true effect size is d = 0
(based on the PET estimate).
•
(B) Using PET-PEESE meta-regression we can show that the true effect size is d = r
round(PEESE$b[1],2) (based on the PEESE estimate).
• (C) Using PET-PEESE meta-regression we can show that the true effect size is d =
r round(result.biased$b, 2) (based on the normal meta-analytic effect size
estimate).
• (D) The small sample size (10 studies) means PET has very low power to reject
the null, and therefore it is not a reliable indicator of bias - but there might be
reason to worry.
Q5: Take a look at the figure and output table of the p-curve app below, which gives the
results for the studies in Q2. Which interpretation of the output is correct?
383

<!-- p.394 -->
Chapter 12. Bias detection
Figure 12.16: Result of the p-curve analysis of the biased studies in Q2.
• (A) Based on the continuous Stouffer’s test for the full p-curve, we cannot reject a
p-value distribution expected under 𝐻0, and we can reject a p-value distribution
as expected if 𝐻1 is true and studies had 33% power.
•
(B) Based on the continuous Stouffer’s test for the full p-curve, we can conclude
the observed p-value distribution is not skewed enough to be interpreted as the
presence of a true effect size, therefore the theory used to deduce these studies is
incorrect.
• (C) Based on the continuous Stouffer’s test for the full p-curve, we can conclude
the observed p-value distribution is skewed enough to be interpreted in line
with a p-value distribution as expected if 𝐻1 is true and studies had 33% power.
384

<!-- p.395 -->
12.7. Test Yourself
• (D) Based on the continuous Stouffer’s test for the full p-curve, we can conclude
the observed p-value distribution is flatter than we would expect if the studies
had 33% power, and therefore, we can conclude these studies are based on
fabricated data.
Q6: The true effect size in the studies simulated in Q2 is 0 - there is no true effect. Which
statement about the z-curve analysis below is true?
z−curve (EM via EM)
z−scores
Density
0
1
2
3
4
5
6
0.0
0.5
1.0
1.5
2.0
2.5
Range: 1.99 to 2.83
10 tests, 10 significant
Observed discovery rate
1.00  95% CI [0.66 ,1.00
Expected discovery rate
0.05  95% CI [0.05 ,0.10
Expected replicability ra
0.03  95% CI [0.03 ,0.06
Figure 12.17: Result of the z-curve analysis of the biased studies in Q2.
• (A) The expected discovery rate and the expected replicability rate are both
statistically significant, and therefore we can expect the observed effects to
successfully replicate in future studies.
•
(B) Despite the fact that the average observed power (the observed discovery rate) is
100%, z-curve correctly predicts the expected replicability rate (which is 5%, as
only Type 1 errors will be statistically significant).
• (C) Z-curve is not able to find an indication of bias, as the expected discovery rate
and the expected replicability rate do not differ from each other statistically.
• (D) Although the observed discovery rate is 1 (indicating an observed power of
100%) the confidence interval ranges from 0.66 to 1, which indicates that the
studies could have a lower but more realistic power, and the fact that 100% of
385

<!-- p.396 -->
Chapter 12. Bias detection
the results were significant could have happened by chance.
Q7: We did not yet perform a trim and fill analysis, and given the analyses above (e.g., the
z-curve analysis), which statement is true?
• (A) The trim-and-fill method would most likely not indicate any missing studies to
'fill'.
•
(B) The trim-and-fill method has known low power to detect bias, and would
contradict the z-curve or p-curve analysis reported above.
• (C) The trim-and-fill analysis would indicate bias, but so did the p-curve and
z-curve analysis, and the adjusted effect size estimate by trim-and-fill does not
adequately correct for bias, so the analysis would not add anything.
• (D) The trim-and-fill method provides a reliable estimate of the true effect size,
which is not provided by any of the other methods discussed so far, and
therefore it should be reported alongside other bias detection tests.
Q8: Publication bias is defined as the practice of selectively submitting and publishing
scientific research. Throughout this chapter, we have focused on selectively submitting
significant results. Can you think of a research line or a research question where researchers
might prefer to selectively publish non-significant results?
12.7.1 Open Questions
1. What is the idea behind the GRIM test?
2. What is the definition of ‘publication bias’?
3. What is the file-drawer problem?
4. In a funnel plot, what is true for studies that fall inside the funnel (when it is centered
on 0)?
5. What is true for the trim-and-fill approach with respect to its ability to detect and
correct effect size estimates?
6. When using the PET-PEESE approach, what is important to consider when the
meta-analysis has a small number of studies?
7. What conclusions can we draw from the 2 tests that are reported in a p-curve analysis?
386
