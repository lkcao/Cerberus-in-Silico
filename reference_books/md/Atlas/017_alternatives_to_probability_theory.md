# I Background Knowledge > Probability Theory > Alternatives to Probability Theory

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 32-36. Cite as [Atlas/017_alternatives_to_probability_theory.md p.N].

<!-- p.32 -->
32
the atlas for the aspiring network scientist
about the result of the next toss – under the absolute certainty that
the coin is fair. The probability of Xt = x is simply P(Xt = x): there’s
no information you can gather from your previous state.
Finally, we have higher-order Markov processes. Higher-order
means that the Markov process now has a memory. A Markov pro-
cess of order 2 can remember one step further in the past. This means
that, now, P(Xt = x|Xt−1 = xt−1, Xt−2 = xt−2): to know the probabil-
ity of Xt = x, you need to know the state value of Xt−2 as well as of
Xt−1. More generally, P(Xt = x|Xt−1 = xt−1, Xt−2 = xt−2, ..., Xt−m =
xt−m), with m ≤t.
The classical network examples of a higher order Markov pro-
cess is the non-backtracking random walk (Figure 2.8). In a non-
backtracking random walk, once you move from node u to node
v, you are forbidden to move back from v to u. This means that,
once you are in v, you also have to remember that you came from u.
Higher order Markov processes are the bread and butter of higher
order network problems, which is the topic of Chapter 34.
No backtracking!
Figure 2.8: A non-backtracking
random walk. The green arrows
show the state transitions.
2.8
Alternatives to Probability Theory
When it comes to dealing with uncertainty, probability theory is not
the only game in town. Here I briefly present two alternatives. These
will be handy when we focus specifically on probabilistic networks in
Chapter 28.
Dempster-Shafer’s Theory of Evidence
In Dempster-Shafer’s theory of evidence (DST) we take the key
insight from Bayes and we turn it up to eleven. One thing that under-
lies Bayesian thought is that probabilities are subjective. If two people
have different priors, say A and B such that P(A)̸ = P(B), then they
will disagree on the probability of event C, which will depend on the
priors. This doesn’t happen with a frequentist framework, because
there are no priors and P(C) is based on objective data available
to everyone. However, besides this subjectivity, Bayes still uses the
axioms and the rules of probability theory.

<!-- p.33 -->
probability theory
33
9 Arthur Dempster. Upper and lower
probabilities induced by a multi-valued
mapping. Annals of Mathematical
Statistics, 38, 1967
10 Glenn Shafer. A mathematical theory of
evidence, volume 42. Princeton university
press, 1976
11 Judea Pearl. Reasoning with belief
functions: An analysis of compatibility.
International Journal of Approximate
Reasoning, 4(5-6):363–389, 1990
DST is a generalization of probability theory, which moves from
exact probabilities to probability intervals. Its central parts are beliefs
and plausibilities, and these two things don’t necessarily behave like
probabilities9,10.
T
?
0
0.5
0.4
0.1
Mass
Figure 2.9: An illustration of
Mass in DST. After tossing a
coin (left) each each subset of Ω
obtains a value.
Starting with beliefs, the first thing you need is a degree of belief,
which estimates your ability to prove a set of beliefs11. This degree
of belief is quantified by a function which is conventionally called its
Mass function. Figure 2.9 shows a relatively simple example when
tossing a coin – slightly loaded on heads. The distinction between
Mass in DST and classical probability is that it considers the case
“we don’t know whether heads or tail” as distinct from “heads” and
“tail”. In probability theory, you wouldn’t make this distinction,
because no other outcome than heads or tails can happen, even if for
some reason you don’t know the outcome. But in DST you want to
model this, because we’re talking about the ability of proving our
statement, so we need to specifically take into account the situation
in which we don’t actually know the result – e.g., if the coin rolled
under the sofa and we can’t see it. In that case, we don’t have any
evidence to say that the coin landed on heads or tail.
In summary, if Ω= {H, T}, then p(Ω) = p(H) + p(T) = 1,
but Mass(Ω)̸ = Mass(H) + Mass(T): Mass(Ω) is less trivial and
actually informative – it is the amount of uncertainty we have about
the outcome of the event given the imperfection of our evidence.
So the Mass function is basically giving all the available evidence a
probability and obeys the following two rules:
1. Mass(∅) = 0, and
2.
∑
X∈2ΩMass(X) = 1.
Here, 2Ωmeans all possible subsets of Ω, which in my simple
case are: ∅, {H}, {T}, and {H, T}. The first property means that it’s
impossible to prove that nothing happened – we know we tossed
the coin, it must have landed on something. That’s why the ugly
coin toss drawing on the left of Figure 2.9 is necessary: to show we
performed the tossing. The second property means that Ωcontains
all possible answers to our question – so what’s actually true must be
a subset of Ω.

