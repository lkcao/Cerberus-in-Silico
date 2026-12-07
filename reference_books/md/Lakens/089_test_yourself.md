# Confidence Intervals > Test Yourself

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 190-199. Cite as [Lakens/089_test_yourself.md p.N].

<!-- p.190 -->
Chapter 7. Confidence Intervals
JASP offers a wide range of frequentist and Bayesian analyses, and in addition to Cohen’s
d also allows users to compute omega squared 𝜔2, the less biased version of 𝜂2 (Albers &
Lakens, 2018; Okada, 2013).
Figure 7.6: JASP menu option allows you to select Cohen’s d and a CI around it.
Figure 7.7: JASP output returns Cohen’s d and the confidence interval around it.
7.11 Test Yourself
Q1: Go to the online app by Kristoffer Magnusson: http://rpsychologist.com/d3/CI/.
You might want more confidence intervals to contain the true population parameter than
95%. Drag the ‘Slide me’ button to the far right, and you will see the simulation for 99%
confidence intervals. Which statement is true?
• (A) The confidence intervals are larger, and the sample means fall closer to the true
mean.
180

<!-- p.191 -->
7.11. Test Yourself
•
(B) The confidence intervals are smaller, and the sample means fall closer to the
true mean.
• (C) The confidence intervals are larger, and the sample means fall as close to the
true mean as for a 95% confidence interval.
• (D) The confidence intervals are smaller, and the sample means fall as close to the
true mean as for a 95% confidence interval.
Q2: As we could see from the formulas for confidence intervals, sample means and their
confidence intervals depend on the sample size. We can change the sample size in the online
app (see the setting underneath the vizualization). By default, the sample size is set to 5.
Change the sample size to 50 (you can type it in). Which statement is true?
• (A) The larger the sample size, the larger the confidence intervals. The sample size
doesnotinfluencehowthesamplemeansvaryaroundthetruepopulationmean.
•
(B) The larger the sample size, the smaller the confidence intervals. The sample size
doesnotinfluencehowthesamplemeansvaryaroundthetruepopulationmean.
• (C) The larger the sample size, the larger the confidence intervals, and the closer the
sample means are to the true population mean.
• (D) The larger the sample size, the smaller the confidence intervals, and the closer
the sample means are to the true population mean.
Q3: Intheforestplotbelow,weseetheeffectsize(indicatedbythesquare)andtheconfidence
interval of the effect size (indicated by the line around the effect). Which of the studies 1 to
4 in the forest plot below were statistically significant?
181

<!-- p.192 -->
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
0.38 [ 0.03, 0.73]
0.17 [−0.20, 0.53]
0.55 [ 0.10, 0.99]
0.35 [ 0.03, 0.68]
0.35 [ 0.16, 0.53]
Study
Estimate [95% CI]
Forest plot for a simulated meta−analysis
Figure 7.8: Meta-analysis of 4 studies.
• (A) Studies 1, 2, 3, and 4
•
(B) Only study 3
• (C) None of the four studies
• (D) Studies 1, 2 and 4
Q4: The light black diamond in the bottom row is the fixed effects meta-analytic effect size
estimate. Instead of using a black horizontal line, the upper limit and lower limit of the
confidence interval are indicated by the left and right points of the diamond. The center of
the diamond is the meta-analytic effect size estimate. A meta-analysis calculates the effect
size by combining and weighing all studies. Which statement is true?
• (A) The confidence interval for a fixed effect meta-analytic effect size estimate is
always wider than that for a single study, because of the additional variation
between studies.
•
(B) The confidence interval for a fixed effect meta-analytic effect size estimate is
always more narrow than that for a single study, because of the combined
sample size of all studies included in the meta-analysis.
182

<!-- p.193 -->
7.11. Test Yourself
• (C) The confidence interval for a fixed effect meta-analytic effect size esti-
mate does not become wider or more narrow compared to the confidence
interval of a single study, it just becomes closer to the true population parameter.
Q5: Let’s assume a researcher calculates a mean of 7.5, and a standard deviation of 6.3, in a
sample of 20 people. The critical value for a t-distribution with df = 19 is 2.093. Calculate
the upper limit of the confidence interval around the mean using the formula below. Is it:
𝜇± 𝑡𝑑𝑓,1−(𝛼/2)𝑆𝐸
• (A) 1.40
•
(B) 2.95
• (C) 8.91
• (D) 10.45
Use the interactive simulation below to answer the following question. Click ‘New sample’
to generate a new plot (notice the variability in the p-values due to the relatively low power
in the test!). The p-value in the plot will tell you if the difference is statistically significant.
Run the simulation until you find a p-value close to p = 0.05.
An interactive means and difference plot is available in the online version of this book.
Q6: How much do two 95% confidence intervals around individual means from indepen-
dent groups overlap when the mean difference between the two means is only just statistically
significant (p ≈0.05 at an alpha of 0.05)?
• (A) When the 95% confidence interval around one mean does not contain the mean
of the other group, the groups always differ significantly from each other.
•
(B) When the 95% confidence interval around one mean does not overlap with
the 95% confidence interval of the mean of the other group, the groups always
differ significantly from each other.
• (C) When the overlap between the two confidence intervals around each mean
overlap a little bit (the upper bound of the CI overlaps with the lower quarter
of the confidence interval around the other mean) the groups differ significantly
from each other at approximately p = 0.05.
183

