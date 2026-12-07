# I Background Knowledge > Probability Theory > Notation

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 24-25. Cite as [Atlas/011_notation.md p.N].

<!-- p.24 -->
24
the atlas for the aspiring network scientist
Frequentist
Experiment outcome
Future expectation
Bayesian
Prior expectation
Updating priors
Figure 2.1: Schematics of the
mental processes used by a fre-
quentist and a Bayesian when
presented with the results of an
experiment.
2.2
Notation
Probability theory is useful because it gives us the instruments to talk
about uncertain processes. For instance, a process could be tossing a
die. The first important thing is to understand the difference between
outcome and event. An outcome is a single possible result of the experi-
ment. A die landing on 2 is an outcome. An event is a set of possible
outcomes on which we’re focusing. In our convention, we use X
to refer to outcomes. X is a random variable and it can take many
values and forms, and we don’t know which of them it will be before
actually running the process. As for events, they are the focus of all
questions in probability theory: you can sum up probability theory
as the set of instruments that allow you to ask and answer questions
about events (sets of X) such as: “What is the probability that X, the
outcome of the process, is this and/or this but not that and/or that?”
Mathematically one writes such a question as P(X ∈S), where S is
a set of the values that X takes in our question. X is an outcome, X ∈
S is an event. For instance, if we were asking about the event “will
the die land on an even number?”, S = {2, 4, 6}. So, P(X ∈S) asks
what’s the probability of the “die lands on an even number” event
– or for X to take either of the 2, 4, 6 values. Note that elements in S
are all possible alternatives: if we write P(X ∈{2, 4, 6}), we’re asking
about the probability of landing on 2 or 4 or 6. If you want to have
the probability of two events happening simultaneously, you have to
explicitly specify it with set notation: P(X ∈{2, 4, 6}) ∩P(X ∈{1})
asks the probability of landing on an even side and on 1 at the same
time.
We also need to consider special questions. For instance, there
is the case in which no event happens: P(X ∈∅) (here ∅refers to
the empty set, a set containing no elements). The converse is also
important: the probability of any event happening. In the case of
the die, there are a total of six possible outcomes. Notation-wise, we
define the set of all possible outcomes as Ω= {1, 2, 3, 4, 5, 6}. So
this is represented as P(X ∈{1, 2, 3, 4, 5, 6}), or P(X ∈Ω). Figure
2.2 shows how the mathematical notation corresponds to our visual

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
