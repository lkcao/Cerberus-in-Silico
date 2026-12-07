# Asking Statistical Questions > Severe Tests

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 124-126. Cite as [Lakens/058_severe_tests.md p.N].

<!-- p.124 -->
Chapter 5. Asking Statistical Questions
methodological falsificationism separates rejection and disproof. In methodological falsifica-
tionism the truth-value of statements is not disproven by facts, but it can be rejected based
on agreed upon methodological procedures. These methodological procedures are never
certain. As explained in the section on interpreting p-values, Popper argues:
Science does not rest upon solid bedrock. The bold structure of its theories
rises, as it were, above a swamp. It is like a building erected on piles.
The piles are driven down from above into the swamp, but not down to
any natural or ‘given’ base; and if we stop driving the piles deeper, it is
not because we have reached firm ground. We simply stop when we are
satisfied that the piles are firm enough to carry the structure, at least for
the time being.
In methodological falsificationism the demarcation criterion is much more liberal than in
dogmatic falsificationism. For example, probabilistic theories are now deemed ‘scientific’
because these can be made ‘falsifiable’ by “specifying certain rejection rules which may render
statistically interpreted evidence ‘inconsistent’ with the probabilistic theory” (Lakatos, 1978,
p. 25).
Popper and especially Lakatos developed methodological falsification further into sophisti-
cated falsificationism. Sophisticated methodological falsificationism stresses that science
is often not simply about testing a theory in an experiment, but testing different theories or
a series of theories against each other in lines of experiments. Furthermore, it acknowledges
that in practice confirmation also plays an important role in deciding between competing
theories. Lakatos attempted to integrate views by Thomas Kuhn (1962) on how scientific
knowledge was generated in practice, but replaced Kuhn’s social and psychological processes
by logical and methodological processes. In sophisticated methodological falsificationism a
theory is falsified if the novel theory 1) predicts novel facts, 2) is able to explain the success of
the previous theory, and 3) some of the novel predictions are corroborated. Falsification no
longer occurs in single tests of predictions, but through progressive and degenerative research
lines. Of course, it is difficult to know if a research line is progressing or degenerating in
a short time scale. According to Meehl (2004) progressive research lines lead to theories
appearing in textbooks, discussion meetings about the theory disappear from conferences,
and the theory is no longer tested but mainly improved. Meehl refers to this endpoint as
‘ensconcement’ and suggests fifty-year ensconcement as a good proxy for the truth (even
though some theories, as those by Newton, can take longer to be falsified). Note that
scientists untrained in philosophy of science often incorrectly characterize Popper’s ideas
about falsification as dogmatic falsificationism, without realizing Popper’s sophisticated
methodological falsificationism was a direct criticism of dogmatic falsificationism.
114

<!-- p.125 -->
5.7. Severe Tests
5.7 Severe Tests
A central feature of methodological falsificationism is to design experiments that provide
severe tests of hypotheses. According to Mayo (2018) “a claim is severely tested to the
extent it has been subjected to and passed a test that probably would have found flaws, were
they present.” Severe tests are not the only goal in science - after all, tautologies can be
severely tested - and the aim of severe tests should be pursued together with the goal to test
interesting theoretical or practical questions. But they are seen as a desireable feature, as
nicely expressed by the physicist Richard Feynman (1974): “I’m talking about a specific,
extra type of integrity that is not lying, but bending over backwards to show how you’re
maybe wrong, that you ought to do when acting as a scientist.” The idea of severe (or ‘risky’)
tests is well explained in the article “Appraising and amending theories: The strategy of
Lakatosian defense and two principles that warrant it” by Paul Meehl (1990a):
A theory is corroborated to the extent that we have subjected it to such risky
tests; the more dangerous tests it has survived, the better corroborated it
is. If I tell you that Meehl’s theory of climate predicts that it will rain
sometime next April, and this turns out to be the case, you will not be
much impressed with my “predictive success.” Nor will you be impressed
if I predict more rain in April than in May, even showing three asterisks
(for p < .001) in my t-test table! If I predict from my theory that it will
rain on 7 of the 30 days of April, and it rains on exactly 7, you might
perk up your ears a bit, but still you would be inclined to think of this as
a “lucky coincidence.” But suppose that I specify which 7 days in April it
will rain and ring the bell; then you will start getting seriously interested
in Meehl’s meteorological conjectures. Finally, if I tell you that on April
4th it will rain 1.7 inches (.66 cm), and on April 9th, 2.3 inches (.90 cm)
and so forth, and get seven of these correct within reasonable tolerance,
you will begin to think that Meehl’s theory must have a lot going for
it. You may believe that Meehl’s theory of the weather, like all theories,
is, when taken literally, false, since probably all theories are false in the
eyes of God, but you will at least say, to use Popper’s language, that it is
beginning to look as if Meehl’s theory has considerable verisimilitude,
that is, “truth-likeness.”
To appreciate the concept of severe tests, it is worth reflecting on what insevere tests look
like. Imagine a researcher who collects data, and after looking at which statistical tests yield
115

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
