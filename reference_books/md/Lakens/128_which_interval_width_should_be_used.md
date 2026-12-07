# Equivalence Testing and Interval Hypotheses > Which interval width should be used?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 270-271. Cite as [Lakens/128_which_interval_width_should_be_used.md p.N].

<!-- p.270 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
The 90% HDI ranges from -0.06 to 0.39, with an estimated mean based on the prior and
the data of 0.164. The HDI falls completely between the upper and the lower bound
of the equivalence range, and therefore values more extreme than -0.5 or 0.5 are deemed
implausible. The 95% CI ranges from -0.07 to 0.36 with an observed mean difference of
0.15. We see that the numbers are not identical, because in Bayesian estimation the observed
values are combined with a prior, and the mean estimate is not purely based on the data. But
the results are very similar, and will in most cases lead to similar inferences. The BEST R
package also enables researchers to perform simulation based power analyses, which take a
long time but, when using a broad prior, yield a result that is basically identical to the sample
size from a power analysis for an equivalence test. The biggest benefit of ROPE over TOST
is that it allows you to incorporate prior information. If you have reliable prior information,
ROPE can use this information, which is especially useful if you don’t have a lot of data. If
you use informed priors, check the robustness of the posterior against reasonable changes
in the prior in sensitivity analyses.
9.6 Which interval width should be used?
Because the TOST procedure is based on two one-sided tests, a 90% confidence interval
is used when the one-sided tests are performed at an alpha level of 5%. Because both the
test against the upper bound and the test against the lower bound needs to be statistically
260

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
