# Error control > Test Yourself > Open Questions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 79-81. Cite as [Lakens/030_open_questions.md p.N].

<!-- p.79 -->
2.8. Test Yourself
•
(B) Without Pocock’s boundary, small p-values (e.g., p = 0.01) are more likely
than slightly higher p-values (p = 0.04). With Pocock’s boundary, small
p-values (e.g., p = 0.01) are less likely than slightly higher p-values (p = 0.04).
• (C) Without Pocock’s boundary, small p-values (e.g., p = 0.01) are less likely than
slightly higher p-values (p = 0.04). With Pocock’s boundary, small p-values
(e.g., p = 0.01) are more likely than slightly higher p-values (p = 0.04).
• (D) Without Pocock’s boundary, small p-values (e.g., p = 0.01) are less likely
than slightly higher p-values (p = 0.04). With Pocock’s boundary, small
p-values(e.g., p =0.01)arealso lesslikelythanslightlyhigherp-values(p =0.04).
2.8.3 Open Questions
1. What is the definition of the positive predictive value?
2. What is the definition of a false positive?
3. What is the definition of a false negative?
4. What is the definition of a true positive?
5. What is the definition of a true negative?
6. If you perform 200 studies, where there is a 50% probability H0 is true, you have 80%
power, and use a 5% Type 1 error rate, what is the most likely outcome of a study?
7. How can you increase the positive predictive value in lines of research you decide to
perform?
8. Why is it incorrect to think that “1 in 20 results in the published literature are Type 1
errors”?
9. What is the problem with optional stopping?
10. How do multiple tests inflate the Type 1 error rate, and what can be done to correct
for multiple comparisons?
11. What is the difference between a union-intersection testing approach, and an
intersection-union testing approach, and under which testing approach is it
important to correct for multiple comparisons to not inflate the Type 1 error rate?
12. In a replication study, what determines the probability that you will observe a signifi-
cant effect?
13. Which approach to statistical inferences is the Neyman-Pearson approach part of,
and what is the main goal of the Neyman-Pearson approach?
69

<!-- p.80 -->
Chapter 2. Error control
14. How should error rates (alpha and beta) in a statistical test be determined?
70

<!-- p.81 -->
3
Likelihoods
In addition to frequentist and Bayesian approaches to statistical inferences, likelihoods
provide a third approach to statistical inferences (Dienes, 2008; Pawitan, 2001). Like
Bayesian approaches, which will be discussed in the next chapter, likelihoodists are interested
in quantifying a measure of relative evidence when comparing two models or hypotheses.
Unlike Bayesians, however, they are not too enthusiastic about the idea of incorporating
prior information into their statistical inferences. As the likelihoodists Taper and Lele (2011)
write:
It is not that we believe that Bayes’ rule or Bayesian mathematics is
flawed, but that from the axiomatic foundational definition of probabil-
ity Bayesianism is doomed to answer questions irrelevant to science. We
do not care what you believe, we barely care what we believe, what we are
interested in is what you can show.
Likelihoodists are interested in a measure of relative evidence. Unlike the Fisherian fre-
quentist approach, where only 𝐻0 is specified, and lower p-values that are less compatible
with the null model are interpreted as evidence against the null, likelihoodists specify a
null and an alternative model, and quantify the relative likelihood of the data under both
models. The Neyman-Pearson approach, in which 𝐻0 and 𝐻1 are specified, is concerned
with making decisions about how to act, and does not aim to quantify evidence. At the
same time, likelihood functions are an important part of both frequentist and Bayesian
approaches. In the Neyman-Pearson approach, likelihoods play an important role through
the Neyman-Pearson lemma, which shows that the likelihood ratio test is the most powerful
test of 𝐻0 against 𝐻1. The Neyman-Pearson lemma is used to determine the critical value
to reject a hypothesis. In Bayesian approaches, the likelihood is combined with a prior to
compute a posterior probability distribution.
71
