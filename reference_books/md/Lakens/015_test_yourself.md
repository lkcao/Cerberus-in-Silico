# Using p-values to test a hypothesis > Test Yourself

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 38-38. Cite as [Lakens/015_test_yourself.md p.N].

<!-- p.38 -->
Chapter 1. Using p-values to test a hypothesis
the main factors is the true mean difference. If we were Omniscient Jones, and we knew
the true mean difference (e.g., a difference between the two groups of 0.5 scale points),
we would know the statistical power of our test. The statistical power is the probability
that we will find a significant result, if the alternative model is true (i.e., if there is a true
effect). For example, reading the text in the left bar in the app, we see that with N = 50 per
group, an alpha level of 0.05, and a true mean difference of 0.5, the probability of finding
a significant result (or the statistical power) is 69.69%. If we were to observe a significant
effect in this scenario (e.g., p = 0.03) it is not true that there is a 97% probability that an exact
replication of the study (with the same sample size) would again yield a significant effect.
The probability that a study yields a significant effect when the alternative hypothesis is true
is determined by the statistical power — not by the p-value in a previous study.
What we can generally take away from this last misconception is the fact that the probability
of replication depends on the presence versus the absence of a true effect. In other words, as
stated above, if a true effect exists then the level of statistical power informs us about how
frequently we should observe a significant result (i.e., 80% power means we should observe
significant result 80% of the time). On the other hand, if the null hypothesis is true (e.g., the
effect is 0) then significant results will be observed only with a frequency approaching the
chosen alpha level in the long run (i.e., a 5% Type 1 error rate if an alpha of 0.05 is chosen).
Therefore, if the original study correctly observed an effect, the probability of a significant
result in a replication study is determined by the statistical power, and if the original study
correctly observed no significant effect, the probability of a significant effect in a replication
study is determined by the alpha level. In practice, many other factors determine whether an
effect will replicate. The only way to know if an effect will replicate, is to replicate it. If you
want to explore how difficult it is to predict whether findings in the literature will replicate
you can perform this test by 80.000 Hours.
1.8 Test Yourself
1.8.1 Questions about which p-values you can expect
Answer each question. Then click the ‘Show Answers’ button at the bottom of this set of
questions to check which questions you answered correctly.
Copy the code below to R and run the code. You can click the ‘clipboard’ icon on the top
right of the code section to copy all the code to your clipboard, so you can easily paste it into
R.
nsims <- 100000 # number of simulations
m <- 106 # mean sample
n <- 26 # set sample size
28
