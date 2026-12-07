# Meta-analysis > Heterogeneity

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 347-352. Cite as [Lakens/157_heterogeneity.md p.N].

<!-- p.347 -->
11.6. Heterogeneity
the number of successes and failures in the control group (C+ and C-). Imagine we study the
percentage of people who get a job within 6 months after a job training program, compared
to a control condition. In Study 1, which had 50 participants in each condition, 29 people
in the job training condition got a job within 6 months, and 21 did not get a job. In the
control condition, 23 people got a job, but 27 did not. The effect size estimate for the
random effects model is 0.65. Feel free to play around with the script, adjusting the number
of studies, or the sample sizes in each study, to examine the effect it has on the meta-analytic
effect size estimate.
We can also get the meta-analytic test results by printing the test output. We see that there
was no heterogeneity in this meta-analysis. This is true (we simulated identical studies), but
is highly unlikely to ever happen in real life where variation in effect sizes between studies
included in a meta-analysis is a much more realistic scenario.
# Print result meta-analysis
result
Random-Effects Model (k = 12; tau^2 estimator: REML)
tau^2 (estimated amount of total heterogeneity): 0 (SE = 0.0645)
tau (square root of estimated tau^2 value):
0
I^2 (total heterogeneity / total variability):
0.00%
H^2 (total variability / sampling variability):
1.00
Test for Heterogeneity:
Q(df = 11) = 4.8886, p-val = 0.9364
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
0.6548
0.1132
5.7824
<.0001
0.4328
0.8767
***
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
11.6 Heterogeneity
Although researchers often primarily use meta-analysis to compute a meta-analytic effect
size estimate, and test whether this effect is statistically different from zero, an arguably
much more important use of meta-analyses is to explain variation between (sets of)
studies. This variation among (sets of) studies is referred to as heterogeneity. One goal of
meta-analyses is not just to code effect sizes and estimate the meta-analytic effect size, but to
code factors in studies that can explain heterogeneity, and examine which of these factors
337

<!-- p.348 -->
Chapter 11. Meta-analysis
account for heterogeneity. This can help in theory evaluation or theory development. Tests
have been developed to examine whether the studies included in a meta-analysis vary more
than would be expected if the underlying true effect size in all studies was the same, and
measures have been developed to quantify this variation.
If all studies have the same true population effect size, the only source of variation is random
error. If there are real differences between (sets of) studies, there are two sources of variation,
namely random variation from study to study and real differences in effect sizes in (sets of)
studies.
A classical measure of heterogeneity is Cochran’s 𝑄statistic, which is the weighted sum of
the squared differences between effect size estimates in each study, and the meta-analytic
effect size estimate. The 𝑄statistic can be used to test whether the absence of heterogeneity
can be statistically rejected (by comparing it to the expected amount of variation, which is
the degrees of freedom, df, or the number of studies -1, see Borenstein et al., 2009), but it
can have low power if the number of studies in the meta-analysis is small (Huedo-Medina et
al., 2006).
On theoretical grounds one might argue that some heterogeneity will always happen in
a meta-analysis, and therefore it is more interesting to quantify the extent to which there
is heterogeneity. The 𝐼2 index aims to quantify statistical heterogeneity. It is calculated as
follows:
𝐼2 = (𝑄−𝑘−1)
𝑄
× 100%
where 𝑘is the number of studies (and 𝑘−1 is the degrees of freedom). 𝐼2 ranges from 0 to
100 and can be interpreted as the percentage of the total variability in a set of effect sizes that
is due to heterogeneity. When 𝐼2 = 0 all variability in the effect size estimates can be explained
by within-study error, and when 𝐼2 = 50 half of the total variability can be explained by true
heterogeneity. 𝐼2 values of 25%, 50%, and 75% can be interpreted as low, medium, and high
heterogeneity. Finally, in a random effects meta-analysis, 𝜏2 estimates the variance of the
true effects, and 𝜏is the estimated standard deviation, as expressed on the same scale as the
effect size. A benefit of 𝜏2 is that it does not depend on the precision, as 𝐼2 does, which tends
to 100% if the studies included in the meta-analysis are very large (Rücker et al., 2008), but
a downside is that 𝜏2 is more difficult to interpret (Harrer et al., 2021).
The script below simulates a similar meta-analysis to the example for standardized means
above, but with a small variation. Of the 30 studies, 15 are generated based on a true mean
difference of 0.2, while the other 15 studies are based on a true effect size of 0.5. Thus, in this
set of studies the true effect size varies, and there is true heterogeneity. We use the confint
function in the metafor package to report 𝐼2 and 𝜏2, and their confidence intervals, and we
see the test for heterogeneity is statisticaly significant. In other words, we would conclude
that the meta-analytic effect size is statistically different form 0, but we would also conclude
that there is unexplained variability in effect sizes in this set of studies, and the effect size is
not the same for all studies in the meta-analysis.
338

