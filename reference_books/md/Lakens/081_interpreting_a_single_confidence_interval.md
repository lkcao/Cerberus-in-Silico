# Confidence Intervals > Interpreting a single confidence interval

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 179-180. Cite as [Lakens/081_interpreting_a_single_confidence_interval.md p.N].

<!-- p.179 -->
7.3. Interpreting a single confidence interval
the visualization shows 95% confidence intervals. Most of the lines are green (which means
the confidence interval overlaps with the dashed line indicating the true population value),
but some are red (indicating they do not capture the true population value). In the long
run, 95% of the horizontal bars will be green, and 5% will be red.
An interactive version of this simulation is available in the online edition of this textbook.
We can now see what is meant by the sentence “Confidence intervals are a statement about
the percentage of confidence intervals that contain the true parameter value“. In the long
run, for 95% of the samples, the orange dashed line (the population parameter) is contained
within the 95% confidence interval around the sample mean, and in 5% of the confidence
intervals this is not true. As we will see when we turn to the formula for confidence intervals,
the width of a confidence interval depends on the sample size and the standard deviation.
The larger the sample size, the smaller the confidence intervals. In the interactive simulation
below we see how the confidence interval around the mean becomes more narrow as the
sample size increases. Furthermore, as the sample size increases, the estimate gets closer and
closer to the true population estimate (a mean of 1 by default in the interactive simulation.
At any single sample size (for example N = 250) we see that in the long run 95% of the
observed means would have a 95% confidence interval that contains the true population
parameter, but that approximately 5% of the means are more extreme and do not have a
confidence interval that contains the population parameter of 1. To explore the long run
behavior, set the speed to 1 and reduce the max sample size (N) to for example 100.
An interactive version of this simulation is available in the online edition of this textbook.
7.3 Interpreting a single confidence interval
Whenever we compute or encounter a single confidence interval it is important to realize
that someone else performing exactly the same experiment would, purely due to random
variation, have observed a different confidence interval, effect size, and p-value. Because of
this random variation a single confidence interval is difficult to interpret. Misinterpretations
are common. For example, Cumming (2014) writes “We can be 95% confident that our
interval includes 𝜇and can think of the lower and upper limits as likely lower and upper
bounds for 𝜇.” Both these statements are incorrect (Richard D. Morey et al., 2016). It is
incorrect to claim we can be 95% confident that our interval includes the true population
mean, because if we study whether our friend can predict whether a coin comes up heads
or tails in 100 flips, and they correctly predict the coin flip in 61 out of 100 flips with a
95% confidence interval from 0.507 to 0.706, it is perfectly reasonable to use some Bayesian
reasoning and assume (with more than the remaining 5% confidence) it was just a fluke, and
the true success rate when guessing the outcome of coin flips is 50%. It is also incorrect to
believe the lower and upper limits are likely lower and upper bounds for 𝜇, as anyone else
performing the same experiment would have observed a different confidence interval, with
a different upper and lower bound, when analyzing a single sample drawn from the same
169

<!-- p.180 -->
Chapter 7. Confidence Intervals
population. If a lot of data has been collected (say thousands of observations) this problem
practically disappears, because the remaining uncertainty is too small to matter.
One useful way to think of a confidence interval is as an indication of the resolution with
which an effect is estimated. If the resolution is low, it is difficult to get a clear picture, but
if the resolution is extremely high, the picture is clear enough for all practical use cases. If
we have estimated an effect in a very narrow range, say a M = 0.52, 95% CI [0.49; 0.55],
and we feel warranted to assume that no one cares about differences less than 0.05 on
the measure, a confidence interval communicates that the data have been estimated with
sufficient precision. Similarly, if the sample size is small, and the confidence is very wide,
say a M = 0.52, 95% CI [0.09; 0.95], and we feel warranted to assume that differences
of almost 1 on the measure matter for situations in which the estimate would be used,
the confidence interval communicates that the effect size estimate is not precise enough.
This evaluation of the resolution of the estimate can be useful, and is missing if only a
p-value or effect size are reported. For this reason, it is recommended to report confidence
intervals around estimates. Confidence intervals are often reported within brackets, but an
interesting alternative (especially for tables) is to use subscripts: 0.090.520.95 (Louis & Zeger,
2009).
It is tempting to use a Bayesian interpretation of a single confidence interval, where one
would say “I believe there is a 95% probability that this interval contains the true population
parameter”. A Bayesian interpretation has lost frequentist error control which means that
depending on the prior this belief might be misguided in much more than 5% of the studies.
This is not something a Bayesian worries about, as the focus of their inferences is not on
limiting errors in the long run, but on quantifying beliefs. A frequentist can not make
probability claims for single observations. After the data has been collected, a frequentist can
only state that the current confidence interval either contains the true population parameter,
or it does not. In the long run, 𝛼% of the confidence intervals will not include the true
population parameter, and this single confidence interval could be one of these flukes. Even
though a frequentist and Bayesian confidence interval can be identical under certain priors
(Albers et al., 2018), the different definitions of probability lead to different interpretations
of a single confidence interval. A frequentist can easily interpret a confidence procedure, but
it is not so easy to interpret a single confidence interval (Richard D. Morey et al., 2016).
This should not surprise us, because it is difficult to interpret any single study (which is
why we need to perform replication studies). When confidence intervals are interpreted as a
long-run procedure, they are directly related to p-values.
7.4 The relation between confidence intervals and p-values
There is a direct relationship between the CI around an effect size and statistical significance
of a null-hypothesis significance test. For example, if an effect is statistically significant (p
< 0.05) in a two-sided independent t-test with an alpha of .05, the 95% CI for the mean
difference between the two groups will not include zero. Confidence intervals are sometimes
170
