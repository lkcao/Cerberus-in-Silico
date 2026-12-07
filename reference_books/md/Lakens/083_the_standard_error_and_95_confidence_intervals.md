# Confidence Intervals > The Standard Error and 95% Confidence Intervals

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 182-183. Cite as [Lakens/083_the_standard_error_and_95_confidence_intervals.md p.N].

<!-- p.182 -->
Chapter 7. Confidence Intervals
Fixed−Effect Model
−0.2
0.1
0.4
0.7
1
Hedges' g
Study 4
Study 3
Study 2
Study 1
0.35 [−0.03, 0.74]
0.64 [ 0.21, 1.07]
0.30 [−0.06, 0.66]
0.53 [ 0.12, 0.94]
0.44 [ 0.24, 0.64]
Study
Estimate [95% CI]
Forest plot for a simulated meta−analysis
Figure 7.2: Meta-analysis of 4 studies.
We can see, based on the fact that the confidence intervals do not overlap with 0, that studies
1 and 3 were statistically significant. The diamond shape named the FE model (Fixed Effect
model) is the meta-analytic effect size. Instead of using a black horizontal line, the upper
limit and lower limit of the confidence interval are indicated by the left and right points of
the diamond, and the center of the diamond is the meta-analytic effect size estimate. A meta-
analysis calculates the effect size by combining and weighing all studies. The confidence
interval for a meta-analytic effect size estimate is always narrower than that for a single study,
because of the combined sample size of all studies included in the meta-analysis.
In the preceding section, we focused on examining whether the confidence interval over-
lapped with 0. This is a confidence interval approach to a null-hypothesis significance test.
Even though we are not computing a p-value, we can directly see from the confidence inter-
val whether p < 𝛼. The confidence interval approach to hypothesis testing makes it quite
intuitive to think about performing tests against non-zero null hypotheses (Bauer & Kieser,
1996). For example, we could test whether we can reject an effect of 0.5 by examining if the
95% confidence interval does not overlap with 0.5. We can test whether an effect is smaller
than 0.5 by examining if the 95% confidence interval falls completely below 0.5. We will
see that this leads to a logical extension of null-hypothesis testing where, instead of testing
to reject an effect of 0, we can test whether we can reject other effects of interest in range
predictions and equivalence tests.
172

<!-- p.183 -->
7.5. The Standard Error and 95% Confidence Intervals
7.5 The Standard Error and 95% Confidence Intervals
To calculate a confidence interval, we need the standard error. The standard error (SE)
estimates the variability between sample means that would be obtained after taking several
measurements from the same population. It is easy to confuse it with the standard deviation,
which is the degree to which individuals within the sample differ from the sample mean.
Formally, statisticiansdistinguishbetweenσand̂ 𝜎, wherethehatmeansthevalueisestimated
from a sample, and the lack of a hat means it is the population value – but I’ll leave out the
hat, even when I’ll mostly talk about estimated values based on a sample in the formulas
below. Mathematically (where σ is the standard deviation),
𝑆𝑡𝑎𝑛𝑑𝑎𝑟𝑑𝐸𝑟𝑟𝑜𝑟(𝑆𝐸) = 𝜎/√𝑛
The standard error of the sample will tend to zero with increasing sample size, because
the estimate of the population mean will become more and more accurate. The standard
deviation of the sample will become more and more similar to the population standard
deviation as the sample size increases, but it will not become smaller. Where the standard
deviation is a statistic that is descriptive of your sample, the standard error describes bounds
on a random sampling process.
The standard error is used to construct confidence intervals (CI) around sample estimates,
suchasthemean, ordifferencesbetweenmeans, orwhateverstatisticsyoumightbeinterested
in. To calculate a confidence interval around a mean (indicated by the Greek letter mu: 𝜇),
we use the t distribution with the corresponding degrees of freedom (df : in a one-sample
t-test, the degrees of freedom are n-1):
𝜇± 𝑡𝑑𝑓,1−(𝛼/2)𝑆𝐸
With a 95% confidence interval, the 𝛼= 0.05, and thus the critical t-value for the degrees of
freedom for 1- 𝛼/2, or the 0.975th quantile is calculated. Remember that a t-distribution has
slightly thicker tails than a Z-distribution. Where the 0.975th quantile for a Z-distribution is
1.96, the value for a t-distribution with for example df = 19 is 2.093. This value is multiplied
by the standard error, and added (for the upper limit of the confidence interval) or subtracted
(for the lower limit of the confidence interval) from the mean.
7.6 Overlapping Confidence Intervals
Confidence intervals are often used in plots. In the interactive simulation below, three
estimates are visualized (the dots), surrounded by three lines (the 95% confidence intervals).
The left two dots (X and Y) represent the means of the independent groups X and Y on a
scale from 0 to 8 (see the axis from 0-8 on the left side of the plot). The dotted lines between
173
