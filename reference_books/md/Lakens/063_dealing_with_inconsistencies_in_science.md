# Asking Statistical Questions > Dealing with Inconsistencies in Science

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 136-141. Cite as [Lakens/063_dealing_with_inconsistencies_in_science.md p.N].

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

<!-- p.137 -->
5.12. Dealing with Inconsistencies in Science
compare and discuss their theories (Kuhn, 1962). Kuhn acknowledges that scientists do
reach consensus within a particular research tradition (which he calls ‘normal science’):
Men whose research is based on shared paradigms are committed to the
same rules and standards for scientific practice. That commitment and
the apparent consensus it produces are prerequisites for normal science,
i.e., for the genesis and continuation of a particular research tradition.
Harry Laudan aims to resolve these different views on whether scientists can or can not
reach consensus by distinguishing disagreements on three levels (Laudan, 1986). The
first level involves claims about theoretical or observable entities, where scientists can have
factual disagreements or factual consensus. These can be resolved by methodological rules.
However, scientists can also have disagreements about which methods or procedures should
be used. These disagreements on the methodological level can only be resolve by discussing
the aims of science, as the methods we use should be optimal techniques to achieve our aims
in science. Laudan calls this the axiological level. According to Laudan, there is a mutual
justification process between these three levels, and even though there are different aims,
methods, and theories, scientists need to be able to justify how their approach is coherent.
127

<!-- p.138 -->
Chapter 5. Asking Statistical Questions
Figure 5.7: The interrelationship between the methdological level, theories that explain
factual observation, and the aims of science according to Laudan’s reticulated
model of scientific rationality.
Factual inconsistencies can emerge in different ways. First, the support for a specific scientific
claim can be mixed, in that some studies show statistically significant results (p < .05), while
other studies do not (p > 0.05). We have seen that mixed results are expected in sets of studies.
It is possible (and sometimes likely) that the statistical power of studies is low. If 60% of
studies yield p < .05 and 40% of studies yield p > .05 this might seem inconsistent, but in
reality the pattern of results would be perfectly consistent with the expected long run Type
2 error rates in a set of studies with low statistical power. We will see later that combining all
studies in a meta-analysis can yield more clarity when individual studies have low statistical
power.
As Popper (2002) writes: “a few stray basic statements contradicting a theory will hardly
induce us to reject it as falsified. We shall take it as falsified only if we discover a reproducible
effect which refutes the theory.” Remember that any claim of rejecting or accepting a
hypothesis is done with a certain error rate, and that close replication studies are the only
way to distinguish erroneous from correct dichotomous claims in statistical hypothesis tests.
If the null hypothesis is true, the alpha level determines how many false positive results will
128

<!-- p.139 -->
5.12. Dealing with Inconsistencies in Science
be observed. Again, these errors should occur as often as the Type 1 error rate a study was
designed to have. In a two-sided test performed with an alpha level of 5%, 2.5% of all studies
will lead to a claim about an effect in the positive direction, and 2.5% of the studies will lead
to a claim about an effect in the negative direction (when in reality the null hypothesis is
true). Seeing statistically significant effects in the literature in both the positive and negative
direction might seem inconsistent, but if all these findings are Type 1 errors, they should
occur exactly as often as expected based on the chosen alpha level.
Even if there is a true effect, just because of random variation it is possible to very rarely
observe a statistically significant effect in the opposite direction, which has been called an
‘error of the third kind’ (Kaiser, 1960) or a Type S error (Altoè et al., 2020; Gelman & Carlin,
2014). Although such results are rare, you are much more likely to hear about them because
a newspaper article that reads ‘as opposed to what researchers believed for the last decades, a
new study suggests that spending less time studying might lead to better exam results’ makes
for a very attention-grabbing headline. Because there is a real risk that counter-intuitive
findings are actually just flukes, it would be good if science journalists spent more time
reporting on meta-analyses, and less time reporting on surprising novel findings.
If all research results are transparently reported, multiple studies should quickly indicate
whether we were dealing with a relatively rare Type 1 error, or a true finding. However,
as we will see in the chapter on bias not all research findings are shared. As explained in
the section on the positive predictive value this can lead to a literature where many Type
1 errors are published, which makes it difficult to determine if there is a true effect or not.
The combination of random variation and bias in the scientific literature can make it easy
to find a single study that can be used to support any viewpoint or argument. To prevent
confirmation bias, you should actively search for studies that contradict the point you want
to make, and evaluate the evidence across multiple studies. If this larger literature shows
inconsistencies, bias detection tests might provide a first indication that the cause of the
inconsistency is a biased literature. To resolve inconsistencies due to bias in the literature
new studies should be performed - preferably Registered Reports that have a preregistered
statistical analysis plan and are published regardless of whether results are significant or
not.
A second type of inconsistency occurs when two conflicting claims have been supported by
an unbiased literature. In this case, different researchers might argue that one or the other
claim is true, but it is most likely that both are false, as both are only true under specific
conditions. One might argue that in some research fields, like psychology, there are always
some conditions under which a claim is true, and some conditions under which the same
claim is false. Indeed, if one wanted to summarize all knowledge generated by psychologists
in two words, it would be “it depends”. McGuire (2004) refers to this as ‘perspectivism’, and
proposed it as a fruitful approach when theorizing: “all hypotheses, even pairs of contraries,
are true (at least from some perspective).” Thinking in advance about when a prediction
might hold and when not is a good approach to theorize about boundary conditions and
other types of moderators. If two conflicting claims have received reliable support, the
presence of a moderator means that a statistical relationship between two variables depends
129

