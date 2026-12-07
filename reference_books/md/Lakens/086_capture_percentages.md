# Confidence Intervals > Capture Percentages

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 185-186. Cite as [Lakens/086_capture_percentages.md p.N].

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

<!-- p.186 -->
Chapter 7. Confidence Intervals
two randomly simulated studies with the same sample size from the same population. The
true effect size in both studies is 0, and we see that the 95% confidence intervals for both
studies contain the true population value of 0. However, the two confidence intervals cover
quite different ranges of effect sizes, with the confidence interval in Study 1 ranging from
-0.07 to 0.48, and the confidence interval in Study 2 ranging from -0.50 to 0.06. It cannot
be true that in the future, we should expect 95% of the effect sizes to fall between -0.07 to
0.48 and 95% of the effect sizes to fall between -0.50 to 0.06.
Fixed−Effect Model
−0.6
−0.3
0
0.3
0.6
Hedges' g
Study 2
Study 1
−0.22 [−0.50, 0.06]
 0.20 [−0.07, 0.48]
−0.01 [−0.21, 0.19]
Study
Estimate [95% CI]
Figure 7.4: Meta-analysis of two simulated studies from the same population.
The only situation in which a 95% confidence interval happens to also be a 95% capture
percentage is when the observed effect size in a sample happens to be exactly the same as the
true population parameter. In Figure 7.4, that means we would need to observe an effect of
exactly 0. However, you can’t know whether the observed effect size happens to be exactly
the same as the population effect size. When a sample estimate is not identical to the true
population value (which is almost always the case) less than 95% of future effect sizes will
fall within the CI from your current sample. As we have observed two studies with the
observed effect sizes a bit removed from the true effect size, we will find effect size estimates
in future studies that fall outside the observed 95% confidence interval quite often. So,
the percentage of future means that fall within a single confidence interval depends upon
which single confidence interval you happened to observe. Based on simulation studies it is
possible to show that on average, in the long run, a 95% CI has an 83.4% capture probability
(Cumming & Maillardet, 2006).
176
