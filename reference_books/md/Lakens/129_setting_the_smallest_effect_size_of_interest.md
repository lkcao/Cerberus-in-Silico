# Equivalence Testing and Interval Hypotheses > Setting the Smallest Effect Size of Interest

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 271-272. Cite as [Lakens/129_setting_the_smallest_effect_size_of_interest.md p.N].

<!-- p.271 -->
9.7. Setting the Smallest Effect Size of Interest
significant to declare equivalence (which as explained in the chapter on error control is
an intersection-union approach to multiple testing) it is not necessary to correct for the
fact that two tests are performed. If the alpha level is adjusted for multiple comparisons,
or if the alpha level is justified instead of relying on the default 5% level (or both), the
corresponding confidence interval should be used, where CI = 100 - (2 * 𝛼). Thus, the width
of the confidence interval is directly related to the choice for the alpha level, as we are making
decisions to reject the smallest effect size of interest, or not, based on whether the confidence
interval excluded the effect that is tested against.
When using a Highest Density Interval from a Bayesian perspective, such as the ROPE
procedure, the choice for a width of a confidence interval does not follow logically from
a desired error rate, or any other principle. Kruschke (2014) writes: “How should we
define ‘reasonably credible’? One way is by saying that any points within the 95% HDI
are reasonably credible.” McElreath (2016) has recommended the use of 67%, 89%, and
97%, because “No reason. They are prime numbers, which makes them easy to remember.”.
Both these suggestions lack a solid justification. As Gosset (or Student), observed (1904):
Results are only valuable when the amount by which they probably differ
from the truth is so small as to be insignificant for the purposes of the
experiment. What the odds selected should be depends-
1. On the degree of accuracy which the nature of the experiment allows,
and
2. On the importance of the issues at stake.
There are only two principled solutions. First, if a highest density interval width is used to
make claims, these claims will be made with certain error rates, and researchers should quan-
tify the risk of erroneous claims by computing frequentist error rates. This would make the
ROPE procedure a Bayesian/Frequentist compromise procedure, where the computation
of a posterior distribution allows for Bayesian interpretations of which parameters values
are believed to be most probable, while decisions based on whether or not the HDI falls
within an equivalence range have a formally controlled error rate. Note that when using
an informative prior, an HDI does not match a CI, and the error rate when using an HDI
can only be derived through simulations. The second solution is to not make any claims,
present the full posterior distribution, and let readers draw their own conclusions.
9.7 Setting the Smallest Effect Size of Interest
To perform an equivalence test we need to specify which observed values are too small to
be meaningful. We can never say that an effect is exactly zero, but we can examine whether
observed effects are too small to be theoretically or practically interesting. This requires
261

<!-- p.272 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
that we specify the smallest effect size of interest (SESOI). The same concept goes by
many names, such as a minimal important difference, or clinically significant difference
(King, 2011). Take a moment to think about what the smallest effect size is that you would
still consider theoretically or practically meaningful for the next study you are designing.
It might be difficult to determine what the smallest effect size is that you would consider
interesting, and the question what the smallest effect size of interest is might be something
you have never really thought about to begin with. However, determining your smallest
effect size of interest has important practical benefits. First, if researchers in a field are able to
specify which effects would be too small to matter, it becomes very straightforward to power
a study for the effects that are meaningful. The second benefit of specifying the smallest
effect size of interest is that it makes your study falsifiable. Having your predictions falsified
by someone else might not feel that great for you personally, but it is quite useful for science
as a whole (Popper, 2002). After all, if there is no way a prediction can be wrong, why would
anyone be impressed if the prediction is right?
To start thinking about which effect sizes matter, ask yourself whether any effect in the
predicted direction is actually support for the alternative hypothesis. For example, would
an effect size of a Cohen’s d of 10 be support for your hypothesis? In psychology, it should
be rare that a theory predicts such a huge effect, and if you observed a d = 10, you would
probably check for either a computation error, or a confound in the study. On the other
end of the scale, would an effect of d = 0.001 be in line with the theoretically proposed
mechanism? Such an effect is incredibly small, and is well below what an individual would
notice, as it would fall below the just noticeable difference given perceptual and cognitive
limitations. Therefore, a d = 0.001 would in most cases lead researchers to conclude “Well,
this is really too small to be something that my theory has predicted, and such a small effect
is practically equivalent to the absence of an effect.” However, when we make a directional
prediction, we say that these types of effects are all part of our alternative hypothesis. Even
though many researchers would agree such tiny effects are too small to matter, they still
officially support for our alternative hypothesis if we have a directional prediction with a nil
null hypothesis. Furthermore, researchers rarely have the resources to statistically reject the
presence of effects this small, so the claim that such effects would still support a theoretical
prediction makes the theory practically unfalsifiable: A researcher could simply respond
to any replication study showing a non-significant small effect (e.g., d = 0.05) by saying:
“That does not falsify my prediction. I suppose the effect is just a bit smaller than d = 0.05”,
without ever having to admit the prediction is falsified. This is problematic, because if we do
not have a process of replication and falsification, a scientific discipline risks a slide towards
the unfalsifiable (C. J. Ferguson & Heene, 2012). So whenever possible, when you design
an experiment or you have a theory and a theoretical prediction, carefully think about, and
clearly state, what the smallest effect size of interest is.
262