<!-- p.140 -->
Chapter 5. Asking Statistical Questions
on a third variable. In Figure 5.8 we see that the effect of X and Y depends on the level of Z (Z
impacts the relationship between X and Y). For example, an effect of winning the lottery on
how happy you are depends on whether your friends and family are happy for you (let’s call
this condition Z = 0), or whether arguments about money ruin your personal relationships
(Z = 1). The effect (indicated as a and b) might be positive in one condition of Z, and absent
or even negative in another condition of Z. As there are many possible moderators, and
studying moderation effects typically requires more resources than studying main effects,
it is possible there is relatively little empirical research that examines moderators, in which
case inconsistencies remain unresolved.
Figure 5.8: Path model of a moderation effect where the effect of X on Y depends on Z,
where the effect sizes a and b differ from each other depending on the level of Z.
Some researchers strongly believe failures to replicate published findings can be explained
by the presence of hitherto unidentified, or ‘hidden’, moderators (Stroebe & Strack, 2014).
There has been at least one example of researchers who were able to provide modest support
for the idea that a previous failure to replicate a finding was due to how personally relevant
a message in the study was (Luttrell et al., 2017). It is difficult to reliably identify moderator
variables that explain failures to replicate published findings, but easy to raise them as an
explanation when replication studies do not observe the same effect as the original study.
Especially in the social sciences it is easy to point to moderators that are practically impossible
to test, such as the fact that society has changed over time, or that effects that work in
130

<!-- p.141 -->
5.13. Verisimilitude and Progress in Science
one culture might not replicate in different cultures. This is an age-old problem, already
identified by Galileo in The Assayer, one of the first books on the scientific method. In this
book, Galileo discusses the claim that Babylonians cooked eggs by whirling them in a sling,
which is impossible to replicate, and writes:
‘If we do not achieve an effect which others formerly achieved, it must be
that we lack something in our operation which was the cause of this effect
succeeding, and if we lack one thing only, then this alone can be the true
cause. Now we do not lack eggs, or slings, or sturdy fellows to whirl them,
and still they do not cook, but rather cool down faster if hot. And since
we lack nothing except being Babylonians, then being Babylonian is the
cause of the egg hardening.’
Resolving inconsistencies in science is an effortful process that can be facilitated by engaging
in an adversarial collaboration, where two teams join forces to resolve inconsistencies
(Mellers et al., 2001). It requires first establishing a reliable empirical basis by reducing the
probability of Type 1 and Type 2 errors and bias, and then systematically testing hypotheses
that are proposed to explain inconsistencies (Uygun Tunç & Tunç, 2022).
5.13 Verisimilitude and Progress in Science
It makes a fellow cheery To be cooking up a theory; And it needn’t make
him blue That it’s not exactly true If at least it’s getting neary. Verisimil-
itude — Meehl, 11/7/1988
Does science offer a way to learn what is true about our world? According to the perspective
in philosophy of science known as scientific realism, the answer is ‘yes’. Scientific realism
is the idea that successful scientific theories that have made novel predictions give us a
good reason to believe these theories make statements about the world that are at least
partially true. Known as the no miracle argument, only realism can explain the success of
science, which consists of repeatedly making successful predictions (Duhem, 1954), without
requiring us to believe in miracles.
Not everyone thinks that it matters whether scientific theories make true statements about
the world, as scientific realists do. Laudan (1981) argues against scientific realism based on a
pessimistic meta-induction: If theories that were deemed successful in the past turn out to be
false, then we can reasonably expect all our current successful theories to be false as well. Van
Fraassen (1980) believes it is sufficient for a theory to be ‘empirically adequate’, and make
131
