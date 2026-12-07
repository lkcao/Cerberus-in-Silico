# Confidence Intervals > Calculating Confidence Intervals around Standard Deviations.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 186-187. Cite as [Lakens/087_calculating_confidence_intervals_around_standard.md p.N].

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

<!-- p.187 -->
7.9. Calculating Confidence Intervals around Standard Deviations.
7.9 Calculating Confidence Intervals around Standard Devia-
tions.
If we calculate a standard deviation (SD) from a sample, this value is an estimate of the true
value in the population. In small samples, this estimate can be quite far off the population
value. But due to the law of large numbers, as our sample size increases, we will be measuring
the standard deviation more accurately. Since the sample standard deviation is an estimate
with uncertainty, we can calculate a 95% confidence interval around it. For some reason, this
is rarely done in practice, maybe because researchers are often more interested in means, and
less interested in standard deviations. But standard deviations are an interested property
of our measures, and one could even make theoretical predictions about an increase of
decrease in standard deviations between conditions. Currently, researchers rarely theorize
about variation in standard deviations, and perhaps because of this, basically never compute
confidence intervals around the standard deviations they report.
Keeping the uncertainty of standard deviations in mind can be important. When researchers
perform an a-priori power analysis based on an effect size of interest expressed on a raw
scale, they need accurate estimates of the standard deviation. Sometimes researchers will use
pilot data to get an estimate of the standard deviation. Since the estimate of the population
standard deviation based on a pilot study has some uncertainty (as pilot studies usually have
a relatively small sample size), the a-priori power analysis will inherit this uncertainty (see
the ‘Test Yourself’ questions below). To circumvent this, use validated or existing measures
for which accurate estimates of the standard deviation in your population of interest are
available. And keep in mind that all estimates from a sample have uncertainty.
7.10 Computing Confidence Intervals around Effect Sizes
In 1994, Cohen (1994) reflected on the reason confidence intervals were rarely reported: “I
suspect that the main reason they are not reported is that they are so embarrassingly large!”
This might be, but another reason might have been that statistical software rarely provided
confidence intervals around effect sizes in the time when Cohen wrote his article. It has
become increasingly easy to report confidence intervals with the popularity of free software
packages in R, even though these packages might not provide solutions for all statistical tests
yet. The Journal Article Reporting Standards recommend to report “effect-size estimates
and confidence intervals on estimates that correspond to each inferential test conducted,
when possible”.
One easy solution to calculating effect sizes and confidence intervals is MOTE made by
Dr. Erin Buchanan and her lab. The website comes with a full collection of tutorials,
comparisons with other software packages, and demonstration videos giving accessible
overviews of how to compute effect sizes and confidence intervals for a wide range of tests
based on summary statistics. This means that whichever software you use to perform
177
