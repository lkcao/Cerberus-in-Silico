# Asking Statistical Questions > Risky Predictions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 126-128. Cite as [Lakens/059_risky_predictions.md p.N].

<!-- p.126 -->
Chapter 5. Asking Statistical Questions
a statistically significant result, thinks up a theory. What is the problem of this practice,
known as hypothesizing after results are known, or HARKing (Kerr, 1998)? After all, the
hypothesis this researcher comes up with could be correct! The reason that HARKing in
science is problematic is that the statistical test is completely insevere: There is no way that
the statistical test could have proven the claim wrong, if it was wrong. Again, the claim may
be correct, but the test does not increase our confidence in this in any way. Mayo (2018) calls
this: Bad Evidence, No Test (BENT). A similar problem occurs when researchers engage
in questionable research practices. As these practices can substantially inflate the Type 1
error rate, they greatly increase the probability a test will corroborate a prediction, even if
that prediction is wrong. Again, the severity of the test is impacted. Of course, you can use
questionable research practices and reach a correct conclusion. But after p-hacking, the test
has a greatly reduced capacity to prove the researcher wrong. If this lack of a severe test is
not transparently communicated, readers are fooled into believing a claim has been severely
tested, when it has not. These problems can be mitigated by preregistering the statistical
analysis plan (Lakens, 2019).
5.8 Risky Predictions
The goal of a hypothesis test is to carefully examine whether predictions that are derived
from a scientific theory hold up under scrutiny. Not all predictions we can test are equally
exciting. For example, if a researcher asks two groups to report their mood on a scale from
1 to 7, and then predicts the difference between these groups will fall within a range of -6
to +6, we know in advance that it must be so. No result can falsify the prediction, and
therefore finding a result that corroborates the prediction is completely trivial and a waste
of time.
Themostcommondivisionofstatesoftheworldthatarepredictedandthatarenotpredicted
by a theory in null-hypothesis significance testing is the following: An effect of exactly zero
is not predicted by a theory, and all other effects are taken to corroborate the theoretical
prediction. Here, I want to explain why this is a very weak hypothesis test. In certain lines
of research, it might even be a pretty trivial prediction. It is quite easy to perform much
stronger tests of hypotheses. One way would be to reduce the alpha level of a test, as this
increases the probability of being proven wrong, when the prediction is wrong. But it is also
possible to increase the riskiness of a test by reducing which outcomes are still considered
support for the prediction.
Take a look at the three circles below. Each circle represents all possible outcomes of an
empirical test of a theory. The blue line illustrates the state of the world that was observed
in a (hypothetical) perfectly accurate study. The line could have fallen anywhere on the
circle. We performed a study and found one specific outcome. The black area in the circle
represents the states of the world that will be interpreted as falsifying our prediction, whereas
the white area illustrates the states in the world we predicted, and that will be interpreted as
corroborating our prediction.
116

<!-- p.127 -->
5.8. Risky Predictions
Figure 5.3: Three circles vizualizing predictions that exclude different parts of the world.
In the figure on the left, only a tiny fraction of states of the world will falsify our prediction.
This represents a hypothesis test where only an infinitely small portion of all possible states
of the world is not in line with the prediction. A common example is a two-sided null-
hypothesis significance test, which forbids (and tries to reject) only the state of the world
where the true effect size is exactly zero.
Inthemiddlecircle, 50%ofallpossibleoutcomesfalsifytheprediction, and50%corroborates
it. A common example is a one-sided null-hypothesis test. If you predict the mean is larger
than zero, this prediction is falsified by all states of the world where the true effect is either
equal to zero, or smaller than zero. This means that half of all possible states of the world
can no longer be interpreted as corroborating your prediction. The blue line, or observed
state of the world in the experiment, happens to fall in the white area for the middle circle,
so we can still conclude the prediction is supported. However, our prediction was already
slightly riskier than in the circle on the left representing a two-sided test.
In the scenario in the right circle, almost all possible outcomes are not in line with our
prediction – only 5% of the circle is white. Again, the blue line, our observed outcome,
falls in this white area, and our prediction is confirmed. However, now our prediction is
confirmed in a very risky test. There were many ways in which we could be wrong – but we
were right regardless.
Although our prediction is confirmed in all three scenarios above, philosophers of science
such as Popper and Lakatos would be most impressed after your prediction has withstood
the most severe test (i.e., in the scenario illustrated by the right circle). Our prediction was
most specific: 95% of possible outcomes were judged as falsifying our prediction, and only
5% of possible outcomes would be interpreted as support for our theory. Despite this high
hurdle, our prediction was corroborated. Compare this to the scenario on the left – almost
any outcome would have supported our theory. That our prediction was confirmed in the
scenario in the left circle is hardly surprising.
Making more risky range predictions has some important benefits over the widespread use
of null-hypothesis tests. These benefits mean that even if a null-hypothesis test is defensible,
it would be preferable if you could test a range prediction. Making a more risky prediction
117

<!-- p.128 -->
Chapter 5. Asking Statistical Questions
gives your theory higher verisimilitude. You will get more credit in darts when you correctly
predict you will hit the bullseye, than when you correctly predict you will hit the board.
Many sports work like this, such as figure skating or gymnastics. The riskier the routine
you perform, the more points you can score, since there were many ways the routine could
have failed if you lacked the skill. Similarly, you get more credit for the predictive power of
your theory when you correctly predict an effect will fall within 0.5 scale points of 8 on a 10
point scale, than when you predict the effect will be larger than the midpoint of the scale.
Meehl (1967) compared the use of statistical tests in psychology and physics and notes that in
physics researchers make point predictions. One way to test point predictions is to examine
whether the observed mean falls between an upper and lower bound. In chapter 9 we will
discuss how to perform such tests, such as equivalence tests or minimum effect tests, in
practice. Although equivalence tests are often used to test whether an effect falls within a
specified range around 0, and interval hypothesis test can be performed around any value,
and thereby used to perform more risky tests of hypotheses.
Although Meehl prefers point predictions that lie within a certain range, he doesn’t com-
pletely reject the use of null-hypothesis significance testing. When he asks ‘Is it ever correct
to use null-hypothesis significance tests?’ his own answer is ‘Of course it is’ (Meehl, 1990a).
There are times, such as very early in research lines, where researchers do not have good
enough models, or reliable existing data, to make point or range predictions. Other times,
two competing theories are not more precise than that one predicts rats in a maze will learn
something, while the other theory predicts the rats will learn nothing. As Meehl (1990a)
writes: “When I was a rat psychologist, I unabashedly employed significance testing in
latent-learning experiments; looking back I see no reason to fault myself for having done so
in the light of my present methodological views.”
There are no good or bad statistical approaches – all statistical approaches are provide an
answer to a specific question. It makes sense to allow traditional null-hypothesis tests early
in research lines, when theories do not make more specific predictions than that ‘something’
will happen. But we should also push ourselves to develop theories that make more precise
range predictions, and then test these more specific predictions in interval hypothesis tests.
More mature theories should be able to predict effects in some range – even when these
ranges are relatively wide.
5.9 Do You Really Want to Test a Hypothesis?
A hypothesis test is a very specific answer to a very specific question. We can use a dart game
as a metaphor for the question a hypothesis test aims to answer. In essence, both a dart game
and a hypothesis test are a methodological procedure to make a directional prediction: Is A
better or worse than B? In a dart game we very often compare two players, and the question
is whether we should act as if player A is the best, or player B is the best. In a hypothesis
118
