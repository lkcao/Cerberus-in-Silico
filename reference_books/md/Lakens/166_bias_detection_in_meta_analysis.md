# Bias detection > Bias detection in meta-analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 370-379. Cite as [Lakens/166_bias_detection_in_meta_analysis.md p.N].

<!-- p.370 -->
Chapter 12. Bias detection
be expected, but exclusively observing statistically significant results, especially when the
statistical power is low, is very surprising. With the commonly used lower limit for statistical
power of 80%, we can expect a non-significant result in one out of five studies when there
is a true effect. Some researchers have pointed out that not finding mixed results can be
very unlikely (or ‘too good to be true’) in a set of studies (Francis, 2014; Schimmack, 2012).
We don’t have a very good feeling for what real patterns of studies look like, because we
are continuously exposed to a scientific literature that does not reflect reality. Almost all
multiple study papers in the scientific literature present only statistically significant results,
even though this is unlikely.
The online Shiny app we used to compute binomial likelihoods displays, if you scroll to
the bottom of the page, binomial probabilities to find multiple significant findings given
a specific assumption about the power of the tests. Francis (2014) used these binomial
likelihoods to calculate the test of excessive significance (Ioannidis & Trikalinos, 2007) for
44 articles published in the journal Psychological Science between 2009 and 2012 that
contained four studies or more. He found that for 36 of these articles, the likelihood of
observing four significant results, given the average power computed based on the observed
effect sizes, was less than 10%. Given his choice of an alpha level of 0.10, this binomial
probability is a hypothesis test, and allows the claims (at a 10% alpha level) that whenever
the binomial probability of the number of statistically significant results is lower than 10%,
the data is surprising, and we can reject the hypothesis that this is an unbiased set of studies.
In other words, it is unlikely that this many significant results would be observed, suggesting
that publication bias or other selection effects have played a role in these articles.
One of these 44 articles had been co-authored by myself (Jostmann et al., 2009). At this time,
I knew little about statistical power and publication bias, and being accused of improper
scientific conduct was stressful. And yet, the accusations were correct - we had selectively
reported results, and selectively reported analyses that worked. Having received virtually no
training on this topic, we educated ourselves, and uploaded an unpublished study to the
website psychfiledrawer.org (which no longer exists) to share our filedrawer. Some years
later, we assisted when Many Labs 3 included one of the studies we had published in the set
of studies they were replicating (Ebersole et al., 2016), and when a null result was observed,
we wrote “We have had to conclude that there is actually no reliable evidence for the effect”
(Jostmann et al., 2016). I hope this educational materials prevents others from making a
fool of themselves as we did.
12.2 Bias detection in meta-analysis
New methods to detect publication bias are continuously developed, and old methods
becomeoutdated(eventhoughyoucanstillseethemappearinmeta-analyses). Oneoutdated
method is known as fail-safe N. The idea was to calculate the number of non-significant
results one would need to have in file-drawers before an observed meta-analytic effect size
estimate would no longer be statistically different from 0. It is no longer recommended,
360

