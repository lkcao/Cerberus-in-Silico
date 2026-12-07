# Likelihoods > Likelihoods for t-tests

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 91-92. Cite as [Lakens/034_likelihoods_for_t_tests.md p.N].

<!-- p.91 -->
3.3. Likelihoods for t-tests
In sets of studies, the likelihood ratio in favor of 𝐻1 versus 𝐻0 after observing a mix of
significant and nonsignificant findings can become surprisingly large. Even though the
evidence appears to be mixed, there is actually strong evidence in favor of a true effect.
For example, when a researcher performs six studies with 80% power and a 5% alpha level
and finds three significant outcomes and three nonsignificant outcomes, the cumulative
likelihood ratio is convincingly large at 38-to-1 in favor of 𝐻1 to consider the set of studies
strong evidence for a true effect. Intuitively, researchers might not feel convinced by a set of
studies where three out of six results were statistically significant. But if we do the math, we
see that such a set of studies can be very strong evidence in favor of a true effect. A better
understanding of these probabilities might be an important step in mitigating the negative
effects of publication bias.
Hopefully, researchers will become more inclined to submit nonsignificant findings for
publication when they have a better understanding of the evidential value in lines of research
with mixed results. Publishing all studies that were performed in any given line will reduce
publication bias, and increase the informational value of the data in the scientific literature.
Expecting all studies in lines of research to be statistically significant is not reasonable,
and it is important that researchers develop more realistic expectations if they are to draw
meaningful inferences from lines of research. We don’t have a very good feeling for what real
patterns of studies look like, because we are continuously exposed to a scientific literature
that does not reflect reality. Almost all multiple study papers in the scientific literature
present only statistically significant results, even though this is unlikely given the power
of these studies, and the probability that we would only study correct predictions (Scheel,
Schijen, et al., 2021). Educating researchers about binomial probabilities and likelihood
ratios is a straightforward way to develop more realistic expectations about what research
lines that contain evidential value in favor of 𝐻1 actually look like.
3.3 Likelihoods for t-tests
So far we have computed likelihoods for binomial probabilities, but likelihoods can be
computed for any statistical model (Glover & Dixon, 2004; Pawitan, 2001). For example, we
can compute the relative likelihood of observing a particular t-value under the null and an
alternative hypothesis as illustrated in Figure 3.8. Of course, the observed data is most likely
if we assume that the observed effect equals the true effect, but examining the likelihood
reveals that there are many alternative hypotheses that are relatively more likely than the
null hypothesis. This also holds when observing non-significant results, which can be more
likely under an alternative hypothesis of interest, than under the null hypothesis. This is
one of the reasons why it is incorrect to say that there is no effect when p > 𝛼(see p-value
misconception 1).
81

<!-- p.92 -->
Chapter 3. Likelihoods
−2
0
2
4
6
0.0
0.2
0.4
0.6
t−value
Density
Observed t =  2.1
Figure 3.8: Likelihood ratio for observed t-value under 𝐻0 and 𝐻1.
3.4 Test Yourself
3.4.1 Questions about likelihoods
Q1: Let’s assume that you flip what you believe to be a fair coin. What is the binomial
probability of observing 8 heads out of 10 coin flips, when p = 0.5? (You can use the
functions in the chapter, or compute it by hand).
• (A) 0.044
•
(B) 0.05
• (C) 0.5
• (D) 0.8
Q2: The likelihood curve rises and falls, except in the extreme cases where 0 heads or only
heads are observed. Copy the code below (remember that you can click the ‘clipboard’ icon
on the top right of the code section to copy all the code to your clipboard), and plot the
likelihood curves for 0 heads (x <- 0) out of 10 flips (n <- 10) by running the script. What
does the likelihood curve look like?
82
