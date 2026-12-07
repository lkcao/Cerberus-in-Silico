# Using p-values to test a hypothesis > Preventing common misconceptions about p-values

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 24-30. Cite as [Lakens/009_preventing_common_misconceptions_about_p_values.md p.N].

<!-- p.24 -->
Chapter 1. Using p-values to test a hypothesis
observation that has been made (e.g., “I have observed a black swan”) or an event that has
occurred (e.g., “students performed better at the exam when they spread out their revision
over multiple days, than when they revised everything in one day”).
The claim is about the data we have observed, but not about the theory we used to make our
predictions, which requires a theoretical inference. Data never ‘proves’ a theory is true or
false. A basic statement can corroborate a prediction derived from a theory, or not. If many
predictions deduced from a theory are corroborated, we can become increasingly convinced
that the theory is close to the truth. This ‘truth-likeness’ of theories is called verisimilitude
(Niiniluoto, 1998; Popper, 2002). A shorter statement when a hypothesis test is presented
would therefore read ‘p = .xx, which corroborates our prediction, at an alpha level of y%’,
or ‘p = .xx, which does not corroborate our prediction, at a statistical power of y% for our
effect size of interest’. Often, the alpha level or the statistical power is only mentioned in the
experimental design section of an article, but repeating them in the results section might
remind readers of the error rates associated with your claims.
Even when we have made correct claims, the underlying theory can be false. Popper (2002)
reminds us that “The empirical basis of objective science has thus nothing ‘absolute’ about
it”. He argues that science is not built on a solid bedrock, but on piles driven in a swamp,
and notes that “We simply stop when we are satisfied that the piles are firm enough to carry
the structure, at least for the time being.” As Hacking (1965) writes: “Rejection is not
refutation. Plenty of rejections must be only tentative.” So when we reject the null model,
we do so tentatively, aware of the fact we might have done so in error, without necessarily
believing the null model is false, and without believing the theory we have used to make
predictions is true. For Neyman (1957) inferential behavior is an “act of will to behave in the
future (perhaps until new experiments are performed) in a particular manner, conforming
with the outcome of the experiment.” All knowledge in science is provisional.
Some statisticians recommend interpreting p-values as measures of evidence. For example,
Bland (2015) teaches that p-values can be interpreted as a “rough and ready” guide for the
strength of evidence, and that p > 0.1 indicates ‘little or no evidence’, .05 < p < 0.1 indicates
‘weak evidence’, 0.01 < p < 0.05 indicates ‘evidence’, p < 0.001 is ‘very strong evidence’. This
is incorrect (Johansson, 2011; Lakens, 2022b), as is clear from the previous discussions of
Lindley’s paradox and uniform p-value distributions. Researchers who claim p values are
measures of evidence typically do not define the concept of evidence. In this textbook I
follow the mathematical theory of evidence as developed by Shafer (1976, p. 144), who
writes “An adequate summary of the impact of the evidence on a particular proposition 𝐴
must include at least two items of information: a report on how well 𝐴is supported and a
report on how well its negation 𝐴is supported.” According to Shafer, evidence is quantified
through support functions, and when assessing statistical evidence, support is quantified by
the likelihood function. If you want to quantify evidence, see the chapters on likelihoods or
Bayesian statistics.
14

<!-- p.25 -->
1.7. Preventing common misconceptions about p-values
1.7 Preventing common misconceptions about p-values
A p-valueis the probability of the observed data, or more extreme data, under the assumption
that the null hypothesis is true. To understand what this means, it might be especially useful
to know what this doesn’t mean. First, we need to know what ‘the assumption that the null
hypothesis is true’ looks like, and which data we should expect if the null hypothesis is true.
Although the null hypothesis can be any value, in this assignment we will assume the null
hypothesis is specified as a mean difference of 0. For example, we might be interested in
calculating the difference between a control condition and an experimental condition on a
dependent variable.
It is useful to distinguish the null hypothesis (the prediction that the mean difference in the
population is exactly 0) and the null model (a model of the data we should expect when we
collect data when the null hypothesis is true). The null hypothesis is a point at 0, but the
null model is a distribution. It is visualized in textbooks or power analysis software using
pictures as you can see in Figure 1.1, with t-values on the horizontal axis, and a critical t-value
somewhere between 1.96 – 2.15 (depending on the sample size). This is done because the
statistical test when comparing two groups is based on the t-distribution, and the p-value is
statistically significant when the t-value is larger than a critical t-value.
I personally find things become a lot clearer if you plot the null model as mean differences
instead of t-values as in Figure 1.3. This plot shows a null model for the mean differences
that we can expect when comparing two groups of 50 observations where the true difference
between the two groups is 0, and the standard deviation in each group is 1. Because the
standard deviation is 1, you can also interpret the mean differences as a Cohen’s d effect
size. So this is also the distribution you can expect for a Cohen’s d of 0, when collecting 50
observations per group in an independent t-test.
15

