# Sequential Analysis > Reporting the results of a sequential analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 319-323. Cite as [Lakens/148_reporting_the_results_of_a_sequential_analysis.md p.N].

<!-- p.319 -->
10.8. Reporting the results of a sequential analysis
0
50
100
0.00
0.25
0.50
0.75
1.00
0.00
0.25
0.50
0.75
1.00
Effect
Expected Subjects
Overall Reject and Early Stop
Overall reject
Expected subjects
Early stop
Expected Sample Size and Power / Early Stop
 Nmax =190, standard deviation =c(1, 1), H0: mean difference =0
Figure 10.9: Power curve for a sequential design with 2 looks with stopping for futility.
10.8 Reporting the results of a sequential analysis
Group sequential designs have been developed to efficiently test hypotheses using the
Neyman-Pearson approach for statistical inference, where the goal is to decide how to
act, while controlling error rates in the long run. Group sequential designs do not have the
goal to quantify the strength of evidence, or provide accurate estimates of the effect size
(Proschan et al., 2006). Nevertheless, after having reached a conclusion about whether a
hypothesis can be rejected or not, researchers will often want to also interpret the effect size
estimate when reporting results.
A challenge when interpreting the observed effect size in sequential designs is that whenever
a study is stopped early when 𝐻0 is rejected, there is a risk that the data analysis was stopped
because, due to random variation, a large effect size was observed at the time of the interim
analysis. This means that the observed effect size at these interim analyses over-estimates
the true effect size. As Schou & Marschner (2013) and Schönbrodt et al. (2017) show, a
meta-analysis of studies that used sequential designs will yield an accurate effect size, because
studies that stop early have smaller sample sizes, and are weighted less, which is compensated
by the smaller effect size estimates in those sequential studies that reach the final look, and
are weighted more because of their larger sample size. However, researchers might want to
interpret effect sizes from single studies before a meta-analysis can be performed, and in this
case, reporting an adjusted effect size estimate can be useful. Although sequential analysis
software only allows one to compute adjusted effect size estimates for certain statistical tests,
309

<!-- p.320 -->
Chapter 10. Sequential Analysis
we recommend reporting both the adjusted effect size where possible, and to always also
report the unadjusted effect size estimate for future meta-analyses.
A similar issue is at play when reporting p values and confidence intervals. When a sequential
design is used, the distribution of a p value that does not account for the sequential nature
of the design is no longer uniform when 𝐻0 is true. A p value is the probability of observing
a result at least as extreme as the result that was observed, given that 𝐻0 is true. It is no
longer straightforward to determine what ‘at least as extreme’ means a sequential design (T.
D. Cook, 2002). The most widely recommended procedure to determine what “at least as
extreme” means is to order the outcomes of a series of sequential analyses in terms of the look
at which the study was stopped, where earlier stopping is more extreme than later stopping,
and where studies with higher z values are more extreme, when different studies are stopped
at the same time (Proschan et al., 2006). This is referred to as stagewise ordering, which
treats rejections at earlier looks as stronger evidence against 𝐻0 than rejections later in the
study (Wassmer & Brannath, 2016). Given the direct relationship between a p value and a
confidence interval, confidence intervals for sequential designs have also been developed.
Reporting adjusted p values and confidence intervals, however, might be criticized. After a
sequential design, a correct interpretation from a Neyman-Pearson framework is to conclude
that 𝐻0 is rejected, the alternative hypothesis is rejected, or that the results are inconclusive.
The reason that adjusted p values are reported after sequential designs is to allow readers
to interpret them as a measure of evidence. Dupont (1983) provides good arguments to
doubt that adjusted p values provide a valid measure of the strength of evidence. Further-
more, a strict interpretation of the Neyman-Pearson approach to statistical inferences also
provides an argument against interpreting p values as measures of evidence (Lakens, 2022b).
Therefore, it is recommended, if researchers are interested in communicating the evidence
in the data for 𝐻0 relative to the alternative hypothesis, to report likelihoods or Bayes factors,
which can always be reported and interpreted after the data collection has been completed.
Reporting the unadjusted p-value in relation to the alpha level communicates the basis to
reject hypotheses, although it might be important for researchers performing a meta-analysis
based on p-values (e.g., a p-curve or z-curve analysis, as explained in the chapter on bias
detection) that these are sequential p-values. Adjusted confidence intervals are useful tools
to evaluate the observed effect estimate relative to its variability at an interim or the final
look at the data. Note that the adjusted parameter estimates are only available in statistical
software for a few commonly used designs in pharmaceutical trials, such as comparisons of
mean differences between groups, or survuval analysis.
Below, we see the same sequential design we started with, with 2 looks and a Pocock-type
alpha spending function. After completing the study with the planned sample size of 95
participants per condition (where we collect 48 participants at look 1, and the remaining 47
at look 2), we can now enter the observed data using the function getDataset. The means
and standard deviations are entered for each stage, so at the second look, only the data from
the second 95 participants in each condition are used to compute the means (1.51 and 1.01)
and standard deviations (1.03 and 0.96).
310

