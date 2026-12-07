# Using p-values to test a hypothesis > Preventing common misconceptions about p-values > Misconception 1: A non-significant p-value means that the null hypothesis is true.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 30-33. Cite as [Lakens/010_misconception_1_a_non_significant_p_value_means.md p.N].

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

<!-- p.31 -->
1.7. Preventing common misconceptions about p-values
Before we look at this misconception in some detail, I want to remind you of one fact that is
easy to remember, and will enable you to recognize many misconceptions about p-values:
p-values are a statement about the probability of data, not a statement about the probability
of a hypothesis or the probability of a theory. Whenever you see p-values interpreted as
a probability of a theory or a hypothesis, you know something is not right. Examples of
statements about a hypothesis are ‘The null hypothesis is true’, or ‘The alternative hypothesis
is true’, because both these statements say that the probability that the null or alternative
model is true is 100%. A subtler version is a statement such as ‘the observed difference is
not due to chance’. The observed difference is only ‘due to chance’ (instead of due to the
presence of a real difference) when the null hypothesis is true, and as before, this statement
implies it is 100% probable that the null hypothesis is true.
When you conclude that ‘there is no effect’ or that ‘there is no difference’ you are similarly
claiming that it is 100% probable that the null hypothesis is true. But since p-values are
statements about the probability of data, you should refrain from making statements about
the probability of a hypothesis solely based on a p-value. That’s ok. p-values were designed
to help you identify surprising results from a noisy data generation process (aka the real
world). They were not designed to quantify the probability that a hypothesis is true.
Let’s take a concrete example that will illustrate why a non-significant result does not mean
that the null hypothesis is true. In Figure 1.7 below, Omniscient Jones tells us that the true
mean difference is 0.5. We can see this because the alternative distribution which visualizes
the probability of the mean differences we expect when the alternative hypothesis is true
is centered on 0.5. We have observed a mean difference of 0.35. This value is not extreme
enough to be statistically different from 0. We can see this because the value does not fall
within the red area of the null model (and hence, the p-value is not smaller than our alpha
level).
Nevertheless, weseethatobservingameandifferenceof0.35isnotonlyquitelikelygiventhat
the true mean difference is 0.5, but observing a mean difference of 0.35 is much more likely
under the alternative model than under the null model. You can see this by comparing the
height of the density curve at a difference of 0.35 for the null model, which is approximately
0.5, and the height of the density curve for the alternative model, which is approximately
1.5. See the chapter on likelihoods for further details.
21

<!-- p.32 -->
Chapter 1. Using p-values to test a hypothesis
−1.0
−0.5
0.0
0.5
1.0
1.5
0.0
1.0
2.0
Null and alternative hypotheses for N =  50
Difference
Observed mean difference
Figure 1.7: Distribution of observed Cohen’s d effect sizes when collecting 50 observations
per group in an independent t-test for d = 0 and d = 0.5 when observing d =
0.35.
All the p-value tells us is that a mean difference of 0.35 is not extremely surprising if we
assume that the null hypothesis is true. There can be many reasons for this. In the real world,
where we have no Omniscient Jones to tell us about the true mean difference, it is possible
that there is a true effect, as illustrated in the figure above.
So what should we say instead? The solution is subtle, but important. Let’s revisit the two
examples of incorrect statements we made earlier. First, ‘because p > 0.05 we can conclude
that there is no effect’ is incorrect, because there might very well be an effect (and remember
p-values are statements about data, not about the probability that there is an effect or is
no effect). Fisher’s interpretation of a p-value was that we can conclude a rare event has
happened, or that the null hypothesis is false (the exact quote is: “Either an exceptionally
rare chance has occurred, or the theory of random distribution is not true”). This might
sound like it is a statement about the probability of a theory, but it is really just stating
the two possible scenarios under which low p-values occur (when you have made a Type 1
error, or when the alternative hypothesis is true). Both a true positive and a false positive
remain possible, and we do not quantify the probability of either possibilities (e.g., we are
not saying that it is 95% probable that the null hypothesis is false). From a Neyman-Pearson
perspective, a p > .05 means that we cannot act as if the null hypothesis can be rejected,
without maintaining our desired error rate of 5%.
If you are interested in concluding that an effect is absent, null hypothesis testing is not the
tool to use. A null hypothesis test answers the question ‘can I reject the null hypothesis with
22

<!-- p.33 -->
1.7. Preventing common misconceptions about p-values
a desired error rate?’. If you cannot do this, and p > 0.05, no conclusion can be drawn based
only on the p-value. It might be useful to think of the answer to the question whether an
effect is absent after observing p > 0.05 as   (mu), used as a non-dualistic answer, neither yes
nor no, or ‘unasking the question’. It is simply not possible to answer the question whether
a meaningful effect is absent based on p > 0.05. Luckily, statistical approaches have been
developed to ask questions about the absence of an effect such as equivalence testing, Bayes
factors, and Bayesian estimation (see Harms & Lakens (2018), for an overview).
The second incorrect statement was ‘there was no difference’. This statement is somewhat
easier to correct. You can instead write ‘there was no statistically significant difference’.
Granted, this is a bit tautological, because you are basically saying that the p-value was
larger than the alpha level in two different ways, but at least this statement is formally
correct. The difference between ‘there was no difference’ and ‘there was no statistically
significant difference’ might sound like semantics, but in the first case you are formally
saying ‘the difference was 0’ while in the second you are saying ‘there was no difference large
enough to yield a p < .05’. Although I have never seen anyone do this, a more informative
message might be: ‘Given our sample size of 50 per group, and our alpha level of 0.05, only
observed differences more extreme than 0.4 could be statistically significant. Our observed
mean difference was 0.35, hence we could not reject the null hypothesis’. If this feels like a
very unsatisfactory conclusion, remember that a null hypothesis test was not designed to
draw interesting conclusions about the absence of effects – you will need to learn about
equivalence tests to get a more satisfactory answers about null effects.
1.7.2 Misconception 2: A significant p-value means that the null hypothesis
is false.
This is the opposite misconception from the one we discussed previously. Examples of
incorrect statements based on this misconception are ‘p < .05, therefore there is an effect’,
or ‘there is a difference between the two groups, p < .05’. As before, both these statements
imply it is 100% probable that the null model is false, and an alternative model is true.
As a simple example of why such extreme statements are incorrect, imagine we generate a
series of numbers in R using the following command:
rnorm(n = 50, mean = 0, sd = 1)
[1] -1.597378669 -2.039149642 -0.834317882 -1.565914249
0.666919003
[6]
0.206119746 -0.142458673
0.257415476
1.176597894
0.535223666
[11]
0.901579962
0.155837092
1.092045192
0.772465909
0.066098233
[16] -1.142729642
0.198228377 -0.056333790
0.587902614 -0.879201828
[21] -1.477249089 -0.128126027
1.189331410 -0.597004134
1.191257082
[26]
0.204571871
0.885899688
0.410052426 -0.903877704
0.781535444
[31]
0.797873927
0.765150337 -1.659712147
1.254474066 -0.080976054
[36] -0.164656688 -0.822851272
0.675656032 -0.006538435 -1.686147671
23