<!-- p.349 -->
11.6. Heterogeneity
library(metafor)
set.seed(3)
nSims <- 30 # Number of simulated experiments (need to be divided by 2)
metadata <- data.frame(yi = numeric(0), vi = numeric(0)) # create dataframe
true_es <- numeric(nSims) # set up empty vector for true effect sizes
study <- numeric(nSims) # set up empty vector for study numbers
group <- numeric(nSims) # set up empty vector for group
m1 <- 0.5 # population mean Group 1
sd1 <- 1 # standard deviation Group 1
m2 <- 0 # population mean Group 2
sd2 <- 1 # standard deviation Group 1
for (i in 1:(nSims/2)) {
n <- sample(30:100, 1)
x <- rnorm(n = n, mean = m1, sd = sd1) # simulate random normally distributed data
y <- rnorm(n = n, mean = m2, sd = sd2) # simulate random normally distributed data
metadata[i,1:2] <- metafor::escalc(n1i = n, n2i = n, m1i = mean(x), m2i = mean(y),
sd1i = sd(x), sd2i = sd(y), measure = "SMD") # compute the effect size
↪
true_es[i] <- paste("Study", i, "Effect = 0.5") # true effect size
group[i] <- paste("Manipulation A") # Group label
study[i] <- paste("Study",i) # Study
}
m1 <- 0.2 # population mean Group 1
sd1 <- 1 # standard deviation Group 1
m2 <- 0 # population mean Group 2
sd2 <- 1 # standard deviation Group 1
for (i in (nSims/2+1):nSims) { # for third quarter of each simulated study
n <- sample(30:100, 1)
x <- rnorm(n = n, mean = m1, sd = sd1) # simulate random normally distributed data
y <- rnorm(n = n, mean = m2, sd = sd2) # simulate random normally distributed data
metadata[i,1:2] <- metafor::escalc(n1i = n, n2i = n, m1i = mean(x), m2i = mean(y),
sd1i = sd(x), sd2i = sd(y), measure = "SMD") # compute the effect size
↪
true_es[i] <- paste("Study", i, "Effect = 0.2") # true effect size
group[i] <- paste("Manipulation B") # Group label
study[i] <- paste("Study",i) # Study
}
# Combine data into dataframe
metadata <- cbind.data.frame(metadata, true_es, study, group)
# Shuffle rows to make it difficult to see which effect size comes from which group
metadata <- metadata[sample(nrow(metadata)),]
# Perform Meta-analysis
339

<!-- p.350 -->
Chapter 11. Meta-analysis
result <- rma(yi, vi, data = metadata, slab = paste(true_es))
# Print result meta-analysis
result
confint(result) # Get confidence interval for indices of heterogeneity
Random-Effects Model (k = 30; tau^2 estimator: REML)
tau^2 (estimated amount of total heterogeneity): 0.0274 (SE = 0.0160)
tau (square root of estimated tau^2 value):
0.1655
I^2 (total heterogeneity / total variability):
45.43%
H^2 (total variability / sampling variability):
1.83
Test for Heterogeneity:
Q(df = 29) = 52.3032, p-val = 0.0050
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
0.3578
0.0453
7.8909
<.0001
0.2689
0.4467
***
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
estimate
ci.lb
ci.ub
tau^2
0.0274
0.0044
0.0717
tau
0.1655
0.0666
0.2677
I^2(%)
45.4253 11.8823 68.5417
H^2
1.8324
1.1348
3.1788
The forest plot in Figure 11.6 shows there is more variation around the meta-analytic effect
size estimate than expected purely based on random variation. The plot has 2 vertical lines,
one at 0.2, and one at 0.5. Of course, in a real meta-analysis we would not know what the
true effect sizes of subsets are, but these lines help us to see that one subset of the effects
varies randomly around 0.2, and a second subset varies randomly around 0.5.
340