<!-- p.371 -->
12.2. Bias detection in meta-analysis
and Becker (2005) writes “Given the other approaches that now exist for dealing with
publication bias, the failsafe N should be abandoned in favor of other, more informative
analyses”. Currently, the only use fail-safe N has is as a tool to identify meta-analyses that
are not state-of-the-art.
Before we can explain a second method (Trim-and-Fill), it’s useful to explain a common
way to visualize meta-analyses, known as a funnel plot. In a funnel plot, the x-axis is used
to plot the effect size of each study, and the y-axis is used to plot the ‘precision’ of each effect
size (typically, the standard error of each effect size estimate). The larger the number of
observations in a study, the more precise the effect size estimate, the smaller the standard
error, and thus the higher up in the funnel plot the study will be. An infinitely precise
study (with a standard error of 0) would be at the top of y-axis. The script below simulates
meta-analyses for nsims studies, and stores all the results needed to examine bias detection.
In the first section of the script, statistically significant results in the desired direction are
simulated, and in the second part null results are generated. The script generates a percentage
of significant results as indicated by pub.bias - when set to 1, all results are significant. In
the code below, pub.bias is set to 0.05. Because there is no true effect in the simulation (m1
and m2 are equal, so there is no difference between the groups), the only significant results
that should be expected are the 5% false positives. Finally, the meta-analysis is performed,
the results are printed, and a funnel plot is created.
If you prefer not to use R, you can use the interactive simulation below to explore the effects
of publication bias in meta-analyses. The simulation allows you to apply the trim-and-fill
method, PET-PEESE metaregression, and Rücker’s Limit Meta-Analysis (for an explanation
of this method, see Doing Meta-Analysis in R).
An interactive simulation of publication bias in meta-analysis is available in the online version
of this book.
library(metafor)
library(truncnorm)
nsims
<- 100
# number of simulated experiments
pub.bias <- 0.05
# proportion of significant results in the literature
m1 <- 0; sd1 <- 1
# too large effects make non-significant results extremely rare
m2 <- 0; sd2 <- 1
n_sig
<- round(nsims * pub.bias)
n_nonsig <- nsims - n_sig
# Pre-allocate a results data frame with n rows
make_meta_df <- function(n) {
data.frame(m1 = numeric(n), m2 = numeric(n), sd1 = numeric(n), sd2 = numeric(n),
n1 = integer(n), n2 = integer(n), pvalues = numeric(n),
pcurve = character(n), stringsAsFactors = FALSE)
361

<!-- p.372 -->
Chapter 12. Bias detection
}
# Simulate significant results: one-sided p < 0.025 in the expected direction
sim_sig <- function(n_sig) {
if (n_sig == 0) return(make_meta_df(0))
out <- make_meta_df(n_sig)
for (i in seq_len(n_sig)) {
n <- round(rtruncnorm(1, a = 20, b = 1000, mean = 100, sd = 100))
p <- 1
while (p > 0.025) {
x <- rnorm(n, mean = m1, sd = sd1)
y <- rnorm(n, mean = m2, sd = sd2)
p <- t.test(x, y, alternative = "greater", var.equal = TRUE)$p.value
}
res <- t.test(x, y, var.equal = TRUE)
out[i, ] <- list(mean(x), mean(y), sd(x), sd(y), n, n, res$p.value,
paste0("t(", res$parameter, ")=", res$statistic))
}
out
}
# Simulate non-significant results: two-sided p >= 0.05
sim_nonsig <- function(n_nonsig) {
if (n_nonsig == 0) return(make_meta_df(0))
out <- make_meta_df(n_nonsig)
for (i in seq_len(n_nonsig)) {
n <- round(rtruncnorm(1, a = 20, b = 1000, mean = 100, sd = 100))
p <- 0
while (p < 0.05) {
x <- rnorm(n, mean = m1, sd = sd1)
y <- rnorm(n, mean = m2, sd = sd2)
p <- t.test(x, y, var.equal = TRUE)$p.value
}
res <- t.test(x, y, var.equal = TRUE)
out[i, ] <- list(mean(x), mean(y), sd(x), sd(y), n, n, res$p.value,
paste0("t(", res$parameter, ")=", res$statistic))
}
out
}
metadata <- rbind(sim_sig(n_sig), sim_nonsig(n_nonsig))
metadata <- escalc(n1i = n1, n2i = n2, m1i = m1, m2i = m2, sd1i = sd1,
sd2i = sd2, measure = "SMD", data = metadata)
metadata$sei <- sqrt(metadata$vi)
result <- rma(yi, vi, data = metadata)
362

