# Meta-analysis > Fixed Effect vs Random Effects

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 343-344. Cite as [Lakens/155_fixed_effect_vs_random_effects.md p.N].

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
