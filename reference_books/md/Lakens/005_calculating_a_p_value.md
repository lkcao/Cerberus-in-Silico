# Using p-values to test a hypothesis > Calculating a p-value

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 18-19. Cite as [Lakens/005_calculating_a_p_value.md p.N].

<!-- p.18 -->
Chapter 1. Using p-values to test a hypothesis
these huge groups is exactly 0. However, in any sample drawn from the population, random
variation is very likely to lead to a difference somewhat larger or smaller than 0. We can
create a null model that quantifies the expected variation in the observed data, just due to
random noise, to tell us what constitutes a reasonable expectation about how much the
differences between groups can vary if there is no difference in the population.
It is practical to create a null model in terms of a standardized distribution, as this makes
it easier to calculate the probability that specific values will occur, regardless of the scale
that is used to collect the measurements. One version of a null model for differences is the
t-distribution, which can be used to describe which differences should be expected when
drawing samples from a population. Such a null model is built on assumptions. In the
case of the t-distribution, the assumption is that scores are normally distributed. In reality,
the assumptions upon which statistical methods are built are never met perfectly, which
is why statisticians examine the impact of violations of assumptions on methodological
procedures (e.g., the procedure to reject a hypothesis based on a certain test value). Statistical
tests are still useful in practice when the impact of violations on statistical inferences is small
enough.
We can quantify the distribution of t-values that is expected when there is no difference in
the population by a probability density function. Below is a plot of the probability density
function for a t-distribution with 18 degrees of freedom (df), which corresponds to our
example where we collect data from 20 friends (df = N - 2 for two independent groups). For
a continuous distribution, where probabilities are defined for an infinite number of points,
the probability of observing any single point (e.g., t = 2.5) is always zero. Probabilities are
measured over intervals. For this reason, when a p-value is computed, it is not defined as
‘the probability of observing the data’, but as ‘the probability of observing the data, or more
extreme data’. This creates an interval (a tail of a distribution) for which a probability can
be calculated.
1.3 Calculating a p-value
A t-value for a two-sample t-test can be computed from the means in the two samples,
the standard deviations in the two samples, and the sample sizes in each group. By then
computing the probability of observing a t-value as extreme or more extreme as the one
observed, we get a p-value. For the comparison of the movie ratings for the two groups
of friends above, performing a two-sided Student’s t-test yields a t-value of 2.5175 and a
p-value of 0.02151.
t.test(df_long$rating ~ df_long$`Friend Group`, var.equal = TRUE)
Two Sample t-test
8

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
