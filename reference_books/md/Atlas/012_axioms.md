# I Background Knowledge > Probability Theory > Axioms

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 25-26. Cite as [Atlas/012_axioms.md p.N].

<!-- p.25 -->
probability theory
25
3 Get those Schrödinger coins out of my
classroom!
intuition.
or
or
or
or
or
or
or
Figure 2.2: A visual shorthand
for understanding the mathe-
matical notation of probabilities
(left) and the possible outcomes
of the “tossing a die” event.
To be more concise, we can skip the explicit reference to the vari-
able X. For instance, we can codify the outcome “the die lands on
3” with the symbol 3. In this way, we can write P(3) to refer to the
probability of the die landing on 3, P({2, 4, 6}) for the probability of
landing on an even number, P({2, 4, 6}) ∩P(1) for landing on an even
number and on 1, P(∅) for the probability of nothing happening, and
P(Ω) for the probability of anything possible happening.
2.3
Axioms
When building probability theory we need to establish a set of ax-
ioms: unprovable and – hopefully – self-evident statements that allow
you to derive all other statements of the theory. Probability theory
rests on three of such axioms.
First, the probability of an event is a non-negative number. Or:
talking about a “negative probability” doesn’t make any sense. Worst
case scenario, an event A is impossible, therefore P(A) = 0 – for
instance, this is the “nothing happens” case from the previous section
when A = ∅. If A is possible, P(A) > 0. In a borderless coin toss,
there are only two possible outcomes: heads (H) or tails (T). The coin
cannot land on the non-existing rim. Thus, the probability of landing
on the rim is zero. It cannot be negative.
Second, certain events occur with probability equal to one. That
is, if A is an absolutely certain event, P(A) = 1. Using the notation
from the previous section: P(Ω) = 1, with Ω= {H, T} for a coin toss.
Note that there isn’t anything magical about the number 1, we could
have said that the maximum probability is equal to 42, π, or “meh”.
It’s just a convenient convention to define your units.
Third, the probability of happening for mutually exclusive events
is the sum of their probabilities, or P({H, T}) = P(H) + P(T). A coin
cannot land on heads and tails at the same time3, thus the probability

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
