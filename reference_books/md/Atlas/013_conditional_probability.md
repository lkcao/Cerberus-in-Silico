# I Background Knowledge > Probability Theory > Conditional Probability

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 26-27. Cite as [Atlas/013_conditional_probability.md p.N].

<!-- p.26 -->
26
the atlas for the aspiring network scientist
that it lands on heads or tails is the sum of the probability of landing
on heads and the probability of landing on tails.
As a corollary, you can also multiply probabilities. If A and B are
independent events, then P(A)P(B) – their multiplication – tells you
the probability of both events happening. Independent events are
events that have no relation to each other, such as you getting a pro-
motion and the appearance of a new spot on the sun. For dependent
events, you need to take into account this dependence before apply-
ing the multiplication. In a fair die, P(1) = P(2) = 1/6, but we know
that you can’t get a 1 if you are getting a 2, so P(1)P(2) is actually
zero, not 1/36. How to perform this check leads us to the world of
conditional probabilities.
2.4
Conditional Probability
Events do not usually happen in isolation. Things that have hap-
pened in the past might influence what will happen in the future.
There is a certain probability that the coin will land on heads: P(H).
But if I know something happened to the coin before the toss –
maybe I put some weights in it, event W – then the probability of
heads will change. To handle this scenario, we introduce the concept
of “conditional probability”. In our scenario, the notation is P(H|W).
P(H|W) is the probability of the coin landing on heads – H – given
that event W happened.
This view of probability is particularly in line with the Bayesian
interpretation, as what you call “prior” is really a synthesis of every-
thing that happened in the past. That is not to say that a frequentist
cannot understand conditional probabilities: they can, they just take
the usual approach of simply observing what happen before/after
something and be done with it.
Conditional probabilities enable you to make a nice set of infer-
ences. Figure 2.3 shows the most basic ones. If you measure P(H|W),
P(H) = 0.5
Ws
P(H|W) < P(H)
P(H|W) = P(H)
P(H|W) > P(H)
Figure 2.3: The baseline prob-
ability of H is 0.5. When you
add feet to the coin (W) the
coin is more likely to land
on the opposite side. Thus,
P(H|W)̸
=
P(H) and the two
events are not independent –
unless you add feet on both
sides as in the bottom example.

<!-- p.27 -->
probability theory
27
4 Note that here I’m talking about
statistical independence, which is not
the same as causal independence. Two
events could be statistically dependent
without being causally dependent. For
instance, the number of US computer
science doctorates is statistically
dependent with the total revenue of
arcades (http://www.tylervigen.com/
spurious-correlations). This is what
the mantra “correlation does not imply
causation” means: correlation is mere
statistical dependence, causation is
causal dependence, and you shouldn’t
confuse one with the other. You should
check [Pearl and Mackenzie, 2018] to
delve deeper into this.
you can figure out what event W did to the coin. If P(H|W) > P(H),
it means that adding the weight to the coin made it more likely to
land on heads. P(H|W) < P(H) means the opposite: your coin is
loaded towards tails. The P(H|W) = P(H) case is equally interesting:
it means that you added the weight uniformly and the odds of the
coin to land on either side didn’t change.
This is a big deal: if you have two events and this equation, then
you can conclude that the events are independent – the occurrence of
one has no effect on the occurrence of the other4. This should be your
starting point when testing a hypothesis: the null assumption is that
there is no relation between an outcome (landing on heads) and an
intervention (adding a weight). “Unless,” Mr. Bayes says, “You have a
strong prior for that to be the case.”
Reasoning with conditional probabilities is trickier than you might
expect. The source of the problem is that, typically, P(H|W)̸ =
P(W|H), and often dramatically so. Suppose we’re tossing a coin to
settle a dispute. However, I brought the coin and you think I might
be cheating. You know that, if I loaded the coin, the probability of it
landing on heads is P(H|W) = 0.9. However, you can’t see nor feel
the weights: the only thing you can do is tossing it and – presto! – it
lands on heads. Did I cheat?
Naively you might rush and say yes, there’s a 90% chance I
cheated. But that’d be wrong, because the coin already had a 50%
chance of landing on heads without any cheating. Thus P(H|W)̸ =
P(W|H), and what you really want to estimate is the probability I
cheated given that the coin landed on heads: P(W|H). How to do so,
using what you know about coins (P(H)) and what you know about
my integrity (P(W)), is the specialty of Bayes’ Theorem.
2.5
Bayes’ Theorem
Bayes’ Theorem is an almost magical formula that allows you to
estimate the probability of an event based on your priors. Keep-
ing the example of cheating on a coin toss, we want to estimate the
probability I cheated and rigged the coin so it lands on heads after
we tossed it and it indeed landed on heads – in mathematical nota-
tion: P(W|H). To do so, you need to have priors. You need to know:
what’s the probability of heads for all coins in the world (whether
they are rigged or not, P(H)), what’s the probability I rigged the
coin (P(W)), and what is the probability of obtaining heads on a
rigged coin (P(H|W)). Without further ado, here’s one of the most
important formulas in human history:
