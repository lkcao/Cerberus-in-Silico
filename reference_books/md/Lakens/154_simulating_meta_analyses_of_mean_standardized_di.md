# Meta-analysis > Simulating meta-analyses of mean standardized differences

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 340-343. Cite as [Lakens/154_simulating_meta_analyses_of_mean_standardized_di.md p.N].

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

<!-- p.341 -->
11.3. Simulating meta-analyses of mean standardized differences
One intuitive way to learn about meta-analyses is to simulate studies and meta-analyze them.
The code below simulates 12 studies. There is a true effect in the simulated studies, as the
difference in means in the population is 0.4 (and given the standard deviation of 1, Cohen’s
d = 0.4 as well). The studies vary in their sample size between 30 observations and 100
observations per condition. The meta-analysis is performed, and a forest plot is created.
set.seed(94)
nSims <- 12 # number of simulated studies
m1 <- 0.4 # population mean Group 1
sd1 <- 1 # standard deviation Group 1
m2 <- 0 # population mean Group 2
sd2 <- 1 # standard deviation Group 1
metadata <- data.frame(yi = numeric(0), vi = numeric(0)) # create dataframe
for (i in 1:nSims) { # for each simulated study
n <- sample(30:100, 1) # pick a sample size per group
x <- rnorm(n = n, mean = m1, sd = sd1)
y <- rnorm(n = n, mean = m2, sd = sd2)
metadata[i,1:2] <- metafor::escalc(n1i = n, n2i = n, m1i = mean(x),
m2i = mean(y), sd1i = sd(x), sd2i = sd(y), measure = "SMD")
}
result <- metafor::rma(yi, vi, data = metadata, method = "FE")
par(bg = backgroundcolor)
metafor::forest(result,
xlab = "Hedges' g",
efac=c(0,4),
lty=c(1,1,0),
cex=0.8,
shade = TRUE,
rowadj=0,
colout = "#333333",
xlim = c(-0.4, 1.5),
alim = c(-0.2, 1),
textpos = c(-0.4, 1.5),
header = TRUE)
331

<!-- p.342 -->
Chapter 11. Meta-analysis
Fixed−Effect Model
−0.2
0.1
0.4
0.7
1
Hedges' g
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
0.46 [ 0.06, 0.86]
0.38 [ 0.01, 0.76]
0.26 [−0.10, 0.62]
0.47 [ 0.19, 0.75]
0.36 [ 0.01, 0.71]
0.41 [ 0.04, 0.78]
0.47 [ 0.09, 0.85]
0.35 [−0.09, 0.79]
0.47 [ 0.16, 0.79]
0.56 [ 0.17, 0.95]
0.25 [−0.15, 0.64]
0.31 [−0.11, 0.72]
0.40 [ 0.30, 0.51]
Study
Estimate [95% CI]
Figure 11.5: Forest plot for 12 simulated studies.
We see 12 rows, one for each study, each with their own effect size and confidence interval. If
you look closely, you can see the squares that indicate the effect size estimate for each study
differ in size. The larger the sample size, the bigger the square. Study 5 had a relatively small
sample size, which can be seen by both the small square and the relatively wide confidence
interval. Study 9 had a larger sample size, and thus a slightly larger square and narrower
confidence interval. At the bottom of the graph we find the meta-analytic effect size and its
confidence interval, both visualized by a diamond and numerically. The model is referred to
as an FE Model, or Fixed Effect (FE) model. The alternative approach is an RE Model, or
Random Effects (RE) model (the difference is discussed below).
You might notice that the first two studies in the meta-analysis were not statistically sig-
nificant. Take a moment to think for yourself if you would have continued this research
line, after not finding an effect twice in a row. If you feel like it, run the code above several
times (remove the set.seed argued used to make the simulation reproducible first, or you will
get the same result each time) and see how often this happens with a population effect size
and range of sample sizes in this simulation. As should be clear from discussion of mixed
results in the chapter on likelihoods, it is important to think meta-analytically. In the long
run, there will be situations where you will find one or two non-significant results early in a
research line, even when there is a true effect.
Let’s also look at the statistical results of the meta-analysis, which is a bit more interesting
now that we have 12 studies:
332

<!-- p.343 -->
11.4. Fixed Effect vs Random Effects
Fixed-Effects Model (k = 12)
I^2 (total heterogeneity / total variability):
0.00%
H^2 (total variability / sampling variability):
0.25
Test for Heterogeneity:
Q(df = 11) = 2.7368, p-val = 0.9938
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
0.4038
0.0538
7.5015
<.0001
0.2983
0.5093
***
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
We see a test for heterogeneity, a topic we will return to below. We see the model results,
which in this specific simulation yielded a meta-analytic effect size estimate of 0.4. The
confidence interval around the effect size estimate [0.3 ; 0.51] is much narrower than we saw
before for a single study. This is because the 12 studies we simulated together have quite
a large sample size, and the larger the sample size, the smaller the standard error, and thus
the narrower the confidence interval is. The meta-analytic effect size estimate is statistically
different from 0 (p < 0.0001) so we can reject the null hypothesis even if we use a stringent
alpha level, such as 0.001. Note that, as discussed in the chapter on sample size justification
and in line with the section on justifying error rates in the chapter on error control, it seems
sensible to use a much lower alpha level than 5% in meta-analyses. It is possible to set the
alpha level in metafor, e.g. using level = 0.999 (for an alpha level of 0.001), but this adjusts
all confidence intervals, including those of the individual studies, which will mostly have
used an alpha level of 0.05, so it is easier to just manually check if the test is significant at
your chosen alpha level (e.g., 0.001).
11.4 Fixed Effect vs Random Effects
There are two possible models when performing a meta-analysis. One model, known as a
fixed effect model, assumes there is one effect size that generates the data in all studies in
the meta-analysis. This model assumes there is no variation between individual studies –
all have exactly the same true effect size. The author of the metafor package we used in this
chapter prefers to use the term equal-effects model instead of fixed effect model. The perfect
example of this is the simulations we have done so far. We specified a single true effect in the
population, and generated random samples from this population effect.
Alternatively, one can use a model where the true effect differs in some way in each individual
study. We don’t have a single true effect in the population, but a range of randomly
distributed true effect sizes (hence the ‘random effects’ model). Studies differs in some
333
