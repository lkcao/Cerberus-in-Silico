# Using p-values to test a hypothesis > Creating a null model

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 16-18. Cite as [Lakens/004_creating_a_null_model.md p.N].

<!-- p.16 -->
Chapter 1. Using p-values to test a hypothesis
of an ‘act’ as Neyman used. It is true that, for example, the decision to implement a new
government policy should not be based on a single study result. However, Neyman consid-
ered making a scientific claim an ‘act’ as well, and wrote (1957, p. 10) that the concluding
phase of a study involves: “an act of will or a decision to take a particular action, perhaps to
assume a particular attitude towards the various sets of hypotheses”.
Cox (1958) writes:
[I]t might be argued that in making an inference we are ‘deciding’ to
make a statement of a certain type about the populations and that there-
fore, provided that the word decision is not interpreted too narrowly, the
study of statistical decisions embraces that of inference. The point here is
that one of the main general problems of statistical inference consists in
deciding what types of statement can usefully be made and exactly what
they mean.
Thus, in a Neyman-Pearson approach, p-values form the basis of decisions about which
claims to make. In science, such claims underlie most novel experiments in the form of
auxiliary hypotheses, or the assumptions about underlying hypotheses that are assumed
to be accurate in order for a test to work as planned (Hempel, 1966). For example, if it is
important that participants can see color in a planned experiment, we assume it is true that
the Ishihara test successfully identifies which participants are colorblind.
1.2 Creating a null model
Assume I ask two groups of 10 people how much they liked the extended director’s cut
of the Lord of the Rings (LOTR) trilogy (see Table 1.1). This means our total sample
size (N) is 20, and the sample size in each group (n) is 10. The first group consists of my
friends, and the second groups consists of friends of my wife. Our friends rate the trilogy on
a score from 1 to 10. We can calculate the average rating by my friends, which is 8.7, and the
average rating by my wife’s friends, which is 7.7. We can compare the scores in both groups
by looking at the raw data, and by plotting the data.
Table 1.1: Ratings for the Lord of the Rings extended trilogy by two groups of friends.
Friends of Daniel
Friends of Kyra
friend_1
9
9
friend_2
7
6
friend_3
8
7
6

<!-- p.17 -->
1.2. Creating a null model
friend_4
9
8
friend_5
8
7
friend_6
9
9
friend_7
9
8
friend_8
10
8
friend_9
9
8
friend_10
9
7
0.0
0.2
0.4
0.6
6
7
8
9
10
rating
density
Friend Group
Friends of Daniel
Friends of Kyra
We can see the groups overlap but the mean ratings differ by 1 whole point. The question we
are now faced with is the following: Is the difference between the two groups just random
variation, or can we claim that my friends like the extended director’s cut of the LOTR
trilogy more than my wife’s friends?
In a null hypothesis significance test we try to answer this question by calculating the
probability of the observed difference (in this case, a mean difference of 1) or a more extreme
difference, under the assumption that there is no real difference between how much my
friends and my wife’s friends like the extended director’s cut of LOTR, and we are just
looking at random noise. This probability is called the p-value. If this probability is low
enough, we decide to claim there is a difference. If this probability is not low enough, we
refrain from making a claim about a difference.
The null hypothesis assumes that if we would ask an infinite number of my friends and an
infinite number of my wife’s friends how much they like LOTR, the difference between
7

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