<!-- p.373 -->
12.2. Bias detection in meta-analysis
result
funnel(result, level = 0.95, refline = 0)
abline(v = result$b[1], lty = "dashed")
points(x = result$b[1], y = 0, cex = 1.5, pch = 17)
Let’s start by looking at what unbiased research looks like, by running the code, keeping
pub.bias at 0.05, such that only 5% Type 1 errors enter the scientific literature.
Random-Effects Model (k = 100; tau^2 estimator: REML)
tau^2 (estimated amount of total heterogeneity): 0 (SE = 0.0017)
tau (square root of estimated tau^2 value):
0
I^2 (total heterogeneity / total variability):
0.00%
H^2 (total variability / sampling variability):
1.00
Test for Heterogeneity:
Q(df = 99) = 91.3324, p-val = 0.6957
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
0.0037
0.0118
0.3151
0.7527
-0.0194
0.0268
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
When we examine the results of the meta-analysis we see there are 100 studies in the meta-
analysis (k = 100), and there is no statistically significant heterogeneity (p = 0.7, which is
not too surprising, as we programmed the simulation to have a true effect size of 0, and
there is no heterogeneity in effect sizes). We also get the results for the meta-analysis. The
meta-analytic estimate is d = 0.004, which is very close to 0 (as it should be, because the true
effect size is indeed 0). The standard error around this estimate is 0.012. With 100 studies,
we have a very accurate estimate of the true effect size. The Z-value for the test against d = 0
is 0.315, and the p-value for this test is 0.75. We cannot reject the hypothesis that the true
effect size is 0. The CI around the effect size estimate (-0.019, 0.027) includes 0.
If we examine the funnel plot in Figure 12.5 we see each study represented as a dot. The
larger the sample size, the higher up in the plot, and the smaller the sample size, the lower
in the plot. The white pyramid represents the area within which a study is not statistically
significant, because the observed effect size (x-axis) is not far enough removed from 0 such
that the confidence interval around the observed effect size would exclude 0. The lower
the standard error, the more narrow the confidence interval, and the smaller the effect sizes
needs to be in order to be statistically significant. At the same time, the smaller the standard
363

<!-- p.374 -->
Chapter 12. Bias detection
error, the closer the effect size will be to the true effect size, so the less likely we will see effects
far away from 0. We should expect 95% of the effect size estimates to fall within the funnel,
if it is centered on the true effect size. We see only a few studies (five, to be exact) fall outside
the white pyramid on the right side of the plot. These are the 5% significant results that we
programmed in the simulation. Note that all 5 of these studies are false positives, as there is
no true effect. If there was a true effect (you can re-run the simulation and set d to 0.5 by
changing m1 <- 0 in the simulation to m1 <- 0.5) the pyramid cloud of points would move
to the right, and be centered on 0.5 instead of 0.
Standardized Mean Difference
Standard Error
0.309
0.154
0
−0.5
0
0.5
Figure 12.5: Funnel plot of unbiased null results.
We can now compare the unbiased meta-analysis above with a biased meta-analysis. We
can simulate a situation with extreme publication bias. Building on the estimate by Scheel,
Schijen, et al. (2021), let’s assume 96% of the studies show positive results. We set pub.bias
<- 0.96 in the code. We keep both means at 0, so there still is not real effect, but we will
end up with mainly Type 1 errors in the predicted direction in the final set of studies. After
simulating biased results, we can perform the meta-analysis to see if the statistical inference
based on the meta-analysis is misleading.
Random-Effects Model (k = 100; tau^2 estimator: REML)
tau^2 (estimated amount of total heterogeneity): 0 (SE = 0.0019)
tau (square root of estimated tau^2 value):
0
I^2 (total heterogeneity / total variability):
0.00%
364

<!-- p.375 -->
12.2. Bias detection in meta-analysis
H^2 (total variability / sampling variability):
1.00
Test for Heterogeneity:
Q(df = 99) = 77.0649, p-val = 0.9498
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
0.2667
0.0123
21.6780
<.0001
0.2426
0.2908
***
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The biased nature of the set of studies we have analyzed becomes clear if we examine the
funnel plot in fig-funnel2. The pattern is quite peculiar. We see four unbiased null results,
as we programmed into the simulation, but the remainder of the 96 studies are statistically
significant, even though the null is true. We see most studies fall just on the edge of the
white pyramid. Because p-values are uniformly distributed under the null, the Type 1 errors
we observe often have p-values in the range of 0.02 to 0.05, unlike what we would expect if
there was a true effect. These just significant p-values fall just outside of the white pyramid.
The larger the study, the smaller the effect size that is significant. The fact that the effect
sizes do not vary around a single true effect size (e.g., d = 0 or d = 0.5), but rather effect sizes
become smaller with larger sample sizes (or smaller standard errors), is a strong indicator of
bias. The vertical dotted line and black triangle at the top of the plot illustrate the observed
(upwardly biased) meta-analytic effect size estimate.
365

