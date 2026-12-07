# Meta-analysis > Random Variation

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 331-336. Cite as [Lakens/152_random_variation.md p.N].

<!-- p.331 -->
11
Meta-analysis
Every single study is just a data-point in a future meta-analysis. If you draw small samples
from a population, the mean and standard deviation in the sample can differ considerably
from the mean and standard deviation in the population. There is great variability in small
samples. Parameter estimates from small samples are very imprecise, and therefore the 95%
confidence intervals around effect sizes are very wide. Indeed, this led Cohen (1994) to
write “I suspect that the main reason confidence intervals are not reported is that they are
so embarrassingly large!” If we want a more precise estimate of our parameter of interest,
such as the mean difference or correlation in the population, we need either run extremely
large single studies, or alternatively, combine data from several studies by performing a meta-
analysis. The most common approach to combine studies is to perform a meta-analysis of
effect size estimates.
You can perform a meta-analysis for a set of studies in a single article you plan to publish
(often called an internal meta-analysis), or you can search the literature for multiple studies
reported in as many different articles as possible, and perform a meta-analysis on all studies
others have published. An excellent introduction to meta-analyses is provided in the book by
Borenstein (2009). There is commercial software you can use to perform meta-analyses, but
I highly recommend against using such software. Almost all commercial software packages
lack transparency, and do not allow you to share your analysis code and data with other
researchers. In this chapter, we will be using R to perform a meta-analysis of effect sizes,
using the metafor package by Viechtbauer (2010). An important benefit of using metafor
is that your meta-analysis can be made completely reproducible. If you plan to perform a
narrative review, it is relatively little additional effort to also code the effect sizes and sample
size, and perform an effect size meta-analysis, and to code the statistical tests and p-values, to
perform a p-curve or z-curve analysis (which will be discussed in the next chapter on bias
detection).
321

<!-- p.332 -->
Chapter 11. Meta-analysis
11.1 Random Variation
People find it difficult to think about random variation. Our mind is more strongly geared
towards recognizing patterns than randomness. In this section, the goal is to learn what
random variation looks like, and how the number of observations collected determines the
amount of variation.
Intelligence tests have been designed such that the mean Intelligence Quotient of the entire
population of adults is 100, with a standard deviation of 15. This will not be true for every
sample we draw from the population. Let’s get a feel for what the IQ scores from a sample
look like. Which IQ scores will people in our sample have?
We will start by manually calculating the mean and standard deviation of a hypothetical
random sample of 10 individuals. Imagine their IQ scores are: 91, 87, 76, 116, 96, 105,
87, 101, 83, and 106. If we sum these 10 scores and divide them by 10, we get a sample
mean of 94.8. We can also calculate the standard deviation: subtract the mean (94.8) from
each individual score, square those differences, and sum them (giving approximately 1356).
Dividing by n −1 = 9 and taking the square root gives a standard deviation of approximately
12.3.
The interactive visualization below simultaneously draws four independent random sam-
ples from a population with mean = 100 and SD = 15. Each panel shows a histogram of
the simulated IQ scores, the red dashed curve shows the population’s theoretical normal
distribution scaled to the sample size, and the vertical dashed line marks the sample mean.
The sample mean (M) and standard deviation (SD) are shown inside each panel. Click
New samples to draw four new independent samples and observe how much the mean
and standard deviation vary.
An interactive visualization of random variation in a single sample is available in the online
version of this book.
Each of the four samples illustrates how much the mean and standard deviation can differ
from the true population values when n = 10. The histograms look quite irregular — far
from the smooth bell curve — and the observed mean and SD vary noticeably across samples.
Imagine we did not yet know what the mean IQ was in our population (where M = 100), or
the standard deviation (where SD = 15), and that we would only have access to one dataset.
Our estimate might be rather far off. This type of variation is to be expected in small samples,
given the true standard deviation. The variability in the mean is determined by the standard
deviation of the measurement. In real life, the standard deviation can be reduced by for
example using multiple and reliable measurements (which is why an IQ test has not just
one question, but many different questions). But we can also make sure our sample mean is
closer to the population mean by increasing the sample size.
Increase n to 100 in the interactive visualization and draw a few new samples. We are
slowly seeing what is known as the normal distribution (and the frequency scores start to
resemble the red dotted line illustrating the normal distribution of the population). This
322

