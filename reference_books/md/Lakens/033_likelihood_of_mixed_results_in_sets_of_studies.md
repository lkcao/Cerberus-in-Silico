# Likelihoods > Likelihood of mixed results in sets of studies

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 89-91. Cite as [Lakens/033_likelihood_of_mixed_results_in_sets_of_studies.md p.N].

<!-- p.89 -->
3.2. Likelihood of mixed results in sets of studies
likely than another hypothesis, does not mean that there isn’t a third hypothesis that is even
more likely.
0.0
0.2
0.4
0.6
0.8
1.0
0.00
0.04
0.08
p
Likelihood
Likelihood Ratio: 803462.49
Figure 3.7: Computing a likelihood ratio for p = 0.3 relative to p = 0.8 when observing p =
0.5 in 100 coin flips.
3.2 Likelihood of mixed results in sets of studies
Science is a cumulative process, and we should evaluate lines of research, not single studies.
One big problem in the scientific literature is that nonsignificant results are often never
published (Fanelli, 2010; Franco et al., 2014). At the same time, because the statistical power
of hypothesis tests is never 100% (and often much lower), it is a mathematical reality that it is
unlikely (or “too good to be true”) that a set of multiple studies yields exclusively significant
results. (Francis, 2014; Schimmack, 2012). We can use binomial likelihoods to examine
how likely it is to observe mixed results, and understand when mixed results are nevertheless
strong evidence for the presence of an effect. The following is largely based on Lakens & Etz
(2017).
The probability of observing a significant or nonsignificant result in a study depends on
the Type 1 error rate (𝛼), the statistical power of the test (1 - 𝛽), and the probability that
the null hypothesis is true (Wacholder et al., 2004). There are four possible outcomes of
a study: a true positive, a false positive, a true negative, and a false negative. When 𝐻0 is
true, the probability of observing a false positive depends on the 𝛼level or the Type 1 error
rate (e.g., 5%). When 𝐻1 is true, the probability of observing a true positive depends on the
79

<!-- p.90 -->
Chapter 3. Likelihoods
statistical power of the performed test (where an often recommended minimum is 80%),
which in turn depends on the 𝛼level, the true effect size, and the sample size. With an 𝛼
level of 5%, and when 𝐻0 is true, a false positive will occur with a 5% probability (as long as
error rates are controlled, e.g., in preregistered studies) and a true negative will occur with a
95% probability. When a test has 80% power, and 𝐻1 is true, a true positive has a probability
of 80%, and a false negative has a probability of 20%.
If we perform multiple studies, we can calculate the binomial probability that we will
observe a specific number of significant and non-significant findings (Hunt, 1975; Ioannidis
& Trikalinos, 2007). For example, we can calculate the probability of finding exactly two
significant results out of three studies assuming the null hypothesis is true. When 𝐻0 is true,
the probability of significant results equals the 𝛼level, and thus when the 𝛼level is carefully
controlled (e.g., in preregistered studies) the probability of observing a significant result (p)
= 0.05. That is, when k = 2, n = 3, and p = .05, the binomial probability function tells us
that the probability of finding exactly two significant results in three studies is 0.007 (0.05 ×
0.05 × 0.95 = 0.002375, and there are three orders in which two of the three results can be
observed, so 0.002375 × 3 = 0.007).
To calculate the likelihood assuming 𝐻1 is true, we need to make an assumption about the
power in each study. Let’s provisionally assume all studies were powered at 80% and thus p
= .80. The probability of observing exactly two significant results in three studies, assuming
a power of 0.8, is 0.384 (0.8 × 0.8 × 0.2 = 0.128, and with three orders in which two of the
three results can be significant, 0.128 × 3 = 0.384). In other words, if you set out to perform
3 studies, your hypothesis is correct, and you test your hypothesis with 80% power, there
is a 38.4% probability of observing 2 out of 3 significant results, and a 9.6% probability of
observing 1 out of 3 significant results (and for an extremely unlucky individual, a 0.8%
probability of not finding any significant results in three studies, even though there is a
true effect). Unless power is extremely high, mixed results should be expected in sets of
studies.
Both likelihoods at p = .05 and p = .80 are highlighted in the interactive figure below by the
circles on the dotted vertical lines. We can use the likelihood of the data assuming 𝐻0 or 𝐻1
is true to calculate the likelihood ratio, 0.384/0.007 = 53.89, which tells us that the observed
outcome of exactly two significant results out of three studies is 53.89 times more likely
when 𝐻1 is true and studies had 80% power, than when 𝐻0 is true and studies have a carefully
controlled 5% Type 1 error rate. Using Royall’s (1997) proposed values for likelihood ratios
of 8 and 32 as benchmarks of moderately strong and strong evidence, respectively, this
implies that finding two significant results out of the three studies could be considered
strong evidence for 𝐻1, assuming 80% power. The interactive calculator below allows you
to explore these calculations for any combination of studies, significant results, Type I error
rate, and power.
An interactive calculator for these calculations is available at https://shiny.ieis.tue.nl/mixed_
results_likelihood/.
80

<!-- p.91 -->
3.3. Likelihoods for t-tests
In sets of studies, the likelihood ratio in favor of 𝐻1 versus 𝐻0 after observing a mix of
significant and nonsignificant findings can become surprisingly large. Even though the
evidence appears to be mixed, there is actually strong evidence in favor of a true effect.
For example, when a researcher performs six studies with 80% power and a 5% alpha level
and finds three significant outcomes and three nonsignificant outcomes, the cumulative
likelihood ratio is convincingly large at 38-to-1 in favor of 𝐻1 to consider the set of studies
strong evidence for a true effect. Intuitively, researchers might not feel convinced by a set of
studies where three out of six results were statistically significant. But if we do the math, we
see that such a set of studies can be very strong evidence in favor of a true effect. A better
understanding of these probabilities might be an important step in mitigating the negative
effects of publication bias.
Hopefully, researchers will become more inclined to submit nonsignificant findings for
publication when they have a better understanding of the evidential value in lines of research
with mixed results. Publishing all studies that were performed in any given line will reduce
publication bias, and increase the informational value of the data in the scientific literature.
Expecting all studies in lines of research to be statistically significant is not reasonable,
and it is important that researchers develop more realistic expectations if they are to draw
meaningful inferences from lines of research. We don’t have a very good feeling for what real
patterns of studies look like, because we are continuously exposed to a scientific literature
that does not reflect reality. Almost all multiple study papers in the scientific literature
present only statistically significant results, even though this is unlikely given the power
of these studies, and the probability that we would only study correct predictions (Scheel,
Schijen, et al., 2021). Educating researchers about binomial probabilities and likelihood
ratios is a straightforward way to develop more realistic expectations about what research
lines that contain evidential value in favor of 𝐻1 actually look like.
3.3 Likelihoods for t-tests
So far we have computed likelihoods for binomial probabilities, but likelihoods can be
computed for any statistical model (Glover & Dixon, 2004; Pawitan, 2001). For example, we
can compute the relative likelihood of observing a particular t-value under the null and an
alternative hypothesis as illustrated in Figure 3.8. Of course, the observed data is most likely
if we assume that the observed effect equals the true effect, but examining the likelihood
reveals that there are many alternative hypotheses that are relatively more likely than the
null hypothesis. This also holds when observing non-significant results, which can be more
likely under an alternative hypothesis of interest, than under the null hypothesis. This is
one of the reasons why it is incorrect to say that there is no effect when p > 𝛼(see p-value
misconception 1).
81
