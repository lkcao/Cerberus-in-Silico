# Equivalence Testing and Interval Hypotheses > Specifying the SESOI using the small telescopes approach

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 274-280. Cite as [Lakens/133_specifying_the_sesoi_using_the_small_telescopes.md p.N].

<!-- p.274 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
9.10 Specifying a SESOI based on a cost-benefit analysis
Another principled approach to justify a smallest effect size of interest is to perform a cost-
benefit analysis. Research shows that cognitive training may improve mental abilities in
older adults which might benefit older drivers (Ball et al., 2002). Based on these findings,
Viamonte, Ball, and Kilgore (2006) performed a cost-benefit analysis and concluded that
based on the cost of the intervention ($247.50), the probability of an accident for drivers
olderthan75(p=0.0710),andthecostofanaccident($22,000),performingtheintervention
on all drivers aged 75 or older was more efficient than not intervening or only intervening
after a screening test. Furthermore, sensitivity analyses revealed that intervening for all
drivers would remain beneficial as long as the reduction in collision risk is 25%. Therefore, a
25% reduction in the probability of elderly above 75 getting into a car accident could be set
as the smallest effect size of interest.
For another example, economists have examined the value of a statistical life, based on
willingness to pay to reduce the risk of death, at $1.5 - $2.5 million (in the year 2000, in
western countries, see Mrozek & Taylor (2002)). Building on this work, Abelson (2003)
calculated the willingness to pay to prevent acute health issues such as eye irritation at
about $40-$50 per day. A researcher may be examining a psychological intervention that
reduces the amount of times people touch their face close to their eyes, thereby reducing
eye irritations caused by bacteria. If the intervention costs $20 per year to administer, it
therefore should reduce the average number of days with eye irritation in the population by
at least 0.5 days for the intervention to be worth the cost. A cost-benefit analysis can also
be based on the resources required to empirically study a very small effect when weighed
against the value this knowledge would have for the scientific community.
9.11 Specifying the SESOI using the small telescopes ap-
proach
Ideally, researchers who publish empirical claims would always specify which observations
would falsify their claim. Regrettably, this is not yet common practice. This is particularly
problematic when a researcher performs a close replication of earlier work. Because it is
never possible to prove an effect is exactly zero, and the original authors seldom specify
which range of effect sizes would falsify their hypotheses, it has proven to be very difficult to
interpret the outcome of a replication study (S. F. Anderson & Maxwell, 2016). When does
the new data contradict the original finding?
Consider a study in which you want to test the idea of the wisdom of crowds. You ask 20
people to estimate the number of coins in a jar, expecting the average to be very close to
the true value. The research question is whether the people can on average correctly guess
the number of coins, which is 500. The observed mean guess by 20 people is 550, with
a standard deviation of 100. The observed difference from the true value is statistically
264

