# Confidence Intervals > Population vs. Sample

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 177-178. Cite as [Lakens/079_population_vs_sample.md p.N].

<!-- p.177 -->
7
Confidence Intervals
When we report point estimates, we should acknowledge and quantify the uncertainty in
these estimates. Confidence intervals provide a way to quantify the precision of an estimate.
By reporting an estimate with a confidence interval, results are reported within a range of
values that contain the true value of the parameter with a desired percentage. For example,
when we report an effect size estimate with a 95% confidence interval, the expectation is
that the interval is wide enough such that 95% of the time the range of values around the
estimate contains the true parameter value (if all test assumptions are met).
7.1 Population vs. Sample
In statistics, we differentiate between the population and the sample. The population is
everyone you are interested in, such as all people in the world, elderly who are depressed, or
people who buy innovative products. Your sample is everyone you were able to measure
from the population you are interested in. We similarly distinguish between a parameter and
a statistic. A parameter is a characteristic of the population, while a statistic is a characteristic
of a sample. Sometimes, you have data about your entire population. For example, we have
measured the height of all the people who have ever walked on the moon. We can calculate
the average height of these twelve individuals, and so we know the true parameter. We do
not need inferential statistics. However, we do not know the average height of all people
who have ever walked on the earth. Therefore, we need to estimate this parameter, using a
statistic based on a sample. Although it is rare that a study includes the entire population, it
is not impossible, as illustrated in Figure 7.1.
167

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
