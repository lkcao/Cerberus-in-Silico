# Confidence Intervals > Prediction Intervals

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 184-185. Cite as [Lakens/085_prediction_intervals.md p.N].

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

<!-- p.185 -->
7.8. Capture Percentages
50
60
70
80
90 100 110 120 130 140 150
Score
Count
Mean = 102 
SD = 16
Figure 7.3: A comparison of a 95% confidence interval (orange) and 95% prediction interval
(yellow).
To calculate the prediction interval, we need a slightly different formula for the standard
error than that which was used for the confidence interval, namely:
𝑆𝑡𝑎𝑛𝑑𝑎𝑟𝑑𝐸𝑟𝑟𝑜𝑟(𝑆𝐸) = 𝜎√(1 + 1/𝑛)
When we rewrite the formula used for the confidence interval to 𝜎√(1/𝑛), we see that the
difference between a confidence interval and the prediction interval is in the “1+” which
always leads to wider intervals. Prediction intervals are wider, because they are constructed
so that they will contain a single future value 95% of the time, instead of the mean. The
fact that prediction intervals are wide is a good reminder that it is difficult to predict what
will happen for any single individual.
7.8 Capture Percentages
It can be difficult to understand why a 95% confidence interval does not provide us with
the interval where 95% of future means will fall. The percentage of means that falls within
a single confidence interval is called the capture percentage. A capture percentage is not
something we would ever use to make inferences about data, but it is useful to learn about
capture percentages to prevent misinterpreting confidence intervals. In Figure 7.4 we see
175
