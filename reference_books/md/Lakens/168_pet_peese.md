# Bias detection > PET-PEESE

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 380-382. Cite as [Lakens/168_pet_peese.md p.N].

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

<!-- p.381 -->
12.4. PET-PEESE
performs well if studies have a range from 15 to 200 participants in each group – which
is not typical for most research areas in psychology). Meta-regression techniques try to
estimate the population effect size if precision was perfect (so when the standard error =
0).
One meta-regression technique is known as PET-PEESE (Stanley et al., 2017; Stanley &
Doucouliagos, 2014). It consists of a ‘precision-effect-test’ (PET) which can be used in a
Neyman-Pearson hypothesis testing framework to test whether the meta-regression estimate
can reject an effect size of 0 based on the 95% CI around the PET estimate at the intercept
SE = 0. Note that when the confidence interval is very wide due to a small number of
observations, this test might have low power, and have an a-priori low probability of rejecting
the null effect. The estimated effect size for PET is calculated with: 𝑑= 𝛽0 +𝛽1𝑆𝐸𝑖+𝑢𝑖where
d is the estimated effect size, SE is the standard error, and the equation is estimated using
weighted least squares (WLS), with 1/SE2i as the weights. The PET estimate underestimates
the effect size when there is a true effect. Therefore, the PET-PEESE procedure recommends
first using PET to test whether the null can be rejected, and if so, then the ‘precision-effect
estimate with standard error’ (PEESE) should be used to estimate the meta-analytic effect
size. In PEESE, the standard error (used in PET) is replaced by the variance (i.e., the standard
error squared), which Stanley & Doucouliagos (2014) find reduces the bias of the estimated
meta-regression intercept.
PET-PEESE has limitations, as all bias detection techniques have. The biggest limitations
are that it does not work well when there are few studies, all the studies in a meta-analysis
have small sample sizes, or when there is large heterogeneity in the meta-analysis (Stanley
et al., 2017). When these situations apply (and they will in practice), PET-PEESE might
not be a good approach. Furthermore, there are some situations where there might be a
correlation between sample size and precision, which in practice will often be linked to
heterogeneity in the effect sizes included in a meta-analysis. For example, if true effects are
different across studies, and people perform power analyses with accurate information about
the expected true effect size, large effect sizes in a meta-analysis will have small sample sizes,
and small effects will have large sample sizes. Meta-regression is, like normal regression, a
way to test for an association, but you need to think about the causal mechanism behind
the association.
Let’s explore how PET-PEESE meta-regression attempts to give us an unbiased effect size
estimate, under specific assumptions of how publication bias is caused. In we once again see
the funnel plot, now complemented with 2 additional lines through the plots. The vertical
line at d = 0.27 is the meta-analytic effect size estimate, which is upwardly biased because we
are averaging over statistically significant studies only. There are 2 additional lines, which
are the meta-regression lines for PET-PEESE based on the formulas detailed previously.
The straight diagonal line gives us the PET estimate at a SE of 0 (an infinite sample, at the
top of the plot), indicated by the circle. The dotted line around this PET estimate is the
95% confidence interval for the estimate. In this case, the 95% CI contains 0, which means
that based on the PET estimate of d = 0.02, we cannot reject a meta-analytic effect size of
0. Note that even with 100 studies, the 95% CI is quite wide. Meta-regression is, just like
371

<!-- p.382 -->
Chapter 12. Bias detection
normal regression, only as accurate as the data we have. This is one limitation of PET-PEESE
meta-regression: With small numbers of studies in the meta-analysis, it has low accuracy. If
we had been able to reject the null based on the PET estimate, we would then have used the
PEESE estimate (indicated by the diamond shape) of d = 0.17 for the meta-analytic effect
size, corrected for bias (while never knowing whether the model underlying the PEESE
estimate corresponded to the true bias generating mechanisms in the meta-analysis, and
thus if the meta-analytic estimate was accurate).
FE d = 0.27 PET d = 0 PEESE d = 0.16
Standardized Mean Difference
Standard Error
0.296
0.148
0
−0.5
0
0.5
Figure 12.10: Funnel plot with PETPEESE regression lines.
12.5 P-value meta-analysis
In addition to a meta-analysis of effect sizes, it is possible to perform a meta-analysis of
p-values. The first of such approaches is known as the Fisher’s combined probability test,
and more recent bias detection tests such as p-curve analysis (Simonsohn et al., 2014) and
p-uniform* (Aert & Assen, 2018) build on this idea. These two techniques are an example
of selection model approaches to test and adjust for meta-analysis (Iyengar & Greenhouse,
1988), where a model about the data generating process of the effect sizes is combined with
a selection model of how publication bias impacts which effect sizes become part of the
scientific literature. An example of a data generating process would be that results of studies
are generated by statistical tests where all test assumptions are met, and the studies have
some average power. A selection model might be that all studies are published, as long as
they are statistically significant at an alpha level of 0.05.
372
