# Using p-values to test a hypothesis > Which p-values can you expect?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 19-21. Cite as [Lakens/006_which_p_values_can_you_expect.md p.N].

<!-- p.19 -->
1.4. Which p-values can you expect?
data:
df_long$rating by df_long$`Friend Group`
t = 2.5175, df = 18, p-value = 0.02151
alternative hypothesis: true difference in means between group Friends of Daniel and
group Friends of Kyra is not equal to 0
↪
95 percent confidence interval:
0.1654875 1.8345125
sample estimates:
mean in group Friends of Daniel
mean in group Friends of Kyra
8.7
7.7
We can plot the t-distribution (for df = 18) and highlight the two tail areas that start at the
t-values of 2.5175 and -2.5175.
−4
−2
0
2
4
0.0
0.1
0.2
0.3
0.4
t−distribution
t−value
Density
Figure 1.1: A t-distribution with 18 degrees of freedom.
1.4 Which p-values can you expect?
In a very educational video about the ‘Dance of the p-values’, Geoff Cumming explains
that p-values vary from experiment to experiment. However, this is not a reason to ‘not
trust p’ as he mentions in the video. Instead, it is important to clearly understand p-value
distributions to prevent misconceptions. Because p-values are part of frequentist statistics,
we need to examine what we can expect in the long run. Because we never do the same
experiment hundreds of times, and we do only a very limited number of studies in our
9

<!-- p.20 -->
Chapter 1. Using p-values to test a hypothesis
lifetime, the best way to learn about what we should expect in the long run is through
computer simulations.
Take a moment to try to answer the following two questions. Which p-values can you expect
to observe if there is a true effect, and you repeat the same study 100000 times? And which
p-values can you expect if there is no true effect, and you repeat the same study one-hundred
thousand times? If you don’t know the answer, don’t worry - you will learn it now. But if
you don’t know the answer, it is worth reflecting on why you don’t know the answer about
such an essential aspect of p-values. If you are like me, you were simply never taught this.
But as we will see, it is essential to a solid understanding of how to interpret p-values.
Which p-values you can expect is completely determined by the statistical power of the
study, or in other words the probability that you will observe a significant effect if there is a
true effect. The statistical power ranges from 0 to 1. We can illustrate this by simulating
independent t-tests. The idea is that we simulate reaction times for two groups of people.
We know the standard deviation of reaction times in this task is 75 ms. We will set the mean
reaction time in one simulated group to 100 ms, and in the other simulated group to 130 ms.
We are testing whether people in one group have a different reaction time from the other
group (and we know the correct answer is ‘yes’, because we made it so in the simulation).
The interactive visualization below runs this simulation. In each simulated experiment,
n = 49 reaction times are drawn from a normal distribution for each group (by default:
M = 100 ms and M = 130 ms, SD = 75 ms), an independent t-test is performed, and the
p-value is stored. After all simulations are complete, the distribution of p-values is plotted as
a histogram. Use the inputs to change the group means, the standard deviation, the sample
size, the number of simulations, and the alpha level, then click Run simulation.
An interactive p-value distribution simulation is available in the online version of this book.
On the x-axis we see p-values from 0 to 1 in 20 bars, and on the y-axis we see how frequently
these p-values were observed. The red dotted horizontal line shows the expected frequency
per bar if H₀ were true — with 100,000 simulations and 20 bars, that is 5,000 per bar. In
the title of the simulation, the statistical power achieved in the simulated studies is given
(assuming α = 0.05). With the default settings (n = 49, M = 100 ms vs M = 130 ms, SD =
75 ms), the studies have approximately 50% power.
The simulation result illustrates the probability density function of p-values for a t-test.
A probability density function provides the probability that a random variable has a specific
value (such as Figure 1.1) of the t-distribution). Because the p-value is a random variable,
we can use its probability density function to plot the p-value distribution (Hung et al.,
1997; Ulrich & Miller, 2018), as in the interactive figure below. The p-value distribution is a
function of the statistical power of the test (which is higher if the sample size, effect size, or
alpha level of the test are increased). You can explore this by increasing or decreasing the
power by moving the slider in the interactive visualization below.
An interactive p-value distribution app is available in the online version of this book.
10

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
