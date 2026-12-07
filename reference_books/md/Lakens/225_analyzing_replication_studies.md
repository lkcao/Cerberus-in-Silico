# Replication Studies > Analyzing Replication Studies.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 509-518. Cite as [Lakens/225_analyzing_replication_studies.md p.N].

<!-- p.509 -->
17.3. Analyzing Replication Studies.
to resolve inconsistencies (Mellers et al., 2001). Opposing teams can point out the most
crucial auxiliary hypotheses to test, and severely test different theories.
17.3 Analyzing Replication Studies.
Thereare multiplewaysto statisticallyanalyzea replicationstudy(S. F. Anderson &Maxwell,
2016). The most straightforward statistical approach is also the least common: Testing
whether the effect sizes in the original and replication studies are statistically different from
each other. Two effect sizes from an independent t-test can be tested against each other
using:
𝑍Diff =
𝛿1 −𝛿2
√𝑉𝛿1 + 𝑉𝛿2
where the difference between the two Cohen’s d effect sizes is divided by the standard error
of the difference score, based on the square root of the combined variances of the effect sizes
(Borenstein, 2009, formula 19.6 and 19.7). This formula provides a hint why researchers
rarely test for differences between effect sizes. The standard error of the difference score is
based on the variance in the original and replication study. If the original study has a small
sample size, the variance will be large, and a test of the difference between effect sizes can
have very low power.
Let’s take a look at an original non-preregistered study which observed an effect size of d =
0.6 in an independent t-test with 30 participants in each group. A preregistered replication
study is performed which observed an effect size of 0 with 100 participants in each group.
Testing the two effect sizes against each other can be achieved in three ways that are in
principle identical (although the exact implementation, such as computing Cohen’s d or
Hedges’ g, might yield slightly different p-values). The first is to compute the corresponding
p-value for the Z-test in the formula above. The other two ways are implemented in the
metafor package and consist of a heterogeneity analysis and a moderator analysis. These
two approaches are mathematically identical. In the heterogeneity analysis we test if the
variability in effect sizes (even though there are only two) is greater than expected based only
on random variation.
d1 <- escalc(n1i = 30,
n2i = 30,
di = 0.6,
measure = "SMD")
d2 <- escalc(n1i = 100,
n2i = 100,
di = 0.0,
measure = "SMD")
metadata <- data.frame(yi = c(d1$yi, d2$yi),
499

<!-- p.510 -->
Chapter 17. Replication Studies
vi = c(d1$vi, d2$vi),
study = c("original", "replication"))
# Test based on heterogeneity analysis
res_h <- rma(yi,
vi,
data = metadata,
method = "FE")
res_h
# The moderator test would be: rma(yi, vi, mods = ~study, method = "FE", data =
metadata, digits = 3)
↪
Fixed-Effects Model (k = 2)
I^2 (total heterogeneity / total variability):
74.45%
H^2 (total variability / sampling variability):
3.91
Test for Heterogeneity:
Q(df = 1) = 3.9146, p-val = 0.0479
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
0.1322
0.1246
1.0607
0.2888
-0.1121
0.3765
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The result yields p-value of 0.048, which is statistically significant, and therefore allows us
to statistically conclude that the two effect sizes differ from each other. We can also perform
this test as a moderator analysis.
res_mod <- rma(yi,
vi,
mods = ~study,
method = "FE",
data = metadata,
digits = 3)
This result yields the same p-value of 0.048. This same test was recently repackaged by
Spence and Stanley (2024) as a prediction interval, but this approach is just a test of the
difference between effect sizes.
500

