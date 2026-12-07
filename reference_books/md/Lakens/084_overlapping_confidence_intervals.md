# Confidence Intervals > Overlapping Confidence Intervals

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 183-184. Cite as [Lakens/084_overlapping_confidence_intervals.md p.N].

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

<!-- p.184 -->
Chapter 7. Confidence Intervals
the two confidence intervals visualize the overlap between the confidence intervals around
the means. The two confidence intervals around the means of X and Y are commonly
shown in a figure in a scientific article. The third dot, slightly larger, is the mean difference
between X and Y, and the slightly thicker line visualizes the confidence interval of this mean
difference. The difference score is expressed using the axis on the right (from -3 to 5). In
the plot below, the mean of group X is 3, the mean of group Y is 5.6, and the difference is
2.6. The plot is based on 50 observations per group, and the confidence interval around the
mean difference ranges from 0.49 to 4.68, which is quite wide.
An interactive means and difference plot is available in the online version of this book.
As mentioned earlier, when a 95% confidence interval does not contain 0, the effect is
statistically different from 0. In the simulation above, the mean difference and the 95%
confidence interval around it are indicated by the ‘difference’ label. As the 95% confidence
interval does not contain 0, the t-test is significant at an alpha of 0.05. The p-value is
indicated in the plot as 0.016. Even though the two means differ statistically significantly
from each other, the confidence interval around each mean overlap. One might intuitively
believe that an effect is only statistically significant if the confidence interval around the
individual means do not overlap, but this is not true. The significance test is related to the
confidence interval around the mean difference.
7.7 Prediction Intervals
Even though 95% of confidence intervals will contain the true parameter in the long run,
a 95% confidence interval will not contain 95% of future individual observations (or 95%
of future means; this will be discussed in the next section). Sometimes, researchers want
to predict the interval within which a single value will fall. This is called the prediction
interval. It is always much wider than a confidence interval. The reason is that individual
observations can vary substantially, but means of future samples (which fall within a normal
confidence interval 95% of the time) will vary much less.
In Figure 7.3, the orange background illustrates the 95% confidence interval around the
mean, and the yellow background illustrates the 95% prediction interval (PI).
174
