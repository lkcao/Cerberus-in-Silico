# Meta-analysis > A single study meta-analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 336-340. Cite as [Lakens/153_a_single_study_meta_analysis.md p.N].

<!-- p.336 -->
Chapter 11. Meta-analysis
Because estimates of means, standard deviations, or correlations based on small samples
have relatively large uncertainty, it is preferable to collect larger samples. However, this is
not always possible, and often the goal of a study is not to provide an accurate estimate, but
to test a hypothesis. A study often requires less observations to achieve sufficient power for
a hypothesis test, than are required to be able to accurately estimate a parameter (Maxwell
et al., 2008). Therefore, scientists often rely on meta-analyses, where data from multiple
studies are combined, to provide accurate estimates.
11.2 A single study meta-analysis
Let’s first begin with something you will hardly ever do in real life: a meta-analysis of a single
study. This is a little silly, because a simple t-test or correlation will tell you the same thing
– but it is educational to compare a t-test with a meta-analysis of a single study, before we
look at how multiple studies are combined into a meta-analysis.
A difference between an independent t-test and a meta-analysis is that a t-test is performed
on the raw data, while a meta-analysis is typically performed on the effect size(s) of individual
studies. The metafor R package contains a very useful function called escalc that can be
used to calculate effect sizes, their variances, and confidence intervals around effect size
estimates. So let’s start by calculating the effect size to enter into our meta-analysis. As
explained in the chapter on effect sizes the two main effect sizes used for meta-analyses of
continuous variables are the standardized mean difference (d) or the correlation (r), although
it is of course also possible to perform meta-analyses on dichotomous variables (we will
see an example below). The code below will calculate the standardized mean difference
(SMD) from two independent groups from means (specified by m1i and m2i), standard
deviations (sd1i and sd2i), and the number of observations in each group (n1i and n2i).
By default, metafor computes the effect size ‘Hedges’ g’ which is the unbiased version of
Cohen’s d (see the section on Cohen’s d in the chapter on Effect Sizes).
library(metafor)
g <- escalc(measure = "SMD",
n1i = 50, # sample size in Group 1
m1i = 5.6, # observed mean in Group 1
sd1i = 1.2, # observed standard deviation in Group 1
n2i = 50, # sample size in Group 2
m2i = 4.9, # observed mean in Group 2
sd2i = 1.3) # observed standard deviation in Group 2
g
yi
vi
0.5552575
0.0415416
326

<!-- p.337 -->
11.2. A single study meta-analysis
The output gives you Hedge’s g (under the yi column, which always returns the effect size,
in this case the standardized mean difference) and the variance of the effect size estimate
(under vi). As explained in Borenstein (2009) formula 4.18 to 4.24 the standardized mean
difference Hedges’ g is calculated by dividing the difference between means by the pooled
standard deviation, multiplied by a correction factor, J:
𝐽= (1 −3/(4𝑑𝑓−1))
𝑔= 𝐽× (𝑋1 −𝑋2
𝑆within
)
and a very good approximation of the variance of Hedges’ g is provided by:
𝑉𝑔= 𝐽2 × (𝑛1 + 𝑛2
𝑛1𝑛2
+
𝑔2
2(𝑛1 + 𝑛2))
The variance of the standardized mean difference depends only on the sample size (n1 and
n2) and the value of the standardized mean difference itself. To perform the required
calculations for a meta-analysis, you need the effect sizes and their variance. This
means that if you have coded the effect sizes and the sample sizes (per group) from studies
in the literature, you have the information you need to perform a meta-analysis. You do not
need to manually calculate the effect size and its variance using the two formula above – the
escalc function does this for you. We can now easily perform a single study meta-analysis
using the rma function in the metafor package:
meta_res <- rma(yi, vi, data = g)
meta_res
Random-Effects Model (k = 1; tau^2 estimator: REML)
tau^2 (estimated amount of total heterogeneity): 0
tau (square root of estimated tau^2 value):
0
I^2 (total heterogeneity / total variability):
0.00%
H^2 (total variability / sampling variability):
1.00
Test for Heterogeneity:
Q(df = 0) = 0.0000, p-val = 1.0000
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
0.5553
0.2038
2.7243
0.0064
0.1558
0.9547
**
327

