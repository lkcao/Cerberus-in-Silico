# Asking Statistical Questions > Directional (One-Sided) versus Non-Directional (Two-Sided) Tests

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 131-133. Cite as [Lakens/061_directional_one_sided_versus_non_directional_two.md p.N].

<!-- p.131 -->
5.10. Directional (One-Sided) versus Non-Directional (Two-Sided) Tests
Second, for a hypothesis test to be interesting you need to have designed an informative
study. When designing a study, you need to be able to make sure that the methodological
rule provides a severe test, where you are likely to corroborate a prediction if it is correct,
while at the same time fail to corroborate a prediction when it is wrong (Mayo, 2018). If the
world champion in darts and I stand 20 inches away from a dart board and can just push
the dart in the location where we want it to end up, it is not possible to show my lack of
skill. If we are both are blindfolded and throwing the darts from 100 feet, it is not possible
for the world champion to display their skill. In a hypothesis test, the statistical severity of a
test is determined by the error rates. Therefore, a researcher needs to be able to adequately
control error rates to perform a test of a hypothesis with high informational value.
By now it is hopefully clear that hypothesis tests are a very specific tool, that answer a very
specific question: After applying a methodological rule to observed data, which decision
should I make if I do not want to make incorrect decisions too often? If you have no desire
to use a methodological procedure to decide between competing theories, there is no real
reason to report the results of a hypothesis test. Even though it might feel like you should
test a hypothesis when doing research, carefully thinking about the statistical question you
want to ask might reveal that alternative statistical approaches, such as describing the data
you have observed, quantifying your personal beliefs about hypotheses, or reporting the
relative likelihood of data under different hypotheses might be the approach that answers
the question you really want to know.
5.10 Directional
(One-Sided)
versus
Non-Directional
(Two-
Sided) Tests
As explained above, one way to increase the riskiness of a prediction is by performing a
directional test. Interestingly, there is quite some disagreement about whether the statistical
question you ask in a study should be directional (meaning that only effects in a predicted
direction will lead to rejection of the null hypothesis) or non-directional (meaning that
effects in either direction will lead to the rejection of the null-hypothesis). For example,
Baguley (2012) writes “one-sided tests should typically be avoided” because researchers are
rarely willing to claim an effect in the non-predicted direction is non-significant, regardless of
howlargeitis. Atthesametime, Jones(1952)hasstated: “Sincethetestofthenullhypothesis
against a one-sided alternative is the most powerful test for all directional hypotheses, it is
strongly recommended that the one-tailed model be adopted wherever its use is appropriate”,
and Cho & Abe (2013) complain about the “widespread overuse of two-tailed testing for
directional research hypotheses tests”. Let’s reflect on some arguments for or against the
choice to perform a one-sided test.
First, it is clear that a directional test provides a clear advantage in statistical power. As
Figure 5.5 shows, the ratio of the sample for a non-directional versus a directional test means
that approximately 80% of the sample size of a non-directional test is required to achieve the
121

<!-- p.132 -->
Chapter 5. Asking Statistical Questions
same power in a directional test (the exact benefit depends on the power and effect size, as
seen in the figure below).
0.70
0.75
0.80
0
1
2
3
Effect size (d)
Ratio One−sided/Two−sided Sample Size
power
50
80
95
Figure 5.5: Ratio of the required sample size for a one-sample t-test for a non-directional/di-
rectional test to achieve 50%, 80% or 95% power.
Because in a directional test the alpha level is used for only one tail of the distribution, the
critical test value is lower, and all else equal, power is higher. This reduction of the critical
value required to declare a statistically significant effect has been criticized because it leads to
weaker evidence. For example, Schulz & Grimes (2005) write: “Using a one-sided test in
sample size calculations to reduce required sample sizes stretches credulity.”. This is trivially
true: Any change to the design of a study that requires a smaller sample size reduces the
strength of the evidence you collect, since the strength of evidence is inherently tied to the
total number of observations. However, it conflates two types of statistical philosophies,
namely a likelihoodist approach, which aims to quantify relative evidence, and a frequentist
approach, which aims to provide a procedure to make claims with a maximum error rate.
There is a difference between designing a study that yields a certain level of evidence, and
a study that adequately controls the error rates when performing a hypothesis test. If you
desire a specific level of evidence, design a study that provides this desired level of evidence.
If you desire to control the error rate of claims, then that error rate is at most 5% as long as
the alpha level is 5%, regardless of whether a one-sided or two-sided test is performed.
Note that there is a subtle distinction between a directional and a one-sided test (Baguley,
2012). Although the two terms overlap when performing a t-test, they do not overlap for
an F-test. The F-value and the t-value are related: 𝑡2 = 𝐹. This holds as long as the df1 = 1
122

<!-- p.133 -->
5.10. Directional (One-Sided) versus Non-Directional (Two-Sided) Tests
(e.g., F(1, 100), or in other words as long as only two groups are compared. We can see in
Figure 5.6 that the two distributions touch at t = 1 (as 1^2 = 1), and that the F-test has no
negative values due to the squared nature of the distribution. The critical t-value, squared,
of a non-directional t-test with a 5% error rate equals the critical F-value for an F-test, which
is always one-sided, with a 5% error rate. Due to the ‘squared’ nature of an F-test, an F-test
is always non-directional. You can logically not halve the p-value in an F-test to perform a
‘one-sided’ test, because you can’t have a directional F-test. When comparing two groups,
you can use a t-test instead of an F-test, which can be directional.
F−distribution, df1 =  1 , df2 =  100
F− or t−value
Density
−5
−3
−1
0
1
2
3
4
5
6
7
8
Figure 5.6: Distribution and rejection areas for a two-sided t-test and the corresponding
F-test with df1 = 1 and df2 = 100.
A final concern raised against one-sided tests is that surprising findings in the opposite
direction might be meaningful, and should not be ignored. I agree, but this is not an
argument against one-sided testing. The goal in hypothesis testing is, not surprisingly, to
test a hypothesis. If you have a directional hypothesis, a result in the opposite direction can
never confirm your hypothesis. It can lead one to create a new hypothesis, but this new
hypothesis should be tested on a new dataset (de Groot, 1969). It makes sense to describe
an unexpected effect in the opposite direction of your prediction, but there is a difference
between describing data, and testing a hypothesis. A one-sided hypothesis test does not
prohibit researchers from describing unexpected data patterns. And if you really want to
test if there is an effect in either direction, simply preregister a two-sided test.
123
