# Meta-analysis > Exploring heterogeneity through subgroup analyses

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 352-355. Cite as [Lakens/158_exploring_heterogeneity_through_subgroup_analyse.md p.N].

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

<!-- p.353 -->
11.7. Exploring heterogeneity through subgroup analyses
tau (square root of estimated tau^2 value):
0.081
I^2 (residual heterogeneity / unaccounted variability): 16.42%
H^2 (unaccounted variability / sampling variability):
1.20
R^2 (amount of heterogeneity accounted for):
76.32%
Test for Residual Heterogeneity:
QE(df = 28) = 31.550, p-val = 0.293
Test of Moderators (coefficient 2):
QM(df = 1) = 17.231, p-val < .001
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
intrcpt
0.514
0.053
9.643
<.001
0.410
0.618
***
groupManipulation B
-0.303
0.073
-4.151
<.001
-0.446
-0.160
***
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
If we plot the two subgroups, we see in Figure 11.7 that effect sizes vary randomly across the
true effect sizes. Again, in real meta-analyses these true effect sizes would not be known.
343

<!-- p.354 -->
Chapter 11. Meta-analysis
Random−Effects Model
−1
−0.5
0
0.5
1
1.5
Observed Outcome
Study 28
Study 27
Study 26
Study 25
Study 23
Study 22
Study 16
Study 15
Study 12
Study 11
Study 10
Study 8
Study 5
Study 4
Study 2
0.73 [ 0.30, 1.16]
0.52 [ 0.20, 0.85]
0.33 [−0.01, 0.66]
0.43 [ 0.02, 0.84]
0.62 [ 0.29, 0.94]
0.31 [ 0.02, 0.60]
0.60 [ 0.25, 0.94]
0.32 [−0.05, 0.69]
0.50 [ 0.02, 0.98]
0.40 [−0.09, 0.88]
0.47 [−0.03, 0.98]
0.78 [ 0.40, 1.15]
0.47 [ 0.14, 0.80]
0.49 [ 0.09, 0.89]
0.82 [ 0.46, 1.19]
0.51 [ 0.42, 0.61]
Studies with Manipulation A
Estimate [95% CI]
Random−Effects Model
−1
−0.5
0
0.5
1
1.5
Observed Outcome
Study 30
Study 29
Study 24
Study 21
Study 20
Study 19
Study 18
Study 17
Study 14
Study 13
Study 9
Study 7
Study 6
Study 3
Study 1
 0.60 [ 0.24, 0.96]
 0.35 [−0.03, 0.72]
 0.26 [−0.04, 0.57]
 0.20 [−0.09, 0.49]
 0.21 [−0.07, 0.49]
−0.06 [−0.47, 0.35]
 0.45 [ 0.15, 0.74]
 0.15 [−0.21, 0.50]
 0.31 [−0.15, 0.78]
−0.04 [−0.38, 0.30]
 0.35 [−0.01, 0.71]
 0.18 [−0.30, 0.67]
−0.04 [−0.34, 0.25]
−0.12 [−0.45, 0.21]
 0.45 [ 0.07, 0.82]
 0.21 [ 0.10, 0.32]
Studies with Manipulation B
Estimate [95% CI]
Figure 11.7: Two forest plots for the 2 different subgroups with Manipulation A or B.
344

<!-- p.355 -->
11.8. Strengths and weaknesses of meta-analysis
11.8 Strengths and weaknesses of meta-analysis
The conclusions from meta-analyses have been debated from the very first meta-analyses that
were performed. It’s ironic that, as far as I can find, the ‘garbage in-garbage out’ criticism of
meta-analysis originates from Eysenck (1978) because although it is valid criticism, Eysenck
himself published literal garbage, as he was found guilty of scientific misconduct, which
has led to a large number of retractions and expressions of concern. Eysenck wrote about a
meta-analysis that yielded results he did not like:
The most surprising feature of Smith and Glass’s (1977) exercise in mega-
silliness is their advocacy of low standards of judgment. More, they
advocate and practice the abandonment of critical judgments of any
kind. A mass of reports—good, bad, and indifferent—are fed into the
computer in the hope that people will cease caring about the quality of
the material on which the conclusions are based. If their abandonment
of scholarship were to be taken seriously, a daunting but improbable
likelihood, it would mark the beginning of a passage into the dark age of
scientific psychology. The notion that one can distill scientific knowledge
from a compilation of studies mostly of poor design, relying on subjective,
unvalidated, andcertainlyunreliableclinicaljudgments, anddissimilar
with respect to nearly all the vital parameters, dies hard. This article, it is
to be hoped, is the final death rattle of such hopes. “Garbage in—garbage
out” is a well-known axiom of computer specialists; it applies here with
equal force.
The problem of ‘garbage in, garbage out’ remains one of the most common, and difficult
to deal with, criticisms of meta-analysis. It is true that a meta-analysis cannot turn low
quality data into a good effect size estimate, or highly heterogeneous effect sizes into a useful
estimate of an effect size that generalizes to all studies included in the meta-analysis. The
decision of which studies to include in a meta-analysis is a difficult one, and often leads to
disagreements in the conclusions of meta-analyses performed on the same set of studies (C.
J. Ferguson, 2014; Goodyear-Smith et al., 2012). Finally, meta-analyses can be biased, in
the same way individual studies are biased, which is a topic explored in more detail in the
chapter on bias detection.
A strength of meta-analysis is that combining highly similar studies into a single analysis
increases the statistical power of the test, as well as the accuracy of the effect size estimate.
Whenever it is not possible, or it is efficient, to perform studies with a large number of
345
