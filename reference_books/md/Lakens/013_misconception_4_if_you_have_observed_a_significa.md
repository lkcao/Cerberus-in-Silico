# Using p-values to test a hypothesis > Preventing common misconceptions about p-values > Misconception 4: If you have observed a significant finding, the probability that you have made a Type 1 error (a false positive) is 5%.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 36-37. Cite as [Lakens/013_misconception_4_if_you_have_observed_a_significa.md p.N].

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

<!-- p.37 -->
1.7. Preventing common misconceptions about p-values
−1.0
−0.5
0.0
0.5
1.0
0.0
1.0
2.0
Null hypothesis for N =  20
Difference
Observed mean difference
Figure 1.9: Distribution of observed Cohen’s d effect sizes when collecting 20 observations
per group in an independent t-test when d = 0.
If this is our reality, it means that 100% of the time that we observe a significant result, it is a
false positive (or Type I error). Thus, 100% of our significant results are Type 1 errors.
It is important to distinguish probabilities before collecting the data and analyzing the
result, and probabilities after collecting data and analyzing the results. The Type 1 error rate
controls the probability that no more than 5% of our observed mean differences will fall in
the red tail areas from all studies we will perform in the future where the null hypothesis
is true. But when our data falls in the tail areas with p < alpha, and we know that the null
hypothesis is true, these observed significant effects are always a Type 1 error. If you read
carefully, you will notice that this misconception is caused by differences in the question
that is asked. “If I have observed a p < .05, what is the probability that the null hypothesis is
true?” is a different question than “If the null hypothesis is true, what is the probability of
observing this (or more extreme) data?”. Only the latter question is answered by a p-value.
The first question cannot be answered without making a subjective judgment about the
probability that the null hypothesis is true prior to collecting the data.
1.7.5 Misconception 5: One minus the p-value is the probability that the ef-
fect will replicate when repeated.
It is impossible to calculate the probability that an effect will replicate (Miller, 2009). There
are too many unknown factors to accurately predict the replication probability, and one of
27