<!-- p.511 -->
17.3. Analyzing Replication Studies.
It is worth pointing out that in the example above the difference between the effect sizes
was large, the replication study had a much larger sample size than the original study, but
the differences was only just statistically significant. As we see in Figure 17.2 the original
study had large uncertainty, which as explained above is part of the variance of the estimate
of the difference between effect sizes. If the replication study had yielded an effect size that
was even slightly in the positive direction (which should happen 50% of the time if the true
effect size is 0) the difference would no longer have been statistically significant. In general,
power is low when original studies have small sample sizes. Despite this limitation, directly
testing the difference between effect sizes is the most intuitive and coherent approach to
claiming that a study failed to replicate.
Fixed−Effect Model
−0.5
0.0
0.5
1.0
1.5
Cohen's d
Replication
Original
0.000 [−0.277, 0.277]
0.592 [ 0.075, 1.109]
0.132 [−0.112, 0.376]
Study
Estimate [95% CI]
Figure 17.2: Forest plot for an original study (N = 60, d = 0.6) and a replication study (N =
200, d = 0).
It is also possible to test the difference between correlations, where the formula is:
501

<!-- p.512 -->
Chapter 17. Replication Studies
𝑧1 = 1
2 ln (1 + 𝑟1
1 −𝑟1
) ,
𝑧2 = 1
2 ln (1 + 𝑟2
1 −𝑟2
)
𝑍=
𝑧1 −𝑧2
√
1
𝑛1−3 +
1
𝑛2−3
This test can for example be performed in the cocor package in R:
library(cocor)
cocor.indep.groups(n1 = 20, r1.jk = .6, n2 = 25, r2.hm = .8)
Results of a comparison of two correlations based on independent groups
Comparison between r1.jk = 0.6 and r2.hm = 0.8
Difference: r1.jk - r2.hm = -0.2
Group sizes: n1 = 20, n2 = 25
Null hypothesis: r1.jk is equal to r2.hm
Alternative hypothesis: r1.jk is not equal to r2.hm (two-sided)
Alpha: 0.05
fisher1925: Fisher's z (1925)
z = -1.2556, p-value = 0.2093
Null hypothesis retained
zou2007: Zou's (2007) confidence interval
95% confidence interval for r1.jk - r2.hm: -0.6005 0.1055
Null hypothesis retained (Interval includes 0)
Fisher (Ronald Aylmer Fisher, 1925) provides an example to test whether two correlations
are statistically different. The first correlation is r = 0.6 based on 20 pairs, and the second
correlation is r = 0.8 based on 25 pairs. To test whether the difference between these two
correlations is significant, both correlations are transformed into z-scores using the Fisher z
transformation:
𝑧1 = 1
2 ln (1 + 𝑟1
1 −𝑟1
) = 1
2 ln (1 + 0.6
1 −0.6) = 0.6931
𝑧2 = 1
2 ln (1 + 𝑟2
1 −𝑟2
) = 1
2 ln (1 + 0.8
1 −0.8) = 1.0986
The standard deviation of the difference can be computed by:
502

<!-- p.513 -->
17.3. Analyzing Replication Studies.
𝜎𝑧1−𝑧2 = √
1
𝑛1 −3 +
1
𝑛2 −3 = √
1
20 −3 +
1
25 −3 = 0.3229
And finally, the test statistic can be computed under the null hypothesis:
𝑧= 𝑧1 −𝑧2
𝜎𝑧1−𝑧2
= 0.6931 −1.0986
0.3229
= −0.4055
0.3229 = −1.256
The test statistic of z = -1.256 corresponds to a two-tailed p-value of .209, indicating the
difference is not statistically significant at an alpha level of 0.05. We can use the pwrss package
(M. Bulus & Polat, 2023) to examine the sample size we would need to achieve sufficient
power for such difference between correlations with 90% power.
library(pwrss)
pwrss.z.2corrs(r1 = 0.6, r2 = 0.8,
power = .90, alpha = 0.05,
alternative = "not equal")
+--------------------------------------------------+
|
SAMPLE SIZE CALCULATION
|
+--------------------------------------------------+
Independent Correlations
---------------------------------------------------
Hypotheses
---------------------------------------------------
H0 (Null Claim) : rho1 - rho2 = 0
H1 (Alt. Claim) : rho1 - rho2 != 0
---------------------------------------------------
Results
---------------------------------------------------
Sample Size
= 131 and 131
<<
Type 1 Error (alpha) = 0.050
Type 2 Error (beta)
= 0.100
Statistical Power
= 0.9
The same calculation can be performed in G*Power.
503