<!-- p.275 -->
9.11. Specifying the SESOI using the small telescopes approach
significant, t(19)=2.37, p = 0.0375, with a Cohen’s d of 0.5. Can it really be that the group
average is so far off? Is there no Wisdom of Crowds? Was there something special about the
coins you used that make it especially difficult to guess their number? Or was it just a fluke?
You set out to perform a close replication of this study.
You want your study to be informative, regardless of whether there is an effect or not. This
means you need to design a replication study that will allow you to draw an informative
conclusion, regardless of whether the alternative hypothesis is true (the crowd will not
estimate the true number of coins accurately) or whether the null hypothesis is true (the
crowd will guess 500 coins, and the original study was a fluke). But since the original
researcher did not specify a smallest effect size of interest, when would a replication study
allow you to conclude the original study is contradicted by the new data? Observing a mean
of exactly 500 would perhaps be considered by some to be quite convincing, but due to
random variation you will (almost) never find a mean score of exactly 500. A non-significant
result can’t be interpreted as the absence of an effect, because your study might have too
small a sample size to detect meaningful effects, and the result might be a Type 2 error. So
how can we move forward and define an effect size that is meaningful? How can you design
a study that has the ability to falsify a previous finding?
Uri Simonsohn (2015) defines a small effect as “one that would give 33% power to the
original study”. In other words, the effect size that would give the original study odds of 2:1
against observing a statistically significant result if there was an effect. The idea is that if the
original study had 33% power, the probability of observing a significant effect, if there was a
true effect, is too low to reliably distinguish signal from noise (or situations where there is a
true effect from situations where there is no true effect). Simonsohn (2015, p. 561) calls
this the small telescopes approach, and writes: “Imagine an astronomer claiming to have
found a new planet with a telescope. Another astronomer tries to replicate the discovery
using a larger telescope and finds nothing. Although this does not prove that the planet
does not exist, it does nevertheless contradict the original findings, because planets that are
observable with the smaller telescope should also be observable with the larger one.”
Although this approach to setting a smallest effect size of interest (SESOI) is arbitrary (why
not 30% power, or 35%?) it suffices for practical purposes (and you are free to choose a
power level you think is too low). The nice thing about this definition of a SESOI is that if
you know the sample size of the original study, you can always calculate the effect size that
study had 33% power to detect. You can thus always use this approach to set a smallest effect
size of interest. If you fail to find support for an effect size the original study has 33% power
to detect, it does not mean there is no true effect, and not even that the effect is too small to
be of any theoretical or practical interest. But using the small telescopes approach is a good
first step, since it will get the conversation started about which effects are meaningful and
allows researchers who want to replicate a study to specify when they would consider the
original claim falsified.
With the small telescopes approach, the SESOI is based only on the sample size in the original
study. A smallest effect size of interest is set only for effects in the same direction. All effects
265

<!-- p.276 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
smaller than this effect (including large effects in the opposite direction) are interpreted
as a failure to replicate the original results. We see that the small telescopes approach is a
one-sided equivalence test, where only the upper bound is specified, and the smallest
effect size of interest is determined based on the sample size of the original study. The test
examines if we can reject effects as large or larger than the effect the original study has 33%
power to detect. It is a simple one-sided test, not against 0, but against a SESOI.
For example, consider our study above in which 20 guessers tried to estimate the number of
coins. The results were analyzed with a two-sided one-sample t-test, using an alpha level
of 0.05. To determine the effect size that this study had 33% power for, we can perform a
sensitivity analysis. In a sensitivity analysis we compute the required effect size given the
alpha, sample size, and desired statistical power. Note that Simonsohn uses a two-sided
test in his power analyses, which we will follow here – if the original study reported a pre-
registered directional prediction, the power analysis should be based on a one-sided test. In
this case, the alpha level is 0.05, the total sample size is 20, and the desired power is 33%.
We compute the effect size that gives us 33% power and see that it is a Cohen’s d of 0.358.
This means we can set our smallest effect size of interest for the replication study to d =
0.358. If we can reject effects as large or larger than d = 0.358, we can conclude that the
effect is smaller than anything the original study had 33% power for. The screenshot below
illustrates the correct settings in G*Power, and the code in R is:
library("pwr")
pwr::pwr.t.test(
n = 20,
sig.level = 0.05,
power = 0.33,
type = "one.sample",
alternative = "two.sided"
)
One-sample t test power calculation
n = 20
d = 0.3577466
sig.level = 0.05
power = 0.33
alternative = two.sided
266

<!-- p.277 -->
9.11. Specifying the SESOI using the small telescopes approach
Figure 9.6: Screenshot illustrating a sensitivity power analysis in G*Power to compute the
effect size an original study had 33% power to detect.
Determining the SESOI based on the effect size the original study had 33% power to detect
has an additional convenient property. Imagine the true effect size is actually 0, and you
perform a statistical test to see if the data is statistically smaller than the SESOI based on the
small telescopes approach (which is called an inferiority test). If you increase the sample size
by 2.5 times, you will have approximately 80% power for this one-sided equivalence test,
assuming the true effect size is exactly 0 (e.g., d = 0). People who do a replication study can
267