<!-- p.338 -->
Chapter 11. Meta-analysis
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
Under ‘Model Results’ we find the effect size Hedges’ g (0.56) and the standard error (0.2),
the Z-test statistic testing the mean difference against the null-hypothesis (2.72), and the 95%
confidence interval [ci.lb = 0.16; ci.ub = 0.95] around the effect size (the interval width can
be specified using the ‘level =’ option). We also see the p-value for the test of the meta-analytic
effect size against 0. In this case we can reject the null-hypothesis (p = 0.006).
In a meta-analysis, a Z-test is used to examine whether the null-hypothesis can be rejected.
This assumes a normally distributed random effect size model. Normally, you would analyze
data from a single study with two groups using a t-test, which not surprisingly uses a t-
distribution. I don’t know why statistical computations sometimes care a lot about a small
amount of bias (the difference between the effect size d and g, for example) and sometimes
not (the difference between Z and t), but meta-analysts seem happy with Z-scores (in fact,
with large enough sample sizes (which is commonly true in a meta-analysis) the difference
between a Z-test and t-test is tiny). If we directly compare a single-study meta-analysis based
on a Z-test with a t-test, we will see some tiny differences in the results.
As explained in the chapter on effect sizes we can directly calculate the effect size Hedges’
g (and it’s 95% confidence interval) using MOTE (Buchanan et al., 2017). The MOTE
package uses the t-distribution when calculating confidence intervals around the effect size
(and we can see this makes only a tiny difference compared to using the Z-distribution in a
meta-analysis with 50 observations in each group).
The t-value is 2.835, and the p-value is 0.006. The results are very similar to those computed
when performing a meta-analysis, with g = 0.55, 95% CI[0.16; 0.94], where the effect size
and the upper bound for the confidence interval differ only 0.01 after rounding.
It is now common to visualize the results of a meta-analysis using a forest plot. According to
H. M. Cooper et al. (2009) the first forest plot was published in 1978 (Freiman et al., 1978),
with the goal to visualize a large set of studies that had concluded the absence of an effect
based on non-significant results in small studies (see Figure 11.3). By plotting the width
of the confidence interval for each study, it becomes possible to see that even though the
studies do not reject an effect size of 0, and thus were all non-significant, many studies also
did not reject the presence of a meaningful favorable treatment effect. To make large studies
more noticeable in a forest plot, later versions added a square to indicate the estimated effect
size, where the size of the square was proportional to the weight that will be assigned to the
study when computing the combined effect.
328

<!-- p.339 -->
11.2. A single study meta-analysis
Figure 11.3: First version of a forest plot by Freiman and colleagues, 1978 (im-
age from https://www.jameslindlibrary.org/freiman-ja-chalmers-tc-smith-h-
kuebler-rr-1978/).
329

<!-- p.340 -->
Chapter 11. Meta-analysis
In Figure 11.4 we see a modern version of a forest plot, with the effect size for Study 1 marked
by the black square at 0.56, and the confidence interval visualized by lines extending to 0.16
on the left and 0.95 on the right. The numbers printed on the right-hand side of the forest
plot provide the exact values for the effect size estimate and the lower and upper bound of
the confidence interval. On the lower half of the forest plot, we see a stretched-out diamond,
in a row labeled ‘RE Model’, for ‘Random Effects model’. The diamond summarizes the
meta-analytic effect size estimate, being centered on that effect size estimate with the left
and right endpoints at the 95% confidence interval of the estimate. Because we only have a
single study, the meta-analytic effect size estimate is the same as the effect size estimate for
our single study.
Random−Effects Model
−1
−0.38
0.25
0.88
1.5
Hedges' g
Study 1
0.56 [0.16, 0.95]
0.56 [0.16, 0.95]
Study
SMD [95% CI]
Figure 11.4: Forest plot for a single study.
11.3 Simulating meta-analyses of mean standardized differ-
ences
Meta-analysesgetabitmoreexcitingwhenweareusingthemtoanalyzeresultsfrommultiple
studies. When multiple studies are combined in a meta-analysis, effect size estimates are
not simply averaged, but they are weighed by the precision of the effect size estimate,
which is determined by standard error, which is in turn determined by the sample size of
the study. Thus, the larger the sample size of an individual study, the more weight it gets
in the meta-analysis, meaning that it has more influence on the meta-analytic effect size
estimate.
330