<!-- p.514 -->
Chapter 17. Replication Studies
Figure 17.3: Power analysis for the difference between two independent correlations in
G*Power.
Although a statistical difference between effect sizes is one coherent approach to decide
whether a study has been replicated, researchers are sometimes interested in a different
question: Wasthereasignificantresultinthereplicationstudy? Inthisapproachtoanalyzing
replication studies there is no direct comparison with the effect observed in the original
study. The question is therefore not so much ‘is the original effect replicated?’ but ‘if we
repeat the original study is a statistically significant effect observed?’. In other words, we are
not testing whether an effect has been replicated, but whether a predicted effect has been
observed. Another way of saying this is that we are not asking whether the observed effect
replicated, but whether the original ordinal claim of the presence of an non-zero effect is
replicated. In the example in Figure 17.2 the replication study has an effect size of 0, so there
is no statistically significant effect, and the original effect did not replicate (in the sense that
repeated the procedure did not yield a significant result).
Let’s take a step back, and consider which statistical test best reflects the question ‘did this
study replicate’. On the one hand it seems reasonable to consider an effect ‘not replicated’ if
there is a statistically significant difference between the effect sizes. However, this can mean
that a non-significant effect in the replication studies leads to a ‘replication’ just because
504

<!-- p.515 -->
17.3. Analyzing Replication Studies.
the effect size estimate is not statistically smaller than the original effect size. On the other
hand, it seems reasonable to consider an effect replicated if it is statistically significant in the
replication study. These two approaches can lead to a conflict, however. Some statistically
significant effects are statistically smaller than the original study. Should these be considered
‘replicated’ or not? We might want to combine both statistical tests, and consider a study
a replication if the effect is both statistically different from 0 (i.e., p < .05 in a traditional
significance test), and the difference in effect sizes is not statistically different from 0 (i.e.,
p > .05 for a test of heterogeneity in a meta-analysis of both effect sizes). We can perform
both tests, and only consider a finding replicated if both conditions are met. Logically, a
finding should then be considered as a non-replication if the opposite is true (i.e., p > .05 for
significance test of the replication study, and p < .05 for the test of heterogeneity).
However, due to the low power of the test for a difference between the effect sizes in the
original and replication study, it is not easy to meet the bar of an informative result. In
practice, many replication studies that do not yield a statistically significant result will also
not show a statistically significant difference as part of the test of heterogeneity. In a preprint
(that we never bothered to resubmit after we received positive reviews) Richard Morey
and I (Richard D. Morey & Lakens, 2016) summarized this problem in our title “Why
most of psychology is statistically unfalsifiable”. If we want to have an informative test for
replication following the criteria outlined above, most tests will be uninformative, and lead
to inconclusive results.
This problem becomes even bigger if we admit that we often consider some effects too small
to matter. S. F. Anderson & Maxwell (2016) mention an additional approach to analyzing
replication studies where we do not just test the difference in effect sizes between an original
and replication study, but combine this with an equivalence test to examine if the difference
– if any – is too small to matter. With very large sample sizes tiny differences between studies
can become statistically significant, which would result in the conclusion that a study did
not replicate, even if the difference is considered too small to matter.
Anderson and Maxwell also point out the importance of incorporating a smallest effect size
of interest when interpreting whether a replication study yields a null effect. For example,
McCarthy et al. (2018) replicated a hostility priming study with an effect size of d = 3.01
in the original study. In a multi-lab replication they observed an effect very close to zero:
d = 0.06, 95% CI = [0.01, 0.12]. This effect was statistically different from the original,
but statistically significant. McCarthy and colleagues argue this effect, even if significant,
is too small to matter, and conclude “Our results suggest that the procedures we used in
this replication study are unlikely to produce an assimilative priming effect that researchers
could practically and routinely detect. Indeed, to detect priming effects as small as the
0.08-scale-unit difference we observed (which works out to approximately d = 0.06, 95% CI
= [0.01, 0.12]), a study would need 4,362 participants in each priming condition to have
80% power with an alpha set to .05.”
Should we consider the replication study with d = 0.06 a successful replication, just because
the effect is significant in a very large sample? As explained in the chapter on equivalence
505

