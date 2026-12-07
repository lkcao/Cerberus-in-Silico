# Using p-values to test a hypothesis > Lindley's paradox

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 21-22. Cite as [Lakens/007_lindley_s_paradox.md p.N].

<!-- p.21 -->
1.5. Lindley’s paradox
When there is no true effect, and test assumptions are met, p-values for a t-test are uniformly
distributed. This means that every p-value is equally likely to be observed when the null
hypothesis is true. In other words, when there is no true effect, a p-value of 0.08 is just as
likely as a p-value of 0.98. I remember thinking this was very counterintuitive when I first
learned about uniform p-value distributions (after completing my PhD). But it makes sense
that p-values are uniformly distributed when we remember that, when 𝐻0 is true, alpha %
of the p-values should fall below the alpha level, whichever alpha level we set. Hence, if we
set alpha to 0.01, 1% of the observed p-values should fall below 0.01, and if we set alpha to
0.12, 12% of the observed p-values should fall below 0.12. This can only happen if p-values
are uniformly distributed when the null hypothesis is true. Note that the uniform p-value
distribution only emerges if the distribution of the test statistic is continuous (e.g., such as
for the t-test), and not if the distribution of the test statistic is discrete (e.g., in the case of
the chi-squared test see Wang et al. (2019)). You can examine this behavior by setting the
means of both groups to the same value, or the power to 5%, in the interactive simulations
above.
1.5 Lindley's paradox
As statistical power increases, some p-values below 0.05 (e.g., p = 0.04) can be more likely
when there is no effect than when there is an effect. This is known as Lindley’s paradox
(Lindley, 1957), or sometimes the Jeffreys-Lindley paradox (Spanos, 2013). Because the
distribution of p-values is a function of the statistical power (Cumming, 2008), the higher
the power, the more right-skewed the p-value distribution becomes (i.e., the more likely
it becomes that small p-values will be observed). When there is no true effect, p-values are
uniformly distributed, and 1% of observed p-values fall between 0.04 and 0.05. When there
is a true effect and the statistical power is extremely high, not only will most p-values fall
below 0.05; in fact, most p-values will fall well below 0.01. In Figure 1.2 we see that, with a
true effect and high power, very small p-values (e.g., 0.001) are more likely to be observed
when there is an effect than when there is no effect (e.g., the dotted black curve representing
99% power falls above the grey horizontal line representing the uniform distribution when
the null is true for a p-value of 0.01).
Yet perhaps surprisingly, observing a p-value of 0.04 is more likely when the null hypothesis
(𝐻0) is true than when the alternative hypothesis (𝐻1) is true and we have very high power,
as illustrated by the fact that in Figure 1.2 the density of the p-value distribution at p =
0.04 is higher if the null hypothesis is true than when the alternative hypothesis is true and
a test has 99% power. Lindley’s paradox shows that a p-value of for example 0.04 can be
statistically significant, but at the same time provides evidence for the null hypothesis. From
a Neyman-Pearson approach we have made a claim that has a maximum error rate of 5%, but
from a likelihood or Bayesian approach, we should conclude that our data provides evidence
in favor of the null hypothesis, relative to the alternative hypothesis. Lindley’s paradox
illustrates when different statistical philosophies would reach different conclusions, and why
11

<!-- p.22 -->
Chapter 1. Using p-values to test a hypothesis
a p-value cannot directly be interpreted as a measure of evidence, without taking the power
of the test into account. Although a strict application of the Neyman-Pearson approach
does not require it, researchers might desire to prevent situations where a frequentist rejects
the null hypothesis based on p < 0.05, when the evidence in the test favors the null hypothesis
over the alternative hypothesis. This can be achieved by lowering the alpha level as a function
of the sample size (Good, 1992; Leamer, 1978; Maier & Lakens, 2022), as explained in the
chapter on error control.
p−value distribution for d = 0, 50% power, and 99% powe
p−value
Density
0.00
0.15
0.30
0.45
0.60
0.75
0.90
Figure 1.2: P-value distribution for 0 (grey horizontal line, 50 percent power (black solid
curve), and 99 percent power (black dotted curve, where p-values just below
0.05 are more likely when 𝐻0 is true than when 𝐻1 is true).
1.6 Correctly reporting and interpreting p-values
Although from a strict Neyman-Pearson perspective it is sufficient to report that p < 𝛼or that
p > 𝛼, researchers should always report exact p-values. This facilitates the re-use of results
for secondary analyses (Appelbaum et al., 2018), and allows other researchers to compare
the p-value to an alpha level they would have preferred to use (Lehmann & Romano, 2005).
Because claims are made using a methodological procedure with known maximum error
rates, a p-value never allows you to state anything with certainty. Even if we set the alpha
level to 0.000001, any single claim can be an error, Fisher (1935) reminds us, ‘for the “one
chance in a million” will undoubtedly occur, with no less and no more than its appropriate
frequency, however surprised we may be that it should occur to us”. This is the reason that
12
