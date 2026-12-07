# I Background Knowledge > Probability Theory > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 36-37. Cite as [Atlas/018_summary.md p.N].

<!-- p.36 -->
36
the atlas for the aspiring network scientist
Class
Belonging
Age
Young
Old
Other
39
Figure 2.12: An illustration of
fuzzy logic. The degrees of be-
longing (y axis) to different age
classes (line color) for a given
age (x axis).
change their mind independently from what they said the first
time) is P(Y ∩O) = P(Y)P(O) = 0.234;
• The probability of picking somebody who will call me either
young or old is P(Y ∪O) = P(Y) + P(O) = 0.99;
• The probability of somebody not calling me young is P( ¯Y) =
1 −P(Y) = 0.61.
But in fuzzy logic we have:
• My belonging to the class of people who are both young and old is
P(Y ∩O) = min(P(Y), P(O)) = 0.39 – it can’t be any higher than
my minimum belonging, because to fully belong to the young-old
class I must be fully young and fully old;
• My belonging to the class of people who are either young or old
is P(Y ∪O) = max(P(Y), P(O)) = 0.6 – it can’t be any lower than
my maximum belonging, because if I am fully old then I am also
fully-young-or-fully-old;
• My belonging to the class of people who are not young is P( ¯Y) =
1 −P(Y) = 0.61.
2.9
Summary
1. Probability theory gives you the tools to make inferences about un-
certain events. We often use a frequentist approach, the idea that
an event’s probability is approximated by the aggregate past tests
of that event. Another important approach is the Bayesian one,
which introduces the concept of priors: additional information that
you should use to adjust your inferences.
2. Probabilities are non-negative estimates. The set of all possible
outcomes has a probability sum of one. Summing two proba-
bilities tells you the probability of either of two independent
outcomes to happen.

<!-- p.37 -->
probability theory
37
16 https://en.wikipedia.org/wiki/
Caesar_cipher
3. The conditional probability P(A|B) tells you the probability of an
outcome A given that you know another outcome B happened. If
P(A|B)̸ = P(A) then the two outcomes are not independent. Bayes’
Theorem allows you to infer P(A|B) from P(B|A).
4. When we track the change over time of one or more random
variables, we’re observing a stochastic process. Markov processes
are stochastic processes whose status exclusively depends on the
status of the system in the previous time step.
5. There are alternative to probability theory when working with
uncertainty. Dempster-Shafer’s theory of evidence allows to work
with the degrees of beliefs in specific hypotheses, while fuzzy logic
allows for multiple things to be a little bit true at the same time.
2.10
Exercises
1. Suppose you’re tossing two coins at the same time. They’re loaded
in different ways, according to the table below. Calculate the
probability of getting all possible outcomes:
p1(H)
p2(H)
H-H
H-T
T-H
T-T
0.5
0.5
0.6
0.7
0.4
0.8
0.1
0.2
0.3
0.4
2. 60% of the emails hitting my inbox is spam. You design a phe-
nomenal spam filter which is able to tell me, with 98% accuracy,
whether an email is spam or not: if an email is not spam, the sys-
tem has a 98% probability of saying so. The filter knows 60% of
emails are spam and so it will flag 60% of my emails. Suppose
that, at the end of the week, I look in my spam box and see 963
emails. Use Bayes’ Theorem to calculate how many of those 963
emails in my spam box I should suspect to be non-spam.
3. You’re given the string: “OCZ XJMMZXO VINRZM”. Each letter
follows a stochastic Markov process with the rules expressed by
the table at http://www.networkatlas.eu/exercises/2/3/data.
txt. Follow the process for three steps and reconstruct the correct
answer. (Note, this is a Caesar cipher16 with shift 7 applied three
times, because the Caesar cipher is a Markov process).
4. Suppose that we are examining a painting and we’re trying to
date it with the century when it was produced. Find out the Belief
and Plausibility values for all hypotheses given the following Mass
