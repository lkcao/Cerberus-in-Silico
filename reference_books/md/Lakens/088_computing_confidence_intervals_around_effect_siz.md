# Confidence Intervals > Computing Confidence Intervals around Effect Sizes

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 187-190. Cite as [Lakens/088_computing_confidence_intervals_around_effect_siz.md p.N].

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

<!-- p.188 -->
Chapter 7. Confidence Intervals
statistical tests, you can enter sample sizes and means, standard deviations, or test statistics
to compute effect sizes and their confidence intervals.
MOTE is also available as an R package (Buchanan et al., 2017). Although many solutions
exists to compute Cohen’s d, MOTE sets itself apart by allowing researchers to compute
effect sizes and confidence intervals for many additional effect sizes, such as (partial) omega
squared for between subjects ANOVA (𝜔2 and 𝜔2
𝑝), generalized omega squared for ANOVA
(𝜔2
𝐺), epsilon squared for ANOVA (𝜀2) and (partial) generalized eta squared for ANOVA
(𝜂2
𝐺).
[1] "$d_s$ = -0.41, 95\\% CI [-0.72, -0.09]"
MBESS is another R package that has a range of options to compute effect sizes and their
confidence intervals (Kelley, 2007). The code below reproduces the example for MOTE
above.
[1] -0.406028
If you feel comfortable analyzing your data in R, the effectsize package offers a complete
set of convenient solutions to compute effect sizes and confidence intervals (Ben-Shachar et
al., 2020).
Cohens_d
CI
CI_low
CI_high
-0.443983
0.95
-0.9050135
0.0180575
I am personally impressed by the way the effectsize package incorporates the state of the
art (although I might be a bit biased). For example, after our recommendation to, by default,
use Welch’s t-test instead of students t-test (Delacre et al., 2017), and based on a recent
simulation study recommended to report Hedges’ 𝑔∗
𝑠as the effect size for Welch’s t-test
(Delacre et al., 2021), the effectsize package was the first to incorporate it.
Cohens_d
CI
CI_low
CI_high
-0.5328286
0.95
-0.8972774
-0.1613137
Free statistical software jamovi and JASP are strong alternatives to SPSS that (unlike SPSS)
allows users to compute Cohen’s d and the confidence interval for both independent and
dependent t-tests.
For jamovi, the ESCI module allows users to compute effect sizes and confidence intervals,
and is accompanied by educational material that focuses more on estimation and less on
testing (Cumming & Calin-Jageman, 2016).
178

<!-- p.189 -->
7.10. Computing Confidence Intervals around Effect Sizes
Figure 7.5: Output from ESCI module in jamovi.
179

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
