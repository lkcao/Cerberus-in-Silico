# Sample Size Justification > Using an Estimate from a Previous Study

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 222-226. Cite as [Lakens/106_using_an_estimate_from_a_previous_study.md p.N].

<!-- p.222 -->
Chapter 8. Sample Size Justification
the meta-analyzed studies and the planned study, with respect to the manipulation, the
measure, the population, and any other relevant variables.
Second, researchers should check whether the effect sizes reported in the meta-analysis
are homogeneous. If there is substantial heterogeinity in the meta-analytic effect sizes, it
means not all included studies can be expected to have the same true effect size estimate.
A meta-analytic estimate should be used based on the subset of studies that most closely
represent the planned study. Note that heterogeneity remains a possibility (even direct
replication studies can show heterogeneity when unmeasured variables moderate the effect
size in each sample (Kenny & Judd, 2019; Olsson-Collentine et al., 2020)), so the main
goal of selecting similar studies is to use existing data to increase the probability that your
expectation is accurate, without guaranteeing it will be.
Third, the meta-analytic effect size estimate should not be biased. Check if the bias detection
tests that are reported in the meta-analysis are state-of-the-art, or perform multiple bias
detection tests yourself (Carter et al., 2019), and consider bias corrected effect size estimates
(even though these estimates might still be biased, and do not necessarily reflect the true
population effect size).
Table 8.5: Overview of recommendations when justifying the use of a meta-analytic effect
size estimate for a power analysis.
What to take into account
How to take it into account?
Are the studies in the meta-analysis similar?
Are the studies in the meta-analyses very
similar in design, measures, and the
population to the study you are planning?
Evaluate the generalizability of the effect size
estimate to your study.
Are the studies in the meta-analysis
homogeneous?
Is there heterogeneity in the meta-analysis?
If so, use the meta-analytic effect size
estimate of the most relevant homogenous
subsample.
Is the effect size estimate unbiased?
Did the original study report bias detection
tests, and was there bias? If so, it might be
wise to use a more conservative effect size
estimate, based on bias correction
techniques while acknowledging these
corrected effect size estimates might not
represent the true meta-analytic effect size
estimate.
212

<!-- p.223 -->
8.15. Using an Estimate from a Previous Study
8.15 Using an Estimate from a Previous Study
If a meta-analysis is not available, researchers often rely on an effect size from a previous
study in an a-priori power analysis. The first issue that requires careful attention is whether
the two studies are sufficiently similar. Just as when using an effect size estimate from a
meta-analysis, researchers should consider if there are differences between the studies in
terms of the population, the design, the manipulations, the measures, or other factors that
should lead one to expect a different effect size. For example, intra-individual reaction time
variability increases with age, and therefore a study performed on older participants should
expect a smaller standardized effect size than a study performed on younger participants.
If an earlier study used a very strong manipulation, and you plan to use a more subtle
manipulation, a smaller effect size should be expected. Finally, effect sizes do not generalize
to studies with different designs. For example, the effect size for a comparison between two
groups is most often not similar to the effect size for an interaction in a follow-up study
where a second factor is added to the original design (Lakens & Caldwell, 2021).
Even if a study is sufficiently similar, statisticians have warned against using effect size
estimates from small pilot studies in power analyses. Leon, Davis, and Kraemer (2011)
write:
Contrary to tradition, a pilot study does not provide a meaningful ef-
fect size estimate for planning subsequent studies due to the imprecision
inherent in data from small samples.
The two main reasons researchers should be careful when using effect sizes from studies in
the published literature in power analyses is that effect size estimates from studies can differ
from the true population effect size due to random variation, and that publication bias
inflates effect sizes. Figure 8.5 shows the distribution for 𝜂2
𝑝for a study with three conditions
with 25 participants in each condition when the null hypothesis is true (dotted grey curve)
and when there is a ‘medium’ true effect of 𝜂2
𝑝= 0.0588 [solid black curve; Richardson
(2011)]. As in Figure 8.4 the critical effect size is indicated, which shows observed effects
smaller than 𝜂2
𝑝= 0.08 will not be significant with the given sample size. If the null hypothesis
is true, effects larger than 𝜂2
𝑝= 0.08 will be a Type I error (the dark grey area), and when the
alternative hypothesis is true effects smaller than 𝜂2
𝑝= 0.08 will be a Type II error (light grey
area). It is clear all significant effects are larger than the true effect size (𝜂2
𝑝= 0.0588), so power
analyses based on a significant finding (e.g., because only significant results are published in
the literature) will be based on an overestimate of the true effect size, introducing bias.
But even if we had access to all effect sizes (e.g., from pilot studies you have performed
yourself) due to random variation the observed effect size will sometimes be quite small.
Figure 8.5 shows it is quite likely to observe an effect of 𝜂2
𝑝= 0.01 in a small pilot study, even
when the true effect size is 0.0588. Entering an effect size estimate of 𝜂2
𝑝= 0.01 in an a-priori
power analysis would suggest a total sample size of 957 observations to achieve 80% power
213

