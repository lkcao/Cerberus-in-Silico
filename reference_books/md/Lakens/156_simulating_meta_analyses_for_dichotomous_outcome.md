# Meta-analysis > Simulating meta-analyses for dichotomous outcomes

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 344-347. Cite as [Lakens/156_simulating_meta_analyses_for_dichotomous_outcome.md p.N].

<!-- p.344 -->
Chapter 11. Meta-analysis
way from each other (or some sets of studies differ from other sets), and their true effect
sizes differ as well. Note the difference between a fixed effect model, and a random effects
model, in that the plural ‘effects’ is used only in the latter. Borenstein et al (2009) state there
are two reasons to use a fixed effect model: When all studies are functionally equivalent,
and when your goal is not to generalize to other populations. This makes the random
effects model generally the better choice, although some people have raised the concern that
random-effects models give more weight to smaller studies, which can be more biased. By
default, metafor will use a random effects model. We used the method="FE" command to
explicitly ask for a fixed effect model. In the meta-analyses that we will simulate in the rest
of this chapter, we will leave out this command and simulate random effects meta-analyses,
as this is the better choice in many real life meta-analyses.
11.5 Simulating meta-analyses for dichotomous outcomes
Although meta-analyses on mean differences are very common, a meta-analysis can be
performed on different effect sizes measures. To show a slightly less common example,
let’s simulate a meta-analysis based on odds ratios. Sometimes the main outcome in an
experiment is a dichotomous variable, such as the success or failure on a task. In such study
designs we can calculate risk ratios, odds ratios, or risk differences as the effect size measure.
Risk differences are sometimes judged easiest to interpret, but odds ratios are most often
used for a meta-analysis because they have attractive statistical properties. An odds ratio is
a ratio of two odds. To illustrate how an odds ratio is calculated, it is useful to consider the
four possible outcomes in a 2 x 2 table of outcomes:
Success
Failure
N
Experimental
A
B
n1
Control
C
D
n2
The odds ratio is calculated as:
𝑂𝑅= AD
BC
The meta-analysis is performed on log transformed odds ratios (because log transformed
odds ratios are symmetric around 1, see Borenstein et al., 2009), and thus the log of the odds
ratio is used, which has a variance which is approximated by:
Var (logOR) = 1
𝐴+ 1
𝐵+ 1
𝐶+ 1
𝐷
Let’s assume that we train students in using a spaced learning strategy (they work through a
textbook every week instead of cramming the week before the exam). Without such training,
334

<!-- p.345 -->
11.5. Simulating meta-analyses for dichotomous outcomes
70 out of 100 students succeed in passing the course after the first exam, but with this
training, 80 out of 100 students pass.
Success
Failure
N
Experimental
80
20
100
Control
70
30
100
The odds of passing in the experimental group is 80/20, or 4, while odds in the control
condition are 70/30, or 2.333. The ratio of these two odds is then: 4/2.333 = 1.714, or:
𝑂𝑅= 80 × 30
20 × 70 = 1.714
We can simulate studies with dichotomous outcomes, where we set the percentage of suc-
cesses and failures in the experimental and control condition. In the script below, by default
the percentage of success in the experimental condition is 70%, and in the control condition
it is 50%.
library(metafor)
set.seed(5333)
nSims <- 12 # Number of simulated experiments
pr1 <- 0.7 # Set percentage of successes in Group 1
pr2 <- 0.5 # Set percentage of successes in Group 2
ai <- numeric(nSims) # set up empty vector for successes Group 1
bi <- numeric(nSims) # set up empty vector for failures Group 1
ci <- numeric(nSims) # set up empty vector for successes Group 2
di <- numeric(nSims) # set up empty vector for failures Group 2
for (i in 1:nSims) { # for each simulated experiment
n <- sample(30:80, 1)
x <- rbinom(n, 1, pr1) # participants (1 = success, 0 = failure)
y <- rbinom(n, 1, pr2) # participants (1 = success, 0 = failure)
ai[i] <- sum(x == 1) # Successes Group 1
bi[i] <- sum(x == 0) # Failures Group 1
ci[i] <- sum(y == 1) # Successes Group 2
di[i] <- sum(y == 0) # Failures Group 2
}
# Combine data into dataframe
metadata <- cbind(ai, bi, ci, di)
# Create escalc object from metadata dataframe
metadata <- escalc(measure = "OR",
335

<!-- p.346 -->
Chapter 11. Meta-analysis
ai = ai, bi = bi, ci = ci, di = di,
data = metadata)
# Perform Meta-analysis
result <- rma(yi, vi, data = metadata)
# Create forest plot. Using ilab and ilab.xpos arguments to add counts
par(mar=c(5, 4, 0, 2))
par(bg = backgroundcolor)
forest(result,
ilab = cbind(metadata$ai, metadata$bi, metadata$ci, metadata$di),
xlim = c(-10, 8),
alim = c(-2, 2),
ilab.xpos = c(-7, -6, -5, -4),
xlab = "log(odds ratio)",
efac=c(0,4),
lty=c(1,1,0),
cex=0.8,
shade = TRUE,
rowadj=0,
colout = "#333333",
textpos = c(-10, 8),
header = TRUE)
text(c(-7, -6, -5, -4), 14.7, c("E+", "E-", "C+", "C-"), font = 2, cex = .8)
Random−Effects Model
−2
−1
0
1
2
log(odds ratio)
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
34
26
47
43
56
31
29
22
47
46
35
29
16
17
23
24
22
20
13
12
19
20
18
21
24
16
43
35
43
27
22
19
33
33
22
23
26
27
27
32
35
24
20
15
33
33
31
27
0.83 [ 0.02, 1.65]
0.95 [ 0.08, 1.82]
0.25 [−0.44, 0.94]
0.49 [−0.20, 1.19]
0.73 [ 0.06, 1.39]
0.32 [−0.47, 1.11]
0.71 [−0.18, 1.60]
0.37 [−0.61, 1.35]
0.91 [ 0.19, 1.62]
0.83 [ 0.12, 1.55]
1.01 [ 0.22, 1.80]
0.48 [−0.31, 1.27]
0.65 [ 0.43, 0.88]
Study
Log[OR] [95% CI]
E+ E−C+ C−
The forest plot presents the studies and four columns of data after the study label, which
contain the number of successes and failures in the experimental groups (E+ and E-), and
336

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
