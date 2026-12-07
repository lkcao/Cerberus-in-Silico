# Confidence Intervals > What is a Confidence Interval?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 178-179. Cite as [Lakens/080_what_is_a_confidence_interval.md p.N].

<!-- p.178 -->
Chapter 7. Confidence Intervals
Figure 7.1: Example of a registry-based study in which the entire population was included
in the study. From https://doi.org/10.1093/ije/dyab066
When the entire population is measured there is no need to perform a hypothesis test. After
all, there is no population to generalize to (although it is possible to argue we are still making
an inference, even when the entire population is observed, because we have observed a
metaphorical population from one of many possible worlds, see D. Spiegelhalter (2019)).
When data from the entire population has been collected, the population effect size is known
and there is no confidence interval to compute. If the total population size is known, but
not measured completely, then the confidence interval width should shrink to zero the closer
a study gets to measuring the entire population. This is known as the finite population
correction factor for the variance of the estimator (Kish, 1965). The standard error of a
sample mean is 𝜎/√𝑛, which for finite populations is multiplied by the finite population
correction factor:
𝐹𝑃𝐶=
√
(𝑁−𝑛)
(𝑁−1)
where N is the size of the population, and n is the size of the sample. When N is much
larger than n, the correction factor will be close to 1 (and therefore this correction is typically
ignored when populations are very large, even when populations are finite), and will not have
a noticeable effect on the variance. When the total population is measured the correction
factor is 0, such that the variance becomes 0 as well. For example, when the total population
consists of 100 top athletes, and data is collected from a sample of 35 athletes, the finite
population correction is √(100 −35)/(100 −1) = 0.81. The superb R package can compute
population corrected confidence intervals (Cousineau & Chiasson, 2019).
7.2 What is a Confidence Interval?
Confidence intervals are a statement about the percentage of confidence intervals that
contain the true parameter value. This behavior of confidence intervals is visualized in the
interactive simulation below. We see dots that represent means from a sample, and that
fall around a dashed vertical line, which represents the true value of the parameter in the
population (μ = 0). Due to variation in the sample, the estimates do not all fall on the
dashed line. The horizontal lines around the dots are the confidence intervals. By default,
168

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