<!-- p.333 -->
11.1. Random Variation
is the well-known bell shaped curve that represents the distribution of many variables in
scientific research (although some other types of distributions are quite common as well).
The mean and standard deviation are much closer to the true mean and standard deviation
across the four samples.
If we simulate a really large sample of 1000 observations, we will see the benefits of collecting
a large sample size in terms of accuracy of the measurement. Not every simulated study of
1000 people will yield the true mean and standard deviation, but it will happen quite often.
And note how although the distribution is very close to a normal distribution, even with
1000 people it is not perfect.
0
20
40
60
50 60 70 80 90 100 110 120 130 140 150
IQ
Count
Mean = 100 
SD = 15
Figure 11.1: 1000 random datapoints with mean = 100 and sd = 15 in the population.
So far, we have simulated only a single group of observations, but it is also informative to
examine the variation we will observe when we compare the means in two independent
groups. Assume we have a new IQ training program that will increase people’s IQ score by
6 points. People in condition 1 are in the control condition – they do not get IQ training.
People in condition 2 get IQ training. The interactive visualization below simulates this
scenario — by default with n = 10 per group, though you can increase the sample size to
explore its effect. The blue histograms show Group 1 (Control) and the red histograms
show Group 2 (Training); the dashed curves show the population distributions and the
dashed vertical lines mark the observed group means. Click New samples to observe how
the observed group means and their difference vary across samples.
An interactive visualization of random variation in two independent groups is available in
the online version of this book.
323

<!-- p.334 -->
Chapter 11. Meta-analysis
We see that there is quite some variation, up to the point that in one simulation the sample
means are in the opposite direction of the population means. Again, increasing the sample
size will mean that, in the long run, the sample means will get closer to the population
means, and that we are more accurately estimating the difference between conditions. With
250 observations in each group, a randomly simulated set of observations for the two groups
might look like Figure 11.2. Note that this difference might not look impressive. However,
the difference would pass a significance test (an independent t-test) with a very low alpha
level.
50 60 70 80 90100110120130140150
IQ
Count
Condition
1
2
Mean X = 101 (SD = 16 )
Mean Y = 107 (SD = 16 )
Figure 11.2: Simulated sample of 250 independent observations.
The variation in the estimate of the mean decreases as the sample size increases. The larger the
sample size, the more precise the estimate of the mean becomes. The standard deviation
of the sample (𝜎𝑥) of single IQ scores is 15, irrespective of the sample size, and the larger
the sample size, the more accurately we can measure the true standard deviation. But the
standard deviation of the sampling distribution of the sample mean (𝜎𝑥) decreases,
as the sample size increases, and is referred to as the standard error (SE). The estimated
standard deviation of the sample mean, or the standard error, calculated based on the
observed standard deviation of the sample (𝜎𝑥) is:
𝑆𝐸= 𝜎𝑥= 𝜎𝑥
√𝑛
Based on this formula, and assuming an observed standard deviation of the sample of 15,
the standard error of the mean is 4.74 for a sample size of 10, and 0.95 for a sample size of
324