<!-- p.351 -->
11.6. Heterogeneity
Random−Effects Model
−1
−0.5
0
0.5
1
1.5
Observed Outcome
Study 30 Effect = 0.2
Study 21 Effect = 0.2
Study 2 Effect = 0.5
Study 12 Effect = 0.5
Study 8 Effect = 0.5
Study 3 Effect = 0.5
Study 16 Effect = 0.2
Study 6 Effect = 0.5
Study 11 Effect = 0.5
Study 27 Effect = 0.2
Study 22 Effect = 0.2
Study 28 Effect = 0.2
Study 26 Effect = 0.2
Study 18 Effect = 0.2
Study 9 Effect = 0.5
Study 5 Effect = 0.5
Study 19 Effect = 0.2
Study 17 Effect = 0.2
Study 1 Effect = 0.5
Study 10 Effect = 0.5
Study 14 Effect = 0.5
Study 29 Effect = 0.2
Study 13 Effect = 0.5
Study 23 Effect = 0.2
Study 25 Effect = 0.2
Study 7 Effect = 0.5
Study 4 Effect = 0.5
Study 20 Effect = 0.2
Study 15 Effect = 0.5
Study 24 Effect = 0.2
 0.60 [ 0.24, 0.96]
 0.35 [−0.03, 0.72]
 0.73 [ 0.30, 1.16]
 0.52 [ 0.20, 0.85]
 0.33 [−0.01, 0.66]
 0.43 [ 0.02, 0.84]
 0.26 [−0.04, 0.57]
 0.62 [ 0.29, 0.94]
 0.31 [ 0.02, 0.60]
 0.20 [−0.09, 0.49]
 0.21 [−0.07, 0.49]
−0.06 [−0.47, 0.35]
 0.45 [ 0.15, 0.74]
 0.15 [−0.21, 0.50]
 0.60 [ 0.25, 0.94]
 0.32 [−0.05, 0.69]
 0.31 [−0.15, 0.78]
−0.04 [−0.38, 0.30]
 0.50 [ 0.02, 0.98]
 0.40 [−0.09, 0.88]
 0.47 [−0.03, 0.98]
 0.35 [−0.01, 0.71]
 0.78 [ 0.40, 1.15]
 0.18 [−0.30, 0.67]
−0.04 [−0.34, 0.25]
 0.47 [ 0.14, 0.80]
 0.49 [ 0.09, 0.89]
−0.12 [−0.45, 0.21]
 0.82 [ 0.46, 1.19]
 0.45 [ 0.07, 0.82]
 0.36 [ 0.27, 0.45]
Study
Estimate [95% CI]
Figure 11.6: Forest plot of 30 studies with 2 subsets of studies, one set with a true effect size
of 0.2, and one set with a true effect size of 0.5.
341

<!-- p.352 -->
Chapter 11. Meta-analysis
Based on the test for heterogeneity, we can reject the null hypothesis that there is no het-
erogeneity in the meta-analysis. Tests for heterogeneity themselves have Type 1 and Type 2
error rates, and with a small number of studies (such as in our example, n = 12) tests for
heterogeneity can have low power. If you remove the set.seed command and run the code
multiple times, you will see that the test for heterogeneity will often not be significant, even
though there is true heterogeneity in the simulation. In large meta-analyses, power can be
so high that the test always yields a p-value small enough to reject the null hypothesis, but
then it is important to look at the 𝐼2 estimate.
Recently there has been considerable attention to the possibility that effect sizes within
research lines have substantial heterogeneity (Bryan et al., 2021). Large heterogeneity can
impact the power of studies, and therefore has consequences for how studies are planned
(Kenny & Judd, 2019). Although heterogeneity seems to be low in direct replication studies
(Olsson-Collentine et al., 2020) it is high in most meta-analyses, which has been argued to
reflect a lack of understanding of the effects in those research lines (Linden & Hönekopp,
2021).
11.7 Exploring heterogeneity through subgroup analyses
Let’s imagine that while coding our meta-analysis we noticed that in the total set of studies
two different manipulations were used. Manipulation A was stronger, and therefore we
would theoretically expect a stronger effect, while manipulation B was more subtle. We have
coded which manipulation was used in each of the studies included in our meta-analysis.
This allows us to explore whether the heterogeneity observed above can be explained by
the type of manipulation. In other words, we are testing if the effect size is moderated by
the type of manipulation. This is a sub-group analysis. It is conceptually very similar to
an ANOVA where we test whether there are differences between groups. We see the test
of moderators yields a statistically significant result, which means we can reject the null
hypothesis that the two groups do not differ in their effect size. Furthermore, there is no
statistically significant amount of heterogeneity left after splitting up the studies in these
two groups.
# Based on
https://www.metafor-project.org/doku.php/tips:comp_two_independent_estimates
↪
# We take original dataset and run a meta-regression using the "mods" argument
# This pools the estimates of tau, but this is often a good approach
rma(yi, vi, mods = ~ group, data = metadata, digits = 3)
Mixed-Effects Model (k = 30; tau^2 estimator: REML)
tau^2 (estimated amount of residual heterogeneity):
0.006 (SE = 0.010)
342