<!-- p.34 -->
34
the atlas for the aspiring network scientist
T
?
T
H/T
0
0.5
0.4
0.1
0
0.5
0.4
1.0
Mass
Hyp.
Belief
Figure 2.10: An illustration
of Belief in DST, based on the
Mass from Figure 2.9. Note
how Belief of a subset of size 1
is equal to its Mass.
Now that you know the probabilities of all possible outcomes, you
must make a hypothesis which is a set of potential outcomes. To
estimate your ability to prove your hypothesis, you sum all the Mass
values of all the subsets of your hypothesis. This is the Belief func-
tion, and you can see how it works in Figure 2.10. If your hypothesis
has no support in the gathered evidence then its Belief value is zero,
while if it is absolutely certain then Belief evaluates to one. So Belief
tells you how likely your hypothesis – or any of its subsets – is to be
proven given the available evidence.
T
?
T
H/T
0
0.5
0.4
0.1
0
0.5
0.4
1.0
0
0.6
0.5
1.0
Mass
Hyp.
Belief Plaus.
Figure 2.11: An illustration of
Plausibility in DST, based on
the Mass and Belief Figure 2.10.
DST also allows to compute the Plausibility function, which is an
upper bound of Belief. In practice, you can tally up all the evidence
of your hypothesis not containing the truth and take the inverse of it.
Figure 2.11 shows how it works. Plausibility is basically estimating
how much your hypothesis can survive an attempt to prove it false.
A handy rule to remember is that Plausibility(X) = 1 −Belie f ( ¯X),
where ¯X is the complementary set of X – the plausibility of some-
thing is the opposite of your belief of that something being proven
false.
We go through the trouble of defining these things because DST
has some advantages. For instance, there are some operations you
can do with the Belief and Plausibility functions – which we are not
going to see here – but allow you to work with different hypotheses
in conflict. Classical probability theory is ill suited to handle these
cases. For instance, suppose that the ice cream shop has three flavors:
chocolate, strawberry, and vanilla. We want to share an ice cream
and my preference is 99% chocolate and 1% vanilla, while yours are
99% strawberry and 1% vanilla. We should obviously go for vanilla,
and DST agrees, but if we took a probabilistic approach ignoring
DST, you might instead say that vanilla is the least likely solution,
and we would end up with either chocolate of strawberry, much

<!-- p.35 -->
probability theory
35
12 Kari Sentz and Scott Ferson. Combi-
nation of evidence in dempster-shafer
theory. 2002
13 Petr Hájek. Metamathematics of fuzzy
logic, volume 4. Springer Science &
Business Media, 2013
14 Ebrahim H Mamdani. Application of
fuzzy algorithms for control of simple
dynamic plant. In Proceedings of the
institution of electrical engineers, volume
121, pages 1585–1588. IET, 1974
15 Tomohiro Takagi and Michio Sugeno.
Fuzzy identification of systems and its
applications to modeling and control.
IEEE transactions on systems, man, and
cybernetics, (1):116–132, 1985
to the distress of either of us. For instance by naively aggregating
probabilities as 49.5% for each strawberry and chocolate. To be fair,
DST also ends up saying weird things occasionally, which has led
researchers to formulate ways to turn it into computable functions
that are different from the ones I explained12.
Moreover, probability theory must assign a probability to an event,
even if there is no evidence for it, while DST can simply give it zero
Mass. For instance, if we have a potentially loaded die, in probability
theory using a Bayesian approach we must start by assigning a prior
probability of 1/6 to all outcomes even if we have zero evidence for it.
In DST, you’d give them Mass zero instead, and Mass one to Ωand
then start gathering evidence.
Fuzzy Logic
In probability theory, you only deal with boolean events, whose truth
values can either be zero or one. Either something is false or it is
true. The coin either landed on heads or on tails. In fuzzy logic, you
work with something different. Things can have degrees of truthiness,
which is to say we assign them a truth value between zero and one.
If it is zero, we’re certain that a statement is false, if it is one we’re
certain it is true, and if it is a value in between then there is some
vagueness about whether it is true or false13.
For instance, at the moment of writing this paragraph I am 39
years old. Is that young or old? Well, you could line up 100 people
and ask them this question. Maybe 60 will say that I’m young, 39
will say that I’m old (I’m so insecure I am disrespected even in my
thought experiments), and 1 will say something else. In probability
theory you could model this as something like: there’s a 39% chance
a random person will call me old (hey!). But in fuzzy logic you’d
do something different. You could say that I belong to both the sets
of young people and old people, with different strengths. I’m 60%
young and 39% old – I frankly don’t know if that’s an improvement
over the alternative.
The consequences of this difference lead to different outcomes
when working with fuzzy logic. We’ll see a basic common example14,
but know that there are alternative ways to implement fuzzy logic15.
Let’s assume that the degree to which a person belongs to an age
class depends on their age, following the function I draw in Figure
2.12.
For the age I highlight, probability theory can say the following
things:
• The probability of picking somebody who could call me both
young and old (assuming I ask multiple time and people can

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
