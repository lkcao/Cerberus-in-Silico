# I Background Knowledge > Probability Theory > Bayes' Theorem

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 27-29. Cite as [Atlas/014_bayes_theorem.md p.N].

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

<!-- p.28 -->
28
the atlas for the aspiring network scientist
P(W|H) = P(H|W)P(W)
P(H)
.
Figure 2.4 shows a graphical proof of the theorem. When trying
to derive P(W|H)P(H), we realize that’s identical to P(H|W)P(W),
from which Bayes’ theorem follows.
P(
) = 5/9
P(
|
) = 4/5
X
=
P(
) P(
|
) = 4/9
P(
) = 6/9
P(
|
) = 4/6
X
=
P(
) P(
|
) = 4/9
P(
) P(
|
)
P(
) P(
|
) =
P(
|
) =
P(
) P(
|
)
P(
)
Figure 2.4: The table on the left
shows the occurrence of all pos-
sible events: red circles (5), blue
borders (6), red circles with
blue borders (4) and neither (2).
I already told you that I’m a pretty good coin rigger (P(H|W) =
0.9). For the sake of the argument, let’s assume I’m a very honest
person: the probability I cheat is fairly low (P(W) = 0.3).
Now, what’s the probability of landing on heads (P(H))? P(H) is
trickier than it appears, because we’re in a world where people might
cheat. Thus we can’t be naive and saying P(H) = 0.5. P(H) is 0.5
if rigging coins is impossible. It’s more correct to say P(H| −W) =
0.5: a non rigged coin (if W didn’t happen, which we refer to as
−W) is fair and lands on heads 50% of the times. The real P(H) is
P(H| −W)P(−W) + P(H|W)P(W). In other words: the probability
of the coin landing on heads is the non rigged heads probability if I
didn’t rig it (P(H| −W)P(−W)) plus the rigged heads probability if I
rigged it (P(H|W)P(W)).
The probability of not cheating P(−W) is equal to 1 −P(W). This
is because cheating and non cheating are mutually exclusive and
either of the two must happen. Thus we have Ω= {W, −W}. Since
P(Ω) = 1 and P(W) = 0.3, the only way for P(W, −W) to be equal to
1 is if P(−W) = 0.7.
This leads us to: P(H) = P(H| −W)P(−W) + P(H|W)P(W) =
0.5 × 0.7 + 0.9 × 0.3 = 0.62. Shocking.
The aim of Bayes’ theorem is to update your prior about me
cheating (P(W)) given that, suspiciously, the toss went in my favor
(P(W) →P(W|H)). Plugging in the numbers in the formula:
P(W|H) = 0.9 × 0.3
0.62
= 0.43.

<!-- p.29 -->
probability theory
29
5 Of course, in the real world, if you
took the test it means you thought you
might have cancer. Thus you were not
drawn randomly from the population,
meaning that you have a higher prior
that you had cancer. Therefore, the test
is more likely right than not. Bayes’
theorem doesn’t endorse carelessness
when receiving a bad news from a very
accurate medical test.
6 Albert Einstein. Über die von der
molekularkinetischen theorie der
wärme geforderte bewegung von in
ruhenden flüssigkeiten suspendierten
teilchen. Annalen der physik, 4, 1905
7 Louis Bachelier. Théorie de la spécu-
lation. In Annales scientifiques de l’École
normale supérieure, volume 17, pages
21–86, 1900
A couple of interesting things happened here. First, since the event
went in my favor, your prior about me possibly cheating got updated.
Specifically, the event became more likely: from 0.3 to 0.43. Second,
even if my success probability after cheating is very high, it is still
more likely that I didn’t cheat, because your prior about my lack of
integrity was low to begin with.
This second aspect is absolutely crucial and it’s easy to get it
wrong in everyday reasoning. The textbook example is the cancer
diagnosing machine. Let’s say that 0.1% of people develop a cancer,
and we have this fantastic diagnostic machine with an accuracy of
99.9%: the vast majority of people will be diagnosed correctly (posi-
tive result for people with cancer and negative for people without).
You test yourself and the test is positive. What’s your chance of hav-
ing cancer? 99.9% accuracy is pretty damning, but before working on
your last will, you apply Bayes’ Theorem:
P(C|+) =
0.999 × 0.001
0.999 × 0.001 + 0.001 × 0.999 = 0.5.
The probability you have cancer is not 99.9%: it’s a coin toss! (Still
bad, but not that bad).5
The real world is a large and scary environment. Many different
things can alter your priors and have different effects on differ-
ent events. The way a Bayesian models the world is by means of a
Bayesian network: a special type of network connecting events that
influence each other. Exploring a Bayesian network allows you to
make your inferences by moving from event to event. I talk more
about Bayesian networks in Section 6.4.
2.6
Stochasticity
Colloquially, a stochastic process is one or more random variables
that change their values over time. The quintessential stochastic pro-
cess is Brownian motion. Brown observed very light pollen particles
on water changing directions, following a stochastic path that seemed
governed purely by randomness. Interestingly, this problem was later
solved by Einstein in one of his first contributions to science6, work-
ing off important prior work7. He explained the seemingly random
changes of direction as the result of collision between the pollen and
water molecules jiggling in the liquid.
When you have a stochastic process, there is an almost infinite set
of results. The pollen can follow potentially infinite different paths.
When you observe an actual grain, you obtain only one of those
paths. The observed path is called a realization of the process. Figure
2.5 shows three of such realizations, which should help you visualize