<!-- p.26 -->
Chapter 1. Using p-values to test a hypothesis
−1.0
−0.5
0.0
0.5
1.0
0.0
1.0
2.0
Null hypothesis for N =  50
Difference
Figure 1.3: Distribution of observed Cohen’s d effect sizes when collecting 50 observations
per group in an independent t-test.
The first thing to notice is that we expect that the mean of the null model is 0. Looking at
the x-axis, we see the plotted distribution is centered on 0. But even if the mean difference
in the population is 0 that does not imply that every pair of samples that we draw from the
population will result in a mean difference of exactly zero. There is variation around the
population value, as a function of the standard deviation and the sample size.
The y-axis of the graph represents the density, which provides an indication of the relative
likelihood of measuring a particular value from a continuous distribution. We can see that
the most likely mean difference is the true population value of zero, and that differences
with a magnitude greater than zero become increasingly less likely. The graph has two areas
that are colored red. These areas represent the most extreme 2.5% of values in the left tail of
the distribution, and the most extreme 2.5% of values in the right tail of the distribution.
Together, they make up the 5% most extreme mean differences that we would expect to
observe, given our number of observations, when the true mean difference is exactly 0.
When a mean difference in the red area is observed, the corresponding statistical test will
return a statistically significant result at a 5% alpha level, and the p-value will be < 0.05. In
other words, no more than 5% of the observed mean differences will be far enough away
from 0 to be considered ‘surprising’ or statistically significant. Because the null hypothesis
is true, observing a ‘surprising’ mean difference in either of the two red areas is a Type 1
error.
Let’s assume that the null model in Figure 1.3 above is true, and that we observe a mean
difference of 0.5 between the two groups. This observed difference falls in the red area in
16

<!-- p.27 -->
1.7. Preventing common misconceptions about p-values
the right tail of the distribution. This means that the observed mean difference is relatively
surprising, under the assumption that the true mean difference is 0. If the true mean
difference is 0, the probability density functions shows that we should not expect a mean
difference of 0.5 very often. If we calculate a p-value for this observation, it would be lower
than 5%. The probability of observing a mean difference that is at least as far away from 0 as
0.5 (either to the left of the mean, or to the right, when we do a two-tailed test) is less than
5%.
One reason why I prefer to plot the null model in raw scores instead of t-values is that you
can see how the null model changes when the sample size increases. When we collect 5000
instead of 50 observations, we see that the null model is still centered on 0 – but in our null
model we now expect most values will fall very closely around 0 (see Figure 1.4).
−1.0
−0.5
0.0
0.5
1.0
0
5
10
15
20
Null hypothesis for N =  5000
Difference
Figure 1.4: Distribution of observed Cohen’s d effect sizes when collecting 5000 observa-
tions per group in an independent t-test when d = 0.
The distribution is much narrower because the distribution of mean differences is based on
the standard error of the difference between means. The standard error is calculated based
on the standard deviation and the sample size, as follows:
𝑆𝐸= √
𝜎2
1
𝑛1
+ 𝜎2
2
𝑛2
This formula shows that the standard deviations of each group (𝜎) are squared and divided
by the sample size of that group, then added together, after which the square root is taken.
17

<!-- p.28 -->
Chapter 1. Using p-values to test a hypothesis
The larger the sample size, the bigger the number we divide by, and thus the smaller the
standard error of the difference between means. In our n = 50 example this is:
√
12
50 + 12
50
The standard error of the differences between means is thus 0.2 for n = 50 in each group. For
n = 5000, it is 0.02. Assuming a normal distribution, 95% of the observations fall between
-1.96 * SE and 1.96 * SE. So, with 50 observations per group, the mean differences should
fall between -1.96 * 0.2 = -0.392, and +1.96 * 0.2 = 0.392, and we can see the red areas start
from approximately -0.392 to 0.392 for n = 50 (see Figure 1.3). With 5000 observations
per group, the mean differences should fall between -1.96 * 0.02, and +1.96 * 0.02; in other
words, between -0.0392 to 0.0392 (see Figure 1.4). Due to the larger sample size of n = 5000
observations per group, we can expect to observe mean differences closer to 0 compared
to when we only had 50 observations. If we collected n = 5000 observations, and we were
again to observe a mean difference of 0.5, it should be clear that this difference is even more
surprising than it was when we collected 50 observations.
We are now almost ready to address common misconceptions about p-values, but before we
can do this, we need to introduce a model of the data when the null is not true. If we are not
sampling data from a model where the true mean difference is 0, what does our alternative
model look like? Some software (such as G*power Faul et al. (2007), see Figure 1.5) will
visualize both the null model (red curve) and the alternative model (blue curve) in their
output.
Figure 1.5: Screenshot from G*Power software visualizing the distributions of t-values of
the null model (in red) and the alternative model (in blue) and the critical t-
value (1.66055), i.e. the threshold distinguishing significant from non-significant
results.
When we do a study, we rarely know in advance what the true mean difference is (if we
already knew, why would we do the study?). But let’s assume there is an all-knowing entity.
18

