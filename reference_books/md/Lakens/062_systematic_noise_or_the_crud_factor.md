# Asking Statistical Questions > Systematic Noise, or the Crud Factor

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 133-136. Cite as [Lakens/062_systematic_noise_or_the_crud_factor.md p.N].

<!-- p.133 -->
5.10. Directional (One-Sided) versus Non-Directional (Two-Sided) Tests
(e.g., F(1, 100), or in other words as long as only two groups are compared. We can see in
Figure 5.6 that the two distributions touch at t = 1 (as 1^2 = 1), and that the F-test has no
negative values due to the squared nature of the distribution. The critical t-value, squared,
of a non-directional t-test with a 5% error rate equals the critical F-value for an F-test, which
is always one-sided, with a 5% error rate. Due to the ‘squared’ nature of an F-test, an F-test
is always non-directional. You can logically not halve the p-value in an F-test to perform a
‘one-sided’ test, because you can’t have a directional F-test. When comparing two groups,
you can use a t-test instead of an F-test, which can be directional.
F−distribution, df1 =  1 , df2 =  100
F− or t−value
Density
−5
−3
−1
0
1
2
3
4
5
6
7
8
Figure 5.6: Distribution and rejection areas for a two-sided t-test and the corresponding
F-test with df1 = 1 and df2 = 100.
A final concern raised against one-sided tests is that surprising findings in the opposite
direction might be meaningful, and should not be ignored. I agree, but this is not an
argument against one-sided testing. The goal in hypothesis testing is, not surprisingly, to
test a hypothesis. If you have a directional hypothesis, a result in the opposite direction can
never confirm your hypothesis. It can lead one to create a new hypothesis, but this new
hypothesis should be tested on a new dataset (de Groot, 1969). It makes sense to describe
an unexpected effect in the opposite direction of your prediction, but there is a difference
between describing data, and testing a hypothesis. A one-sided hypothesis test does not
prohibit researchers from describing unexpected data patterns. And if you really want to
test if there is an effect in either direction, simply preregister a two-sided test.
123

<!-- p.134 -->
Chapter 5. Asking Statistical Questions
5.11 Systematic Noise, or the Crud Factor
Meehl (1978) believes “the almost universal reliance on merely refuting the null hypothesis
as the standard method for corroborating substantive theories in the soft areas is a terrible
mistake, is basically unsound, poor scientific strategy, and one of the worst things that ever
happened in the history of psychology”. At the same time, he also wrote: “When I was a rat
psychologist, I unabashedly employed significance testing in latent-learning experiments;
looking back I see no reason to fault myself for having done so in the light of my present
methodologicalviews”(Meehl, 1990a). Whenheasks‘Isitevercorrecttousenull-hypothesis
significance tests?’ his own answer is:
Of course it is. I do not say significance testing is never appropriate or
helpful; there are several contexts in which I would incline to criticize a
researcher who failed to test for significance.
Meehl is not of the opinion that null hypothesis significance tests are not useful at all,
but that the question if any difference from zero exists is sometimes not a very interesting
question to ask. Crucially, Meehl is especially worried about the widespread use of null
hypothesis significance tests where there is room for systematic noise, or the crud factor in
the data that are analyzed. The presence of systematic noise in data means that it is extremely
unlikely that the null hypothesis is true, and combined with a large enough dataset, the
question whether the null hypothesis can be rejected is uninteresting.
Systematic noise can only be excluded in an ideal experiment. In this ideal experiment, only
one single factor can lead to an effect, such as in a perfect randomized controlled trial.
Perfection is notoriously difficult to achieve in practice. In any not perfect experiment,
there can be tiny causal factors that, although not being the main goal of the experiment,
lead to differences between the experimental and control condition. Participants in the
experimental condition might read more words, answer more questions, need more time,
have to think more deeply, or process more novel information. Any of these things could
slightly move the true effect size away from zero – without being related to the independent
variable the researchers aimed to manipulate. The difference is reliable, but not caused by
anything the researcher is theoretically interested in. In real life, experiments are not even
close to perfect. Consequently, there is always some room for systematic noise, although
there is no way to know how large this systematic noise is in any specific study.
Systematic noise is especially a problem in studies where there is no randomization, such
as in correlational studies. As an example of correlational data, think about research that
examines differences between women and men. In such a study the subjects cannot be
randomly assigned to each condition. In such non-experimental studies, it is possible that
‘everything is correlated to everything’. Or slightly more formally, crud can be defined
as the epistemological concept that, in correlational research, all variables are connected
through multivariate causal structures which result in real non-zero correlations between all
124

<!-- p.135 -->
5.11. Systematic Noise, or the Crud Factor
variables in any given dataset (Orben & Lakens, 2020). For example, men are on average
taller than women, and as a consequence men will be asked by strangers to pick an object
from a high shelf in a supermarket a bit more often tham women. If we ask men and
women ‘how often do you help strangers’ this average difference in height has some tiny
but systematic effect on their responses, even though a researcher might be theoretically
interested in differences unrelated to height. In this specific case, systematic noise moves the
mean difference from zero to a slightly higher value for men – but an unknown number of
other sources of systematic noise are at play, and these all interact, leading to an unknown
final true population difference that is very unlikely to be exactly zero.
As a consequence, some scientific fields find tests of correlations relatively uninteresting.
Researchers in these fields might find it interesting to estimate the size of correlations,
but they might not find it worthwhile to perform a null hypothesis significance test for a
correlation, as with a large enough dataset, statistical significance is practically guaranteed.
This is increasingly true, the bigger the dataset. As an anecdote, while working on a paper
on sequential analysis, I asked my collaborator Prof. Wassmer why the rpact package did
not have a module for tests of correlations. He replied that there was not enough interest in
null hypothesis significance tests for correlations in biopharmaceutical statistics, because as
everything correlates with everything anyway, why would anyone want to test it?
When you perform a nil null hypothesis test, you should justify why the nil null hypothesis
is an interesting hypothesis to test against. This is not always self-evident, and sometimes the
nil null hypothesis is simply not very interesting. Is it plausible that the nil null hypothesis
is true? If not, then it is more interesting to perform a minimal effect test. For a concrete
example of how to determine if the presence of crud warrants the use of minimal effect tests
in a literature, see C. J. Ferguson & Heene (2021).
Several Many Lab Registered Replication Reports in psychology, where randomized experi-
ments with very large sample sizes are performed that revisit published findings, have shown
that for for all practical purposes, and given the sample sizes psychologists are able to collect,
it has proven surprisingly difficult to find significant effects. A multilab replication study
examining the action-sentence compatibility effect showed an average effect on the logarithm
of the lift-off times close to 0 [-0.006, 0.004] in 903 native English speakers (Richard D.
Morey et al., 2021). A Registered Replication Report examining the effect of priming partic-
ipants with either professor or hooligan related concepts yielded a non-significant difference
in the number of general knowledge questions answered of a difference of 0.14% [−0.71%,
1.00%] in a sample of 4493 participants (O’Donnell et al., 2018). A Registered Replication
Report examining the effect of recalling the ten commandments or 10 books read in high-
school on how often people cheated on a problem-solving task showed a non-significant
difference of 0.11 [-0.09; 0.31] matrices in a sample of 4674 participants (Verschuere et
al., 2018). A Registered Replication Report testing the facial feedback hypothesis showed
a non-significant effect on funniness ratings between conditions where participants were
manipulated to move muscles related to smiling or pouting of 0.03 [−0.11; 0.16] scale units
in a sample of 1894 participants (Wagenmakers et al., 2016). A multi-lab replication study
of the ego-depletion effect (which will feature more prominently in the chapter on bias)
125

<!-- p.136 -->
Chapter 5. Asking Statistical Questions
observed an effect of d = 0.04 [−0.07, 0.15] in a sample of 2141 participants (Hagger et al.,
2016). These studies suggest that sometimes the nil null hypothesis is a plausible model
to test against, and that even with sample sizes much larger than are typically collected in
psychological research, the nil null is surprisingly difficult to reject.
Other multi-lab studies provide indications of tiny true effects, which could be due to the
crud factor. Colling et al. (2020) observed congruency effects in the attentional SNARC
effect for four inter-stimulus interval conditions (250, 500, 750, and 1000 ms) of -0.05
ms [-0.82l; 0.71], 1.06 ms [0.34; 1.78], 0.19 ms [-0.53; 0.90], and 0.18 ms [-0.51; 0.88]
with a sample size of 1105 participants. For the statistically significant effect in the 500
ms ISI condition (which might be crud) they conclude: “we view a difference of about 1
ms, even if “real,” as too small for any neurally or psychologically plausible mechanism—
particularly one constrained to operate only within a narrow time window of 500 ms after
the stimulus.” McCarthy et al. (2018) observed a difference of 0.08 [0.004; 0.16] in how
hostile ambiguous behavior in a vignette was rated after a priming task where more or less
words were related to hostility, and conclude “Our results suggest that the procedures we
used in this replication study are unlikely to produce an assimilative priming effect that
researchers could practically and routinely detect.” In these instances, the null-hypothesis
can be rejected, but the observed effect size is deemed too small to matter. As discussed in
the chapter on equivalence testing and interval hypotheses, the solution to this problem is
to specify a smallest effect size of interest.
5.12 Dealing with Inconsistencies in Science
We might prefer clear answers from scientific research, but in practice we are often presented
with inconsistent results in a scientific literature. What should we do when ‘even scientists
can’t agree’?
According to Karl Popper the ability of scientists to reach consensus about basic statements
is key criteria of science:
If some day it should no longer be possible for scientific observers to reach
agreement about basic statements this would amount to a failure of
language as a means of universal communication. It would amount to a
new ‘Babel of Tongues’: scientific discovery would be reduced to absurdity.
In this new Babel, the soaring edifice of science would soon lie in ruins.
Other philosophers of science, such as Thomas Kuhn, viewed different paradigms in science
as incommensurable. Because research Kuhn believed paradigms change dramatically over
time (which he calls scientific revolutions) advocates of competing theories can not directly
126