<!-- p.194 -->
Chapter 7. Confidence Intervals
• (D) There is no relationship between the overlap of the 95% confidence intervals
around two independent means, and the p-value for the difference between
these groups.
Note that this visual overlap rule can only be used when the comparison is made between
independent groups, not between dependent groups! The 95% confidence interval around
effect sizes is therefore typically more easily interpretable in relation to the significance of a
test.
Let’s experience this through simulation. The simulation in the R script below generates a
large number of additional samples, after the initial one that was plotted. The simulation
returns the number of CI that contains the mean (which should be 95% in the long run).
The simulation also returns the % of means from future studies that fall within the 95%
of the original study, or the capture percentage. It differs from (and is often lower, but
sometimes higher, than) the confidence interval.
50
60
70
80
90 100 110 120 130 140 150
Score
Count
Mean = 93 
SD = 16
94.915 % of the 95% confidence intervals contained the true meanThe capture percentage
for the plotted study, or the % of values within
↪
the observed confidence interval from 85.02419 to 100.0248 is: 50.008 %
Q7: Run the simulations multiple times. Look at the output you will get in the R console.
For example: “95.077 % of the 95% confidence intervals contained the true mean” and “The
capture percentage for the plotted study, or the % of values within the observed confidence
interval from 88.17208 to 103.1506 is: 82.377 %”. While running the simulations multiple
184

<!-- p.195 -->
7.11. Test Yourself
times, look at the confidence interval around the sample mean, and relate this to the capture
percentage. Run the simulation until you have seen a range of means closer and further
away from the true mean in the simulation (100). Which statement is true?
• (A) The farther the sample mean is from the true population mean, the lower the
capture percentage.
•
(B) The farther the sample mean is from the true population mean, the higher the
capture percentage.
Q8: Simulations in R are randomly generated, but you can make a specific simulation repro-
ducible by setting the seed of the random generation process. Copy-paste “set.seed(1000)”
to the first line of the R script, and run the simulation. The sample mean should be 94.
What is the capture percentage? (Don’t forget to remove the set.seed command if you want
to generate more random simulations!).
• (A) 95%
•
(B) 42.1%
• (C) 84.3%
• (D) 89.2%
Capture percentages are rarely directly used to make statistical inferences. The main reason
we discuss them here is really to prevent the common misunderstanding that 95% of future
means fall within a single confidence interval: Capture percentages clearly show that is not
true. Prediction intervals are also rarely used in psychology, but are more common in data
science.
Q9 So far we have looked at confidence intervals around means, but we can also compute
confidence intervals around standard deviations. If you run the first lines of the code below,
youwillseethatwithanalphalevelof0.05, 100observations, andatruestandarddeviationof
1, the 95% CI around the standard deviation is [0.88; 1.16]. Change the assumed population
standard deviation from 1 to 2 (st_dev <- 2). Keep all other settings the same. What is the
95% CI around the standard deviation of 2 with 100 observations?
[1] 0.8780068
[1] 1.161675
[1] 0.5694716
[1] 0.4304129
Two-sample t test power calculation
185

<!-- p.196 -->
Chapter 7. Confidence Intervals
n = 65.7764
d = 0.5694716
sig.level = 0.05
power = 0.9
alternative = two.sided
NOTE: n is number in *each* group
Two-sample t test power calculation
n = 114.4061
d = 0.4304129
sig.level = 0.05
power = 0.9
alternative = two.sided
NOTE: n is number in *each* group
Two-sample t test power calculation
n = 85.03128
d = 0.5
sig.level = 0.05
power = 0.9
alternative = two.sided
NOTE: n is number in *each* group
• (A) 95% CI [1.38; 3.65]
•
(B) 95% CI [1.76; 2.32]
• (C) 95% CI [1.82; 2.22]
• (D) 95% CI [1.84; 2.20]
Q10: Change the assumed population standard deviation back from 2 to 1. Lower the
sample size from 100 to 20 (n <- 20). This will inform us about the width of the confidence
interval for a standard deviation when we run a pilot study with 20 observations. Keep all
other settings the same. What is the 95% CI around the standard deviation of 1 with 20
observations?
• (A) 95% CI [0.91; 1.11]
•
(B) 95% CI [0.82; 1.28]
186

