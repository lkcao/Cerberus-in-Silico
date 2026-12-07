# Bayesian statistics

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 99-100. Cite as [Lakens/039_bayesian_statistics.md p.N].

<!-- p.99 -->
4
Bayesian statistics
“Logic!” said the Professor half to himself. “Why don’t they teach logic at
these schools? There are only three possibilities. Either your sister is telling
lies, or she is mad, or she is telling the truth. You know she doesn’t tell lies
and it is obvious that she is not mad. For the moment then and unless any
further evidence turns up, we must assume that she is telling the truth.”
The Lion, The Witch, and The Wardrobe. A Story for Children by C. S. Lewis.
In the children’s book The Lion, The Witch, and The Wardrobe, Lucy and Edmund go
through a wardrobe into a country called Narnia. Lucy tells her older brother and sister,
Peter and Susan, about Narnia, but Edmund wants to keep it a secret, and tells Peter and
Susan he and Lucy were just pretending Narnia exists. Peter and Susan don’t know what
to believe — does Narnia exist, or not? Is Lucy telling the truth, or is Edmund? Thinking
about probabilities in the long run will not help much - this is a unique event, and we will
need to think about the probability that Narnia exists, or not, based on the information we
have available.
They ask the Professor, who lives in the house with the wardrobe, for advice. The Professor
asks Susan and Peter if in their past experience, Lucy or Edward has been more truthful, to
which Peter answers “Up till now, I’d have said Lucy every time.” So, they have a stronger
prior belief Lucy is telling the truth, relative to Edward telling the truth. The Professor then
replies with the quote above. From the three possible options, we don’t believe Lucy is lying,
as she has not done so in the past, and the Professor believes it is clear just from talking to
Lucythatsheisnotmad. Therefore, themostplausibleoptionisthatLucyistellingthetruth.
If new evidence is uncovered, these beliefs can be updated in the future. This approach to
knowledge generation, where the prior probability of different hypotheses is quantified, and
if possible updated in light of new data, is an example of Bayesian inference.
89

<!-- p.100 -->
Chapter 4. Bayesian statistics
Although frequentist statistics is by far the dominant approach in science, it is important to
have had at least rudimentary exposure to Bayesian statistics during any statistics training.
Bayesian statistics is especially useful when inferences are made in cases where the data under
investigation are unique, and there is no frequentist probability, which is typically defined
as the limit of a variable averaged over many trials. For example, the question might not
be how often Lucy lies on average, but whether Lucy is lying in this specific instance about
the existence of Narnia. When we do research, we often start with a prior belief that a
hypothesis is true. After collecting data, we can use this data to update our prior beliefs.
Bayesian statistics allows you to update prior beliefs into posterior probabilities in a logically
consistent manner. Before we have collected data, the prior odds of Hypothesis 1 (𝐻1)
over the null-hypothesis (𝐻0) are P(𝐻1)/P(𝐻0). After we have collected data, we have the
posterior odds P(𝐻1|D)/P(𝐻0|D), which you can read as the probability of 𝐻1, given the
data, divided by the probability of 𝐻0, given the data. There are different approaches to
Bayesian statistics. We will first discuss Bayes factors, and then Bayesian estimation.
4.1 Bayes factors
One approach in Bayesian statistics focuses on the comparison of different models that might
explain the data. In this model comparison approach to Bayesian statistics the probability of
dataunderaspecifiedmodel(P(D|𝐻0))isanumberthatexpressedwhatissometimesreferred
to as the absolute evidence, and more formally referred to as a marginal likelihood. The
marginal likelihood uses prior probabilities to average the likelihood across the parameter
space. For example, assume we have a simple model M that is based on a single parameter,
that can take on two values, X and Y, and that a priori we believe the probability of both
values is P(X) = 0.4 and P(Y) = 0.6. We collect data, and calculate the likelihood for both
these parameter values, which is P(D|X) = 0.02 and P(D|Y ) = 0.08. The marginal likelihood
of our model M is then P(D|M) = 0.4 × 0.02 + 0.6 × 0.08 = 0.056. Most often, models
have continuously varying parameters, and the marginal likelihood formula is based on an
integral, but the idea remains the same.
A comparison of two models is based on the relative evidence that the data provides for each
model. The relative evidence is calculated by dividing the marginal likelihood for one model
by the marginal likelihood for to other, and this ratio of relative evidence based on these
marginal likelihoods is called the Bayes factor. Bayes factors are the Bayesian equivalent
of hypothesis tests (Dienes, 2008; Kass & Raftery, 1995). The Bayes factor represents how
much we have updated our beliefs, based on observing the data. We can express Bayes factors
to indicate how much more likely 𝐻1 has become given the data compared to 𝐻0 (often
indicated by 𝐵𝐹10) or as how much more likely 𝐻0 has become compared to 𝐻1 (𝐵𝐹01), and
𝐵𝐹10 = 1/𝐵𝐹01. Similar to a likelihood ratio of 1, a Bayes factor of 1 does not change our
beliefs in favor of one model compared to the other model. A very large Bayes factor for
𝐻1 over 𝐻0 increases our belief in 𝐻1 relative to 𝐻0, and a Bayes factor close to 0 increases
our belief in 𝐻0 relative to 𝐻1. If our prior belief in 𝐻1 was very, very low (e.g., your belief in
90