<!-- p.29 -->
1.7. Preventing common misconceptions about p-values
Following Paul Meehl, we will call this all-knowing entity ‘Omniscient Jones’. Before
we collect our sample of 50 observations, Omniscient Jones already knows that the true
mean difference in the population is 0.5. Again, we expect some variation around 0.5 in
this alternative model. The figure below shows the expected data pattern when the null
hypothesis is true (now indicated by a grey line) and it shows an alternative model, assuming
a true mean difference of 0.5 exists in the population (indicated by a black line).
−1
0
1
2
3
0.0
1.0
2.0
Null and alternative hypotheses for N =  50
Difference
Figure 1.6: Distribution of observed Cohen’s d effect sizes when collecting 50 observations
per group in an independent t-test when d = 0 (null model, left) or d = 0.5
(alternative model, right).
But Omniscient Jones could have revealed that the true difference was much larger. Let’s
assume we do another study but now, before we collect our 50 observations, Omniscient
Jones tells us that the true mean difference is 1.5. The null model does not change, but the
alternative model now moves over to the right.
You can play around with the alternative and null models in this online app. The app allows
you to specify the sample size in each group of an independent t-test (from 2 to infinity),
the mean difference (from 0 to 2), and the alpha level. In the plot, the red areas visualize
Type 1 errors. The blue area visualizes the Type 2 error rate (which we will discuss below).
The app also tells you the critical value: There is a vertical line (with n = 50 this line falls at a
mean difference of 0.4) and a sentence that says: “Effects larger than 0.4 will be statistically
significant”. Note that the same is true for effects smaller than -0.4, even though there is no
second label there, but the app shows the situation for a two-sided independent t-test.
19

<!-- p.30 -->
Chapter 1. Using p-values to test a hypothesis
The plots in the app also include a blue area, which is to the left of the vertical line that
indicates the critical mean difference and is part of the alternative model. This is the Type
2 error rate (or 1 minus the power of the study). If a study has 80% power, 80% of the
mean differences we will observe should fall on the right of the critical value indicated by
the line. If the alternative model is true, but we observe an effect smaller than the critical
value, the observed p-value will be larger than 0.05, even when there is a true effect. You can
check in the app that the larger the sample size, the further to the right the entire alternative
distribution falls, and thus the higher the power. You can also see that the larger the sample
size, the narrower the distribution, and the less of the distribution will fall below the critical
value (as long as the true population mean is larger than the critical value). Finally, the larger
the alpha level, the further to the left the critical mean difference moves, and the smaller the
area of the alternative distribution that falls below the critical value.
The app also plots three graphs that illustrate the power curves as a function of different
alpha levels, sample sizes, or true mean differences. Play around with the app by changing
the values. Get a feel for how each variable impacts the null and alternative models, whether
the mean difference is statistically significant, and the Type 1 and Type 2 error rates.
So far, several aspects of null models should have become clear. First of all, the population
value in a traditional null hypothesis is a value of 0, but in any sample you draw, the observed
difference falls in a distribution centered around 0, and will thus most often be slightly larger
or smaller than 0. Second, the width of this distribution depends on the sample size and the
standard deviation. The larger the sample size in the study, the narrower the distribution
will be around 0. Finally, when a mean difference is observed that falls in the tails of the null
model, this can be considered surprising. The further away from the null value, the more
surprising this result is. But when the null model is true, these surprising values will happen
with a probability specified by the alpha level (and are called Type 1 errors). Remember that
a Type 1 error occurs when a researcher concludes that there is a difference in the population,
even though the true mean difference in the population is zero.
We are now finally ready to address some common misconceptions about p-values. Let’s go
through a list of common misconceptions that have been reported in the scientific literature.
Some of these examples might sound like semantics. At first glance, it is easy to think that the
statement communicates the right idea, even if the written version is not formally correct.
However, when a statement is not formally correct, it is wrong. And exactly because people
so often misunderstand p-values, it is worth instisting on being formally correct about how
they should be interpreted.
1.7.1 Misconception 1: A non-significant p-value means that the null hypoth-
esis is true.
A common version of this misconception is reading a sentence such as ‘because p > 0.05 we
can conclude that there is no effect’. Another version of such a sentence is ‘there was no
difference, (p > 0.05)’.
20