<!-- p.197 -->
7.11. Test Yourself
• (C) 95% CI [0.76; 1.46]
• (D) 95% CI [1.52; 2.92]
Q11: If we want the 95% CI around the standard deviation of 1 to be at most 0.05 away from
the assumed population standard deviation, how large should our number of observations
be? Note that this means we want the 95% CI to fall within 0.95 and 1.05. But notice
from the calculations above that the distribution of the sample standard deviations is not
symmetrical. Standard deviations can’t be smaller than 0 (because they are the square rooted
variance). So in practice the question is: What is the smallest number of observations for
the upper 95% CI to be smaller than 1.05? Replace n with each of the values in the answer
options.
• (A) n = 489
•
(B) n = 498
• (C) n = 849
• (D) n = 948
Let’s explore what the consequences of an inaccurate estimate of the population standard
deviation are on a-priori power analyses. Let’s imagine we want to perform an a-priori power
analysis for a smallest effect size of interest of half a scale point (on a scale from 1-5) on a
measure that has an (unknown) true population standard deviation of 1.2.
Q12: Change the number of observations to 50. Change the assumed population standard
deviation to 1.2. Keep the effect as 0.5. The 95% confidence interval for the standard
deviation based on a sample of 50 observation ranges from 1.002 to 1.495. To perform an
a-priori power analysis we need to calculate Cohen’s d, which is the difference divided by
the standard deviation. In our example, we want to at least observe a difference of 0.5. What
is Cohen’s d (effect/SD) for the lower bound of the 95% confidence interval (where SD =
1.002) or the upper bound (where SD = 1.495)?
• (A) d = 0.33 and d = 0.50
•
(B) d = 0.40 and d = 0.60
• (C) d = 0.43 and d = 0.57
• (D) d = 0.29 and d = 0.55
187

<!-- p.198 -->
Chapter 7. Confidence Intervals
If we draw a sample of 50 observations we can happen to observe a value that, due to random
variation, is much smaller or much larger than the true population value. We can examine
the effect this has on the number of observations that we think will be required when we
perform an a-priori power analysis.
Q13: An a-priori power analysis is performed that uses the estimate of Cohen’s d based on
the lower 95% CI of the standard deviation. Which statement is true?
• (A) Because the lower bound of the 95% CI is smaller than the true population SD,
Cohen’s d is smaller, and the a-priori power analysis will yield a sample size
that is smaller than the sample size we really need.
•
(B) Because the lower bound of the 95% CI is smaller than the true population SD,
Cohen’s d is larger, and the a-priori power analysis will yield a sample size that
is larger than the sample size we really need.
• (C) Because the lower bound of the 95% CI is smaller than the true population SD,
Cohen’s d is smaller, and the a-priori power analysis will yield a sample size
that is larger than the sample size we really need.
• (D) Because the lower bound of the 95% CI is smaller than the true population SD,
Cohen’s d is larger, and the a-priori power analysis will yield a sample size that
is smaller than the sample size we really need.
Q14: Let’s check if our answer on the previous question was correct. We still have an alpha
level of 0.05, n = 50, a standard deviation of 1.2, and an effect of interest of 0.5. Run the
power analyses using the pwr package. The first power analysis uses Cohen’s d based on
the lower bound of the 95% confidence interval. The second power analysis uses the upper
bound of the 95% confidence interval. (There is also a third power analysis based on the
(in real-life situations unknown) true standard deviation, just for comparison). Which
statement is true (note that the sample size for a power analysis is rounded up, as we can’t
collect a partial observation)?
• (A) The sample size per group is 68 when calculating the effect size based on the
lower bound on the 95% CI around the standard deviation, and 86 when using
the upper bound of the 95% CI around the standard deviation.
•
(B) The sample size per group is 68 when calculating the effect size based on the
lower bound on the 95% CI around the standard deviation, and 123 when
using the upper bound of the 95% CI around the standard deviation.
• (C) The sample size per group is 86 when calculating the effect size based on the
lower bound on the 95% CI around the standard deviation, and 123 when
188

<!-- p.199 -->
7.11. Test Yourself
using the upper bound of the 95% CI around the standard deviation.
• (D) The sample size per group is 86 when calculating the effect size based on the
lower bound on the 95% CI around the standard deviation, and 189 when
using the upper bound of the 95% CI around the standard deviation.
7.11.1 Open Questions
1. What is the definition of a confidence interval?
2. How is a confidence interval related to statistical significance?
3. What happens to a confidence interval when the sample size increases?
4. What is the difference between a confidence interval and a capture percentage?
5. What is a prediction interval?
6. If you have data from the entire population, do you need to calculate a confidence
interval?
7. What are confidence intervals a statement about?
8. What does it mean to say that after you have collected the data, the confidence interval
either contains the true parameter, or it doesn’t?
9. What is the difference, all else equal, between estimates from small vs. large samples?
10. Why do researchers rarely (if ever) compute confidence intervals around standard devi-
ations? What would be a situation where it could be interesting to report confidence
intervals around standard deviations?
189