<!-- p.224 -->
Chapter 8. Sample Size Justification
in a follow-up study. If researchers only follow up on pilot studies when they observe an
effect size in the pilot study that, when entered into a power analysis, yields a sample size
that is feasible to collect for the follow-up study, these effect size estimates will be upwardly
biased, and power in the follow-up study will be systematically lower than desired (Albers &
Lakens, 2018).
ηp
2
Density
0
0.1
0.2
0.3
0.4
0.0
0.2
0.4
Critical effect size =  0.08
Figure 8.5: Distribution of partial eta squared under the null hypothesis (dotted grey curve)
and a medium true effect of 0.0588 (solid black curve) for 3 groups with 25
observations.
In essence, the problem with using small studies to estimate the effect size that will be
entered into an a-priori power analysis is that due to publication bias or follow-up bias
the effect sizes researchers end up using for their power analysis do not come from a full
F distribution, but from what is known as a truncated F distribution (Taylor & Muller,
1996). For example, imagine if there is extreme publication bias in the situation illustrated
in Figure 8.5. The only studies that would be accessible to researchers would come from the
part of the distribution where 𝜂2
𝑝> 0.08, and the test result would be statistically significant.
It is possible to compute an effect size estimate that, based on certain assumptions, corrects
for bias. For example, imagine we observe a result in the literature for a One-Way ANOVA
with 3 conditions, reported as F(2, 42) = 4.5, 𝜂2
𝑝= 0.176. If we would take this effect size at
face value and enter it as our effect size estimate in an a-priori power analysis, the suggested
sample size to achieve 80% power would suggest we need to collect 17 observations in each
condition.
However, if we assume bias is present, we can use the BUCSS R package (S. F. Anderson et al.,
2017) to perform a power analysis that attempts to correct for bias. In the example above, a
214

<!-- p.225 -->
8.15. Using an Estimate from a Previous Study
power analysis that takes bias into account (under a specific model of publication bias, based
on a truncated F distribution where only significant results are published) suggests collecting
73 participants in each condition instead. It is possible that the bias corrected estimate of
the non-centrality parameter used to compute power is zero, in which case it is not possible
to correct for bias using this method. As an alternative to formally modeling a correction for
publication bias whenever researchers assume an effect size estimate is biased, researchers can
simply use a more conservative effect size estimate, for example by computing power based
on the lower limit of a 60% two-sided confidence interval around the effect size estimate,
which M. Perugini et al. (2014) refer to as safeguard power. Both these approaches lead
to a more conservative power analysis, but not necessarily a more accurate power analysis.
It is simply not possible to perform an accurate power analysis on the basis of an effect
size estimate from a study that might be biased and/or had a small sample size (Teare et
al., 2014). If it is not possible to specify a smallest effect size of interest, and there is great
uncertainty about which effect size to expect, it might be more efficient to perform a study
with a sequential design (discussed below).
To summarize, an effect size from a previous study in an a-priori power analysis can be used
if three conditions are met (see Table 8.6). First, the previous study is sufficiently similar to
the planned study. Second, there was a low risk of bias (e.g., the effect size estimate comes
from a Registered Report, or from an analysis for which results would not have impacted
the likelihood of publication). Third, the sample size is large enough to yield a relatively
accurate effect size estimate, based on the width of a 95% CI around the observed effect size
estimate. There is always uncertainty around the effect size estimate, and entering the upper
and lower limit of the 95% CI around the effect size estimate might be informative about the
consequences of the uncertainty in the effect size estimate for an a-priori power analysis.
Table 8.6: Overview of recommendations when justifying the use of an effect size estimate
from a single study.
What to take into account
How to take it into account?
Is the study sufficiently similar?
Consider if there are differences between the
studies in terms of the population, the
design, the manipulations, the measures, or
other factors that should lead one to expect
a different effect size.
Is there a risk of bias?
Evaluate the possibility that if the effect size
estimate had been smaller you would not
have used it (or it would not have been
published). Examine the difference when
entering the reported, and a bias corrected,
effect size estimate in a power analysis.
215

<!-- p.226 -->
Chapter 8. Sample Size Justification
What to take into account
How to take it into account?
How large is the uncertainty?
Studies with a small number of observations
have large uncertainty. Consider the
possibility of using a more conservative
effect size estimate to reduce the possibility
of an underpowered study for the true effect
size (such as a safeguard power analysis).
8.16 Using an Estimate from a Theoretical Model
When your theoretical model is sufficiently specific such that you can build a computational
model, and you have knowledge about key parameters in your model that are relevant for
the data you plan to collect, it is possible to estimate an effect size based on the effect size
estimate derived from a computational model. For example, if one had strong ideas about
the weights for each feature stimuli share and differ on, it could be possible to compute pre-
dicted similarity judgments for pairs of stimuli based on Tversky’s contrast model (Tversky,
1977), and estimate the predicted effect size for differences between experimental conditions.
Although computational models that make point predictions are relatively rare, whenever
they are available, they provide a strong justification of the effect size a researcher expects.
8.17 Compute the Width of the Confidence Interval around the
Effect Size
If a researcher can estimate the standard deviation of the observations that will be collected,
it is possible to compute an a-priori estimate of the width of the 95% confidence interval
around an effect size (Kelley, 2007). Confidence intervals represent a range around an
estimate that is wide enough so that in the long run the true population parameter will
fall inside the confidence intervals 100 - 𝛼percent of the time. In any single study the true
population effect either falls in the confidence interval, or it doesn’t, but in the long run one
can act as if the confidence interval includes the true population effect size (while keeping
the error rate in mind). Cumming (2013) calls the difference between the observed effect
size and the upper bound of the 95% confidence interval (or the lower bound of the 95%
confidence interval) the margin of error.
If we compute the 95% CI for an effect size of d = 0 based on the t statistic and sample size
(Smithson, 2003), we see that with 15 observations in each condition of an independent t
test the 95% CI ranges from d = -0.716 to d = 0.716. Confidence intervals around effect sizes
can be computed using the MOTE Shiny app: https://www.aggieerin.com/shiny-server/.
The margin of error is half the width of the 95% CI, 0.716. A Bayesian estimator who uses
216