<!-- p.278 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
follow the small telescope recommendations, and very easily determine both the smallest
effect size of interest, and the sample size needed to design an informative replication study,
assuming the true effect size is 0 (but see the section above for a-priori power analyses where
you want to test for equivalence, but do not expect a true effect size of 0).
The figure below, from Simonsohn (2015) illustrates the small telescopes approach using
a real-life example. The original study by Zhong and Liljenquist (2006) had a tiny sample
size of 30 participants in each condition and observed an effect size of d = 0.53, which was
barely statistically different from zero. Given a sample size of 30 per condition, the study
had 33% power to detect effects larger than d = 0.401. This “small effect” is indicated by the
green dashed line. In R, the smallest effect size of interest is calculated using:
pwr::pwr.t.test(
n = 30,
sig.level = 0.05,
power = 1/3,
type = "two.sample",
alternative = "two.sided"
)
Two-sample t test power calculation
n = 30
d = 0.401303
sig.level = 0.05
power = 0.3333333
alternative = two.sided
NOTE: n is number in *each* group
Note that 33% power is a rounded value, and the calculation uses 1/3 (or 0.3333333…).
268

<!-- p.279 -->
9.11. Specifying the SESOI using the small telescopes approach
Figure 9.7: Example used in Simonsohn (2015) of an original study and two replication
studies.
We can see that the first replication by Gámez and colleagues also had a relatively small
sample size (N = 47, compared to N = 60 in the original study), and was not designed to
yield informative results when interpreted with a small telescopes approach. The confidence
interval is very wide and includes the null effect (d = 0) and the smallest effect size of interest
(d = 0.401). Thus, this study is inconclusive. We can’t reject the null, but we can also not
reject effect sizes of 0.401 or larger that are still considered to be in line with the original result.
The second replication has a much larger sample size, and tells us that we can’t reject the
null, but we can reject the smallest effect size of interest, suggesting that the effect is smaller
than what is considered an interesting effect based on the small telescopes approach.
Although the small telescope recommendations are easy to use, one should take care not to
turn any statistical procedure into a heuristic. In our example above with the 20 referees,
a Cohen’s d of 0.358 would be used as a smallest effect size of interest, and a sample size
of 50 would be collected (2.5 times the original 20), but if someone would make the effort
to perform a replication study, it would be relatively easy to collect a larger sample size.
Alternatively, had the original study been extremely large, it would have had high power for
effects that might not be practically significant, and we would not want to collect 2.5 times
as many observations in a replication study. Indeed, as Simonsohn writes: “whether we need
2.5 times the original sample size or not depends on the question we wish to answer. If we
are interested in testing whether the effect size is smaller than d33%, then, yes, we need about
269

<!-- p.280 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
2.5 times the original sample size no matter how big that original sample was. When samples
are very large, however, that may not be the question of interest.” Always think about the
question you want to ask, and design the study so that it provides an informative answer
for a question of interest. Do not automatically follow a 2.5 times n heuristic, and always
reflect on whether the use of a suggested procedure is appropriate in your situation.
9.12 Setting the Smallest Effect Size of Interest to the Minimal
Statistically Detectable Effect
Given a sample size and alpha level, every test has a minimal statistically detectable effect.
For example, given a test with 86 participants in each group, and an alpha level of 5%, only
t-tests which yield a t ≥1.974 will be statistically significant. In other words, t = 1.974 is the
critical t-value. Given a sample size and alpha level, the critical t-value can be transformed
into a critical d-value. As visualized in Figure 9.8, with n = 50 in each group and an alpha
level of 5% the critical d-value is 0.4. This means that only effects larger than 0.4 will yield a
p < 0.05. The critical d-value is influenced by the sample size per group, and the alpha level,
but does not depend on the the true effect size.
Figure 9.8: Null and alternative distribution with Type 1 and Type 2 error indicating the
smallest effect size that will be statistically significant with n = 50 per condition.
It is possible to observe a statistically significant test result if the true effect size is smaller
than the critical effect size. Due to random variation, it is possible to observe a larger value
in a sample than is the true value in the population. This is the reason the statistical power
of a test is never 0 in a null hypothesis significance test. As illustrated in Figure 9.9, even if
the true effect size is smaller than the critical value (i.e., if the true effect size is 0.2) we see
270
