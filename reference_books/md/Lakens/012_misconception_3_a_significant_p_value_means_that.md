# Using p-values to test a hypothesis > Preventing common misconceptions about p-values > Misconception 3: A significant p-value means that a practically important effect has been discovered.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 35-36. Cite as [Lakens/012_misconception_3_a_significant_p_value_means_that.md p.N].

<!-- p.35 -->
1.7. Preventing common misconceptions about p-values
A correct interpretation in terms of Neyman-Pearson statistics would be: ‘we can act as if
the null hypothesis is false, and we would not be wrong more than 5% of the time in the
long run’. Note the specific use of the word ‘act’, which does not imply anything about
whether this specific hypothesis is true or false, but merely states that if we act as if the null
hypothesis is false any time we observe p < alpha, we will not make an error more than alpha
percent of the time.
Both these formally correct statements are a bit long. In scientific articles, we often read a
shorter statement such as: ‘we can reject the null hypothesis’, or ‘we can accept the alter-
native hypothesis’. These statements might be made with the assumption that readers will
themselves add ‘with a 5% probability of being wrong, in the long run’. But it might be
useful to add ‘with a 5% long run error rate’ at least the first time you make such a statement
in your article to remind readers.
In the example above we have a very strong subjective prior probability that the random
number generator in R works. Alternative statistical procedures to incorporate such prior
beliefs are Bayesian statistics or false positive report probabilities. In frequentist statistics,
the idea is that you need to replicate your study several times. You will observe a Type 1
error every now and then, but you are unlikely to observe a Type 1 error three times in a
row. Alternatively, you can lower the alpha level in a single study to reduce the probability
of a Type 1 error rate.
1.7.3 Misconception 3: A significant p-value means that a practically impor-
tant effect has been discovered.
A common concern when interpreting p-values is that ‘significant’ in normal language
implies ‘important’, and thus a ‘significant’ effect is interpreted as an ‘important’ effect.
However, the question whether an effect is important is completely orthogonal to the
question whether it is different from zero, or even how large the effect is. Not all effects
have practical impact. The smaller the effect, the less likely such effects will be noticed by
individuals, but such effects might still have a large impact on a societal level. Therefore,
the general take home message is that statistical significance does not answer the question
whether an effect matters in practice, or is ‘practically important’. To answer the question
whether an effect matters, you need to present a cost-benefit analysis.
Thisissueofpracticalsignificancemostoftencomesupinstudieswithaverylargesamplesize.
As we have seen before, with an increasing sample size, the width of the density distribution
around the null value becomes more and more narrow, and the values that are considered
surprising fall closer and closer to zero.
If we plot the null model for a very large sample size (e.g., n = 10000 per group) we see that
even very small mean differences (those larger than 0.03) will be considered ‘surprising’. This
still means that if there really is no difference in the population, you will observe differences
larger than 0.04 less than 5% of the time, in the long run, and 95% of the observed differences
25

<!-- p.36 -->
Chapter 1. Using p-values to test a hypothesis
will be smaller than a mean difference of 0.04. But it becomes more difficult to argue for
the practical significance of such effects. Imagine that a specific intervention is successful
in changing people’s spending behavior, and when implementing some intervention all 18
million people in the Netherlands will save 12 cents per year. It is difficult to argue how this
effect will make any individual happier. However, if this money is combined, it will yield
over 2 million, which could be used to treat diseases in developing countries, where it would
have a real impact. The cost of the intervention might be considered too high if the goal
is to make individuals happier, but it might be consider worthwhile if the goal is to raise 2
million for charity.
Not all effects in psychology are additive (we cannot combine or transfer an increase in
happiness of 0.04 scale points), so it is often more difficult to argue for the importance
of small effects in subjective feelings (Anvari et al., 2021). A cost-benefit analysis might
show small effects matter a lot, but whether or not this is the case cannot be inferred from a
p-value.
Note that nothing about this is a problem with the interpretation of a p-value per se: A
p < 0.05 still correctly indicates that, if the null hypothesis is true, we have observed data
that should be considered surprising. However, just because data are surprising, does not
mean we need to care about it. It is mainly the word ‘significant’ that causes confusion here
– it is perhaps less confusing to think of a ‘significant’ effect as a ‘surprising’ effect, but not
necessarily as an ‘important’ effect.
1.7.4 Misconception 4: If you have observed a significant finding, the proba-
bility that you have made a Type 1 error (a false positive) is 5%.
This misinterpretation is one possible explanation of the incorrect statement that a p-value
is ‘the probability that the data are observed by chance.’ Assume we collect 20 observations,
and Omniscient Jones tells us the null hypothesis is true (as in the example above where we
generated random numbers in R). This means we are sampling from the distribution in
Figure 1.9.
26