<!-- p.321 -->
10.8. Reporting the results of a sequential analysis
design <- getDesignGroupSequential(
kMax = 2,
typeOfDesign = "asP",
sided = 2,
alpha = 0.05,
beta = 0.1
)
dataMeans <- getDataset(
n1 = c(48, 47),
n2 = c(48, 47),
means1 = c(1.12, 1.51), # for directional test, means 1 > means 2
means2 = c(1.03, 1.01),
stDevs1 = c(0.98, 1.03),
stDevs2 = c(1.06, 0.96)
)
res <- getAnalysisResults(
design,
equalVariances = TRUE,
dataInput = dataMeans
)
print(summary(res))
Analysis results (means of 2 groups, group sequential design)
Design parameters
• Information rates: 0.500, 1.000
• Critical values: 2.157, 2.201
• Futility bounds (non-binding): -Inf
• Cumulative alpha spending: 0.03101, 0.05000
• Local one-sided significance levels: 0.01550, 0.01387
• Significance level: 0.0500
• Test: two-sided
User defined parameters
• Direction upper: NA
Default parameters
• Normal approximation: FALSE
• Theta H0: 0
• Equal variances: TRUE
311

<!-- p.322 -->
Chapter 10. Sequential Analysis
Stage results
• Cumulative effect sizes: 0.0900, 0.2928
• Cumulative (pooled) standard deviations: 1.021, 1.013
• Stage-wise test statistics: 0.432, 2.435
• Stage-wise p-values: 0.333390, 0.008421
• Overall test statistics: 0.432, 1.993
• Overall p-values: 0.33339, 0.02384
Analysis results
• Assumed standard deviation: 1.013
• Actions: continue, accept
• Conditional rejection probability: 0.003856, NA
• Conditional power: NA, NA
• Repeated confidence intervals (lower): -0.36630, -0.03306
• Repeated confidence intervals (upper): 0.5463, 0.6187
• Repeated p-values: >0.5, 0.08195
• Final stage: 2
• Final p-value: NA, 0.06662
• Final CIs (lower): NA, -0.02007
• Final CIs (upper): NA, 0.5734
• Median unbiased estimate: NA, 0.2814
Analysis results for a continuous endpoint
Sequential analysis with 2 looks (group sequential design), two-sided overall significance
level 5%. The results were calculated using a two-sample t-test, equal variances option. H0:
mu(1) - mu(2) = 0 against H1: mu(1) - mu(2) != 0.
Stage
1
2
Planned information rate
50%
100%
Cumulative alpha spent
0.0310
0.0500
Stage levels (two-sided)
0.0310
0.0277
Efficacy boundary (z-value
scale)
2.157
2.201
Cumulative effect size
0.090
0.293
Cumulative (pooled)
standard deviation
1.021
1.013
Overall test statistic
0.432
1.993
Overall p-value
0.3334
0.0238
312

<!-- p.323 -->
10.9. Test Yourself
Stage
1
2
Test action
continue
accept
Conditional rejection
probability
0.0039
95% repeated confidence
interval
[-0.366; 0.546]
[-0.033; 0.619]
Repeated p-value
>0.5
0.0819
Final p-value
0.0666
Final confidence interval
[-0.020; 0.573]
Median unbiased estimate
0.281
Imagine we have performed a study planned to have at most 2 equally spaced looks at the
data, where we perform a two-sided test with an alpha of 0.05, and we use a Pocock type
alpha spending function, and we observe mean differences between the two conditions at
the last look. Based on a Pocock-like alpha spending function with two equally spaced looks
the alpha level for a two-sided t-test is 0.003051, and 0.0490. We can thus reject 𝐻0 after
look 2. But we would also like to report an effect size, and adjusted p values and confidence
intervals.
The results show that the action after look 1 was to continue data collection, and that we
could reject 𝐻0 at the second look. The unadjusted mean difference is provided in the row
“Overall effect size” and at the final look this was 0.293. The adjusted mean difference is
provided in the row “Median unbiased estimate” and is lower, and the adjusted confidence
interval is in the row “Final confidence interval”, giving the result 0.281, 95% CI [-0.02,
0.573].
The unadjusted p values for a one-sided test are reported in the row “Overall p-value”. The
actual p values for our two-sided test would be twice as large, so 0.6668, 0.0477. The adjusted
p-value at the final look is provided in the row “Final p-value” and it is 0.06662.
10.9 Test Yourself
Q1: Sequential analyses can increase the efficiency of the studies you perform. Which
statement is true for a sequential design in which researchers only stop if 𝐻0 can be rejected
(and did not specify a rule to stop for futility)?
• (A) Sequential analyses will reduce the sample size of every study you will perform.
•
(B) Sequential analyses will on average reduce the sample size of studies you will
perform.
313