<!-- p.516 -->
Chapter 17. Replication Studies
testing, effects very close to zero are often considered equivalent to the absence of an effect
because the effect is practically insignificant, theoretically smaller than expected, or impossi-
ble to reliably investigate given the resources that researchers have available. As McCarthy
et al. (2018) argue, the very small effect they observed is no longer practically feasible to
study, and psychologists would therefore consider such effects equivalent to a null result. It
is recommended to specify a smallest effect of interest in replication studies, where possible
together with the original author (see the example by Richard D. Morey et al. (2021) below)
and evaluate replication studies with an equivalence test against the smallest effect size of
interest.
As noted above, although ideally we directly test the difference between effect sizes, the
uncertainty in the original effect size estimate when sample sizes are small can lead to a test
with very low power. As we can never increase the sample size of original studies, and we also
can not do science if we can not conclude claims in the literature can not be replicated, we
will need to be pragmatic and develop alternative statistical procedures to claim an effect can
not be replicated. As the large uncertainty in the original effect sizes are the main cause of
the problem, a logical solution is to move to statistical approaches where this uncertainty is
not part of the test. An intuitive approach would be to test if the effect size in the replication
study is statistically smaller than the effect in the original study. In the example above we
would test whether the 95% confidence interval around the effect size in the replication study
excludes the effect in the original study (i.e., 0.6, or 0.592 when converted to Hedges’g).
In essence this is a two-sided test against the original effect size. This is the equivalent of
changing an independent t-test where two groups are compared to a one-sample t-test where
the 95% confidence interval in one group is compared against the observed mean in the
other group, ignoring uncertainty in this other group. We do not accept this approach when
we compare two means, and we should not accept this approach when we compare two
standardized mean differences from an original and replication study. The problem is that
this test will too easily reject the null-hypothesis that the two effects are equal, because it
ignores the variability in one of the two effect sizes.
An alternative approach is to test against a more conservative effect size, and consider an
original finding not replicated if this conservative effect size can be rejected. In practice
researchers are primarily interested in the question whether the effect size in the replication
studyisstatisticallysmallerthattheeffectsizeintheoriginalstudy. Thisquestionsisanswered
by an inferiority test, which is statistically significant if the 90% confidence interval around
the effect size in the replication study does not contain the conservative effect size estimate.
One implementation of an inferiority test is the small telescopes approach (Simonsohn, 2015).
In the small telescopes approach a test is performed against the effect the original study had
33% power to detect. In the example in Figure 17.2 the original study had 33% power to
detect and effect of d = 0.4.
pwr::pwr.t.test(
n = 30,
sig.level = 0.05,
506

<!-- p.517 -->
17.3. Analyzing Replication Studies.
power = 0.33,
type = "two.sample",
alternative = "two.sided"
)
Two-sample t test power calculation
n = 30
d = 0.3988825
sig.level = 0.05
power = 0.33
alternative = two.sided
NOTE: n is number in *each* group
The 95% confidence interval of the replication study shows effects larger than 0.277 can
be rejected, so a 90% confidence interval would be able to reject even smaller effect sizes.
Therefore, the small telescopes approach would allow researchers to conclude that the
original effect could not be replicated. The small telescopes is popular especially when
replicating small original studies, as the smaller the sample size, the larger the effect size the
study had 33% power to detect, and the easier it is to reject in a replication study. This is the
opposite of what happens if we want to test the two effect sizes against each other, where
smaller original studies reduce the power of the test.
A fair point of criticism of the small telescopes approach is that the convention to test
against an effect the original study had 33% power to detect is completely arbitrary. Ideally
researchers would specify the smallest effect size of interest and perform an inferiority test
against the smallest effect that would actually matter. Specifying a smallest effect size of
interest is difficult, however. In some cases researchers involved in the original study might
specify the smallest effect they care about. For example, in a multi-lab replication study of the
action-sentence compatibility effect the researchers who published the original study stated
that they considered an effect of 50 milliseconds or less theoretically negligible (Richard
D. Morey et al., 2021). The large sample size allowed the authors to conclusively reject the
presence of effects as large or larger than were considered theoretically negligible. Another
approach is to set the smallest effect size of interest based on theoretical predictions. Alter-
natively, researchers might set the smallest effect size of interest to be larger than the crud
factor, which is the effect size in a literature due to theoretically uninteresting systematic
noise (Orben & Lakens, 2020). For example, C. J. Ferguson & Heene (2021) suggests a
smallest effect size of interest of r = 0.1 (or d = 0.2) because such effect sizes can be observed
for nonsensical variables, and are likely purely driven by (methodological) confounds.
Another approach that has been proposed is to combine the effect size of the original study
and the replication study in a meta-analysis, and test whether the meta-analytic effect is
statistically different from zero. This approach is interesting if there is no bias, but when
507