<!-- p.335 -->
11.1. Random Variation
250. Because estimates with a lower standard error are more precise, the effect size estimates
in a meta-analysis are weighed based on the standard error, with the more precise estimates
getting more weight.
So far we have seen random variation in means, but correlations will show similar variation
as a function of the sample size. We will continue with our example of measuring IQ scores,
but now we search for fraternal (so not identical) twins, and measure their IQ. Estimates
from the literature suggest the true correlation of IQ scores between fraternal twins is around
r = 0.55. We find 30 fraternal twins, measure their IQ scores, and plot the relation between
the IQ of both individuals. In this simulation, we assume all twins have a mean IQ of 100
with a standard deviation of 15.
The correlation is calculated based on the IQ scores of one fraternal twin (x) and the IQ
scores of the other fraternal twin (y) for each pair of twins, and the total number of pairs
(N). In the numerator of the formula, the number of pairs is multiplied by the sum of the
product of x and y, and from this value the sum of x multiplied by the sum of y is subtracted.
In the denominator, the square root is taken from the number of pairs multiplied by the sum
of x squared, from which the sum of x, which is then squared, is subtracted, and multiplied
by the same calculation but now for y.
𝑟=
𝑛Σ𝑥𝑦−(Σ𝑥)(Σ𝑦)
√[𝑛Σ𝑥2 −(Σ𝑥)2][𝑛Σ𝑦2 −(Σ𝑦)2]
When we randomly simulate observations for 30 twins, the interactive visualization below
shows the result.
An interactive visualization of random variation in correlations is available in the online
version of this book.
On the x-axis, we see the IQ score of one twin, and on the y-axis we see the IQ score of the
second twin, for each pair. The black dotted diagonal line illustrates the true correlation
(0.55), while the red line shows the observed correlation (in this case, r = 0.43). The slope
of the red line is determined by the observed correlation. The blue shaded area is the 95%
confidence interval around the observed correlation coefficient. As we saw in the chapter
on confidence intervals, 95% of the time (in the long run) the blue area will contain the true
correlation (the dotted black line). As in the examples based on means, if we increase the
sample size in the interactive visualization to N = 300 we see that the confidence interval is
considerably more narrow. As a consequence, most of the time the correlation in the sample
is much closer to the true correlation in the population. As the sample size increases, the
estimate of the correlation becomes more precise, following the formula of the standard
error of a correlation:
𝑆𝐸𝑟𝑥𝑦=
1 −𝑟2
𝑥𝑦
√(𝑛−2)
325

<!-- p.336 -->
Chapter 11. Meta-analysis
Because estimates of means, standard deviations, or correlations based on small samples
have relatively large uncertainty, it is preferable to collect larger samples. However, this is
not always possible, and often the goal of a study is not to provide an accurate estimate, but
to test a hypothesis. A study often requires less observations to achieve sufficient power for
a hypothesis test, than are required to be able to accurately estimate a parameter (Maxwell
et al., 2008). Therefore, scientists often rely on meta-analyses, where data from multiple
studies are combined, to provide accurate estimates.
11.2 A single study meta-analysis
Let’s first begin with something you will hardly ever do in real life: a meta-analysis of a single
study. This is a little silly, because a simple t-test or correlation will tell you the same thing
– but it is educational to compare a t-test with a meta-analysis of a single study, before we
look at how multiple studies are combined into a meta-analysis.
A difference between an independent t-test and a meta-analysis is that a t-test is performed
on the raw data, while a meta-analysis is typically performed on the effect size(s) of individual
studies. The metafor R package contains a very useful function called escalc that can be
used to calculate effect sizes, their variances, and confidence intervals around effect size
estimates. So let’s start by calculating the effect size to enter into our meta-analysis. As
explained in the chapter on effect sizes the two main effect sizes used for meta-analyses of
continuous variables are the standardized mean difference (d) or the correlation (r), although
it is of course also possible to perform meta-analyses on dichotomous variables (we will
see an example below). The code below will calculate the standardized mean difference
(SMD) from two independent groups from means (specified by m1i and m2i), standard
deviations (sd1i and sd2i), and the number of observations in each group (n1i and n2i).
By default, metafor computes the effect size ‘Hedges’ g’ which is the unbiased version of
Cohen’s d (see the section on Cohen’s d in the chapter on Effect Sizes).
library(metafor)
g <- escalc(measure = "SMD",
n1i = 50, # sample size in Group 1
m1i = 5.6, # observed mean in Group 1
sd1i = 1.2, # observed standard deviation in Group 1
n2i = 50, # sample size in Group 2
m2i = 4.9, # observed mean in Group 2
sd2i = 1.3) # observed standard deviation in Group 2
g
yi
vi
0.5552575
0.0415416
326
