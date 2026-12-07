# Using p-values to test a hypothesis > Correctly reporting and interpreting p-values

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 22-24. Cite as [Lakens/008_correctly_reporting_and_interpreting_p_values.md p.N].

<!-- p.22 -->
Chapter 1. Using p-values to test a hypothesis
a p-value cannot directly be interpreted as a measure of evidence, without taking the power
of the test into account. Although a strict application of the Neyman-Pearson approach
does not require it, researchers might desire to prevent situations where a frequentist rejects
the null hypothesis based on p < 0.05, when the evidence in the test favors the null hypothesis
over the alternative hypothesis. This can be achieved by lowering the alpha level as a function
of the sample size (Good, 1992; Leamer, 1978; Maier & Lakens, 2022), as explained in the
chapter on error control.
p−value distribution for d = 0, 50% power, and 99% powe
p−value
Density
0.00
0.15
0.30
0.45
0.60
0.75
0.90
Figure 1.2: P-value distribution for 0 (grey horizontal line, 50 percent power (black solid
curve), and 99 percent power (black dotted curve, where p-values just below
0.05 are more likely when 𝐻0 is true than when 𝐻1 is true).
1.6 Correctly reporting and interpreting p-values
Although from a strict Neyman-Pearson perspective it is sufficient to report that p < 𝛼or that
p > 𝛼, researchers should always report exact p-values. This facilitates the re-use of results
for secondary analyses (Appelbaum et al., 2018), and allows other researchers to compare
the p-value to an alpha level they would have preferred to use (Lehmann & Romano, 2005).
Because claims are made using a methodological procedure with known maximum error
rates, a p-value never allows you to state anything with certainty. Even if we set the alpha
level to 0.000001, any single claim can be an error, Fisher (1935) reminds us, ‘for the “one
chance in a million” will undoubtedly occur, with no less and no more than its appropriate
frequency, however surprised we may be that it should occur to us”. This is the reason that
12

<!-- p.23 -->
1.6. Correctly reporting and interpreting p-values
replication studies are important in science. Any single finding could be a fluke, but this
probability quickly becomes very small if several replication studies observe the same finding.
This uncertainty is sometimes not reflected in academic writing, where researchers can be
seen using words as ’prove’, ‘show’, or ‘it is known’. A slightly longer but more accurate
statement after a statistically significant null hypothesis test would read:
We claim there is a non-zero effect, while acknowledging that if scientists
make claims using this methodological procedure, they will be misled,
in the long run, at most alpha % of the time, which we deem acceptable.
We will, for the foreseeable future, and until new data or information
emerges that proves us wrong, assume this claim is correct.
After a statistically non-significant null hypothesis test one could write:
We can not claim there is a non-zero effect, while acknowledging
that if scientists refrain from making claims using this methodolog-
ical procedure, they will be misled, in the long run, at most beta %
of the time, which we deem acceptable.
Note that after a non-significant null hypothesis test we can not claim the absence of an
effect, which is why it is advisable to always also perform an equivalence test. If you have
performed a minimum effect test, replace ‘non-zero’ in the sentences above with minimum
effect that you test against.
Remember that in a Neyman-Pearson framework researchers make claims, but do not
necessarily believe in the truth of these claims. For example, the OPERA collaboration
reported in 2011 that they had observed data that seemed to suggest neutrinos traveled
faster than the speed of light. This claim was made with a 0.2-in-a-million Type 1 error
rate, assuming the error was purely due to random noise. However, none of the researchers
actually believed this claim was true, because it is theoretically impossible for neutrinos to
move faster than the speed of light. Indeed, it was later confirmed that equipment failures
were the cause of the anomalous data: a fiber optic cable had been attached improperly, and
a clock oscillator was ticking too fast. Nevertheless, the claim was made with the explicit
invitation to the scientific community to provide new data or information that would prove
this claim wrong.
When researchers “accept” or “reject” a hypothesis in a Neyman-Pearson approach to statis-
tical inferences, they do not communicate any belief or conclusion about the substantive
hypothesis. Instead, they utter a Popperian basic statement based on a prespecified decision
rule that the observed data reflect a certain state of the world. Basic statements describe an
13

<!-- p.24 -->
Chapter 1. Using p-values to test a hypothesis
observation that has been made (e.g., “I have observed a black swan”) or an event that has
occurred (e.g., “students performed better at the exam when they spread out their revision
over multiple days, than when they revised everything in one day”).
The claim is about the data we have observed, but not about the theory we used to make our
predictions, which requires a theoretical inference. Data never ‘proves’ a theory is true or
false. A basic statement can corroborate a prediction derived from a theory, or not. If many
predictions deduced from a theory are corroborated, we can become increasingly convinced
that the theory is close to the truth. This ‘truth-likeness’ of theories is called verisimilitude
(Niiniluoto, 1998; Popper, 2002). A shorter statement when a hypothesis test is presented
would therefore read ‘p = .xx, which corroborates our prediction, at an alpha level of y%’,
or ‘p = .xx, which does not corroborate our prediction, at a statistical power of y% for our
effect size of interest’. Often, the alpha level or the statistical power is only mentioned in the
experimental design section of an article, but repeating them in the results section might
remind readers of the error rates associated with your claims.
Even when we have made correct claims, the underlying theory can be false. Popper (2002)
reminds us that “The empirical basis of objective science has thus nothing ‘absolute’ about
it”. He argues that science is not built on a solid bedrock, but on piles driven in a swamp,
and notes that “We simply stop when we are satisfied that the piles are firm enough to carry
the structure, at least for the time being.” As Hacking (1965) writes: “Rejection is not
refutation. Plenty of rejections must be only tentative.” So when we reject the null model,
we do so tentatively, aware of the fact we might have done so in error, without necessarily
believing the null model is false, and without believing the theory we have used to make
predictions is true. For Neyman (1957) inferential behavior is an “act of will to behave in the
future (perhaps until new experiments are performed) in a particular manner, conforming
with the outcome of the experiment.” All knowledge in science is provisional.
Some statisticians recommend interpreting p-values as measures of evidence. For example,
Bland (2015) teaches that p-values can be interpreted as a “rough and ready” guide for the
strength of evidence, and that p > 0.1 indicates ‘little or no evidence’, .05 < p < 0.1 indicates
‘weak evidence’, 0.01 < p < 0.05 indicates ‘evidence’, p < 0.001 is ‘very strong evidence’. This
is incorrect (Johansson, 2011; Lakens, 2022b), as is clear from the previous discussions of
Lindley’s paradox and uniform p-value distributions. Researchers who claim p values are
measures of evidence typically do not define the concept of evidence. In this textbook I
follow the mathematical theory of evidence as developed by Shafer (1976, p. 144), who
writes “An adequate summary of the impact of the evidence on a particular proposition 𝐴
must include at least two items of information: a report on how well 𝐴is supported and a
report on how well its negation 𝐴is supported.” According to Shafer, evidence is quantified
through support functions, and when assessing statistical evidence, support is quantified by
the likelihood function. If you want to quantify evidence, see the chapters on likelihoods or
Bayesian statistics.
14