<!-- p.518 -->
Chapter 17. Replication Studies
there is bias the weakness of this approach outweighs its usefulness. As publication bias and
selection bias inflated effect sizes the meta-analytic effect size will also be inflated. This in
turn inflates the probability that the meta-analytic effect size is statistically significant, when
there is no effect.
17.4 Replication studies or lower alpha levels?
Statistically minded researchers sometimes remark that there is no difference in the Type
1 error probability when a single study with a lower alpha level is used to test a hypothesis
(say 0.05 x 0.05 = 0.0025) compared to when the same hypothesis is tested in two studies,
each at an alpha level of 0.05. This is correct, but in practice it is not possible to replace
the function of replication studies to decrease the Type 1 error probability with directly
lowering alpha levels in single studies. Lowering the alpha level to a desired Type 1 error
probability would require that scientists 1) can perfectly predict how important a claim will
be in the future, and 2) are able to reach consensus on the Type 1 error rate they collectively
find acceptable for each claim. Neither is true in practice. First, it is possible that a claim
becomes increasingly important in a research area, for example because a large number of
follow-up studies cite the study and assume the claim is true. This increase in importance
might convince the entire scientific community that it is worthwhile if the Type 1 error
probability is reduced by performing a replication study, as the importance of the original
claim has made a Type 1 error more costly (Isager et al., 2023). For claims no one builds on,
no one will care about reducing the Type 1 error probability. How important a claim will
be for follow-up research can not be predicted in advance.
The second reason to reduce the probability of Type 1 errors through replications is that
there are individual differences between researchers in when they believe a finding is satis-
factorily demonstrated. As Popper writes: “Every test of a theory, whether resulting in its
corroboration or falsification, must stop at some basic statement or other which we decide to
accept.” “This procedure has no natural end. Thus if the test is to lead us anywhere, nothing
remains but to stop at some point or other and say that we are satisfied, for the time being.”
Different researchers will have different thresholds for how satisfied they are with the error
probability associated with a claim. Some researchers are happy to accept a claim when
the Type 1 error probability is 10%, while more skeptical researchers would like to see it
reduced to 0.1% before building on a finding. Using a lower alpha level for a single study
does not give scientists the flexibility to lower Type 1 error probabilities as the need arises,
while performing replication studies does. It is a good idea to think carefully about the
desired Type 1 error rate for studies, and if Type 1 errors are costly, researchers can decide to
use a lower alpha level than the default level of 0.05 (Maier & Lakens, 2022). But replication
studies will remain necessary in practice to further reduce the probability of a Type 1 error
as claims increase in importance, or for researchers who are more skeptical about a claim.
There is another reason why it is more beneficial to use independent replication studies to
reduce the error rate, compared to performing studies with a lower alpha level. If others are
508