<!-- p.376 -->
Chapter 12. Bias detection
Standardized Mean Difference
Standard Error
0.296
0.148
0
−0.5
0
0.5
Figure 12.6: Funnel plot of biased null results with mostly significant results.
One might wonder if such extreme bias ever really emerges in scientific research. It does.
In Figure 12.7 we see a funnel plot by Carter & McCullough (2014) who examined bias in
198 published studies testing the ‘ego-depletion’ effect, the idea that self-control relies on
a limited resource. Using bias detecting techniques such as PET-PEESE meta-regression
they concluded based on the unbiased effect size estimated by PET (d = -0.1, which did not
differ statistically from 0) that the true unbiased effect size might be d = 0, even though the
meta-analytic effect size estimate without correcting for bias was d = 0.62. Do you notice
any similarities to the extremely biased meta-analysis we simulated above? You might not be
surprised that, even though before 2015 researchers thought there was a large and reliable
literature demonstrating ego-depletion effects, a Registered Replication report yielded a non-
significant effect size estimate (Hagger et al., 2016), and even when the original researchers
tried to replicate their own work, they failed to observe a significant effect of ego-depletion
(Vohs et al., 2021). Imagine the huge amount of wasted time, effort, and money on a
literature that was completely based on bias in scientific research. Obviously, such research
waste has ethical implications, and researchers need to take responsibility for preventing
such waste in the future.
366

<!-- p.377 -->
12.2. Bias detection in meta-analysis
FE d = 0.62 PET d = −0.1 PEESE d = 0.25
Observed Outcome
Standard Error
0.731
0.366
0
−2
−1
0
1
2
3
Figure 12.7: Funnel plot from Carter and McCullough (2014) vizualizing bias in 198 pub-
lished tests of the ego-depletion effect, including PET-PEESE bias-corrected
effect size estimates.
We can also see signs of bias in the forest plot for a meta-analysis. In Figure 12.8, two forest
plots are plotted side by side. The left forest plot is based on unbiased data, the right forest
plot is based on biased data. The forest plots are a bit big with 100 studies, but we see that in
the left forest plot, the effects randomly vary around 0 as they should. On the right, beyond
the first four studies, all confidence intervals magically just exclude an effect of 0.
367

<!-- p.378 -->
Chapter 12. Bias detection
Random−Effects Model
−2.0
0.0
1.0
2.0
Standardized Mean Difference
Study 100
Study 99
Study 98
Study 97
Study 96
Study 95
Study 94
Study 93
Study 92
Study 91
Study 90
Study 89
Study 88
Study 87
Study 86
Study 85
Study 84
Study 83
Study 82
Study 81
Study 80
Study 79
Study 78
Study 77
Study 76
Study 75
Study 74
Study 73
Study 72
Study 71
Study 70
Study 69
Study 68
Study 67
Study 66
Study 65
Study 64
Study 63
Study 62
Study 61
Study 60
Study 59
Study 58
Study 57
Study 56
Study 55
Study 54
Study 53
Study 52
Study 51
Study 50
Study 49
Study 48
Study 47
Study 46
Study 45
Study 44
Study 43
Study 42
Study 41
Study 40
Study 39
Study 38
Study 37
Study 36
Study 35
Study 34
Study 33
Study 32
Study 31
Study 30
Study 29
Study 28
Study 27
Study 26
Study 25
Study 24
Study 23
Study 22
Study 21
Study 20
Study 19
Study 18
Study 17
Study 16
Study 15
Study 14
Study 13
Study 12
Study 11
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
Study
Random−Effects Model
−2.0
0.0
1.0
2.0
Standardized Mean Difference
Study
Figure 12.8: Forest plot of unbiased meta-analysis (left) and biased meta-analysies (right).
368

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
