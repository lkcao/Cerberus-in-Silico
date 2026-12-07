# Bias detection > Trim and Fill

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 379-380. Cite as [Lakens/167_trim_and_fill.md p.N].

<!-- p.379 -->
12.3. Trim and Fill
When there is publication bias because researchers only publish statistically significant
results (p < 𝛼), and you calculate the effect size in a meta-analysis, the meta-analytic effect
size estimate is higher when there is publication bias (where researchers publish only effects
with p < 𝛼) compared to when there is no publication bias. This is because publication
bias filters out the smaller (non-significant) effect sizes. which are then not included in the
computation of the meta-analytic effect size. This leads to a meta-analytic effect size estimate
that is larger than the true population effect size. With strong publication bias, we know
the meta-analytic effect size is inflated, but we don’t know by how much. The true effect
size could just be a bit smaller, but the true effect size could also be 0, such as in the case of
the ego-depletion literature.
12.3 Trim and Fill
Trim and fill is a technique that aims to augment a dataset by adding hypothetical ‘missing’
studies (that may be in the ‘file-drawer’). The procedure starts by removing (‘trimming’)
small studies that bias the meta-analytic effect size, then estimates the true effect size, and
ends with ‘filling’ in a funnel plot with studies that are assumed to be missing due to
publication bias. In the Figure 12.9, you can see the same funnel plot as above, but now
with added hypothetical studies (the unfilled circles which represent ‘imputed’ studies). If
you look closely, you’ll see these points each have a mirror image on the opposite side of
the meta-analytic effect size estimate (this is clearest in the lower half of the funnel plot). If
we examine the result of the meta-analysis that includes these imputed studies, we see that
trim and fill successfully alerts us to the fact that the meta-analysis is biased (if not, it would
not add imputed studies) but it fails miserably in correcting the effect size estimate. In the
funnel plot, we see the original (biased) effect size estimate indicated by the triangle, and the
meta-analytic effect size estimate adjusted with the trim-and-fill method (indicated by the
black circle). We see the meta-analytic effect size estimate is a bit lower, but given that the
true effect size in the simulation was 0, the adjustment is clearly not sufficient.
369

<!-- p.380 -->
Chapter 12. Bias detection
Standardized Mean Difference
Standard Error
0.296
0.148
0
−0.5
0
0.5
Figure 12.9: Funnel plot with assumed missing effects added through trim-and-fill.
Trim-and-fill is not very good under many realistic publication bias scenarios. The method
is criticized for its reliance on the strong assumption of symmetry in the funnel plot. When
publication bias is based on the p-value of the study (arguably the most important source of
publication bias in many fields) the trim-and-fill method does not perform well enough to
yield a corrected meta-analytic effect size estimate that is close to the true effect size (Peters et
al., 2007; Terrin et al., 2003). When the assumptions are met, it can be used as a sensitivity
analysis. Researchers should not report the trim-and-fill corrected effect size estimate as
a realistic estimate of the unbiased effect size. If other bias-detection tests (like p-curve
or z-curve discussed below) have already indicated the presence of bias, the trim-and-fill
procedure might not provide additional insights.
12.4 PET-PEESE
A novel class of solutions to publication bias is meta-regression. Instead of plotting a line
through individual data-points, in meta-regression a line is plotted through data points that
each represent a study. As with normal regression, the more data meta-regression is based on,
the more precise the estimate is and, therefore, the more studies in a meta-analysis, the better
meta-regression will work in practice. If the number of studies is small, all bias detection tests
lose power, and this is something that one should keep in mind when using meta-regression.
Furthermore, regression requires sufficient variation in the data, which in the case of meta-
regression means a wide range of sample sizes (recommendations indicate meta-regression
370
