# Sample Size Justification > Compute the Width of the Confidence Interval around the Effect Size

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 226-228. Cite as [Lakens/108_compute_the_width_of_the_confidence_interval_aro.md p.N].

<!-- p.226 -->
Chapter 8. Sample Size Justification
What to take into account
How to take it into account?
How large is the uncertainty?
Studies with a small number of observations
have large uncertainty. Consider the
possibility of using a more conservative
effect size estimate to reduce the possibility
of an underpowered study for the true effect
size (such as a safeguard power analysis).
8.16 Using an Estimate from a Theoretical Model
When your theoretical model is sufficiently specific such that you can build a computational
model, and you have knowledge about key parameters in your model that are relevant for
the data you plan to collect, it is possible to estimate an effect size based on the effect size
estimate derived from a computational model. For example, if one had strong ideas about
the weights for each feature stimuli share and differ on, it could be possible to compute pre-
dicted similarity judgments for pairs of stimuli based on Tversky’s contrast model (Tversky,
1977), and estimate the predicted effect size for differences between experimental conditions.
Although computational models that make point predictions are relatively rare, whenever
they are available, they provide a strong justification of the effect size a researcher expects.
8.17 Compute the Width of the Confidence Interval around the
Effect Size
If a researcher can estimate the standard deviation of the observations that will be collected,
it is possible to compute an a-priori estimate of the width of the 95% confidence interval
around an effect size (Kelley, 2007). Confidence intervals represent a range around an
estimate that is wide enough so that in the long run the true population parameter will
fall inside the confidence intervals 100 - 𝛼percent of the time. In any single study the true
population effect either falls in the confidence interval, or it doesn’t, but in the long run one
can act as if the confidence interval includes the true population effect size (while keeping
the error rate in mind). Cumming (2013) calls the difference between the observed effect
size and the upper bound of the 95% confidence interval (or the lower bound of the 95%
confidence interval) the margin of error.
If we compute the 95% CI for an effect size of d = 0 based on the t statistic and sample size
(Smithson, 2003), we see that with 15 observations in each condition of an independent t
test the 95% CI ranges from d = -0.716 to d = 0.716. Confidence intervals around effect sizes
can be computed using the MOTE Shiny app: https://www.aggieerin.com/shiny-server/.
The margin of error is half the width of the 95% CI, 0.716. A Bayesian estimator who uses
216

<!-- p.227 -->
8.17. Compute the Width of the Confidence Interval around the Effect Size
an uninformative prior would compute a credible interval with the same (or a very similar)
upper and lower bound (Albers et al., 2018; Kruschke, 2011), and might conclude that after
collecting the data they would be left with a range of plausible values for the population
effect that is too large to be informative. Regardless of the statistical philosophy you plan
to rely on when analyzing the data, the evaluation of what we can conclude based on the
width of our interval tells us that with 15 observation per group we will not learn a lot.
One useful way of interpreting the width of the confidence interval is based on the effects
you would be able to reject if the true effect size is 0. In other words, if there is no effect,
which effects would you have been able to reject given the collected data, and which effect
sizes would not be rejected, if there was no effect? Effect sizes in the range of d = 0.7 are
findings such as “People become aggressive when they are provoked”, “People prefer their
own group to other groups”, and “Romantic partners resemble one another in physical
attractiveness” (Richard et al., 2003). The width of the confidence interval tells you that you
can only reject the presence of effects that are so large, if they existed, you would probably
already have noticed them. If it is true that most effects that you study are realistically much
smaller than d = 0.7, there is a good possibility that we do not learn anything we didn’t
already know by performing a study with n = 15. Even without data, in most research
lines we would not consider certain large effects plausible (although the effect sizes that are
plausible differ between fields, as discussed below). On the other hand, in large samples
where researchers can for example reject the presence of effects larger than d = 0.2, if the
null hypothesis was true, this analysis of the width of the confidence interval would suggest
that peers in many research lines would likely consider the study to be informative.
We see that the margin of error is almost, but not exactly, the same as the minimal statistically
detectable effect (d = 0.748). The small variation is due to the fact that the 95% confidence
interval is calculated based on the t distribution. If the true effect size is not zero, the
confidence interval is calculated based on the non-central t distribution, and the 95% CI
is asymmetric. Figure 8.6 visualizes three t distributions, one symmetric at 0, and two
asymmetric distributions with a noncentrality parameter (the normalized difference between
the means) of 2 and 3. The asymmetry is most clearly visible in very small samples (the
distributions in the plot have 5 degrees of freedom) but remains noticeable in larger samples
when calculating confidence intervals and statistical power. For example, for a true effect size
of d = 0.5 observed with 15 observations per group would yield 𝑑𝑠= 0.50, 95% CI [-0.23,
1.22]. If we compute the 95% CI around the critical effect size, we would get 𝑑𝑠= 0.75, 95%
CI [0.00, 1.48]. We see the 95% CI ranges from exactly 0 to 1.484, in line with the relation
between a confidence interval and a p value, where the 95% CI excludes zero if the test is
statistically significant. As noted before, the different approaches recommended here to
evaluate how informative a study is are often based on the same information.
217

<!-- p.228 -->
Chapter 8. Sample Size Justification
−10
−5
0
5
10
0.0
0.2
Central and non−central t distributions
t
t(5, ncp = 0)
t(5, ncp = 2)
t(5, ncp = 3)
Figure 8.6: Central (black dashed line) and 2 non-central (dark grey and light grey dashed
lines) t distributions; ncp = noncentrality parameter.
8.18 Plot a Sensitivity Power Analysis
A sensitivity power analysis fixes the sample size, desired power, and alpha level, and answers
the question which effect size a study could detect with a desired power. A sensitivity power
analysis is therefore performed when the sample size is already known. Sometimes data
has already been collected to answer a different research question, or the data is retrieved
from an existing database, and you want to perform a sensitivity power analysis for a new
statistical analysis. Other times, you might not have carefully considered the sample size
when you initially collected the data, and want to reflect on the statistical power of the study
for (ranges of) effect sizes of interest when analyzing the results. Finally, it is possible that
the sample size will be collected in the future, but you know that due to resource constraints
the maximum sample size you can collect is limited, and you want to reflect on whether the
study has sufficient power for effects that you consider plausible and interesting (such as the
smallest effect size of interest, or the effect size that is expected).
Assume a researcher plans to perform a study where 30 observations will be collected in total,
15 in each between participant condition. Figure 8.7 shows how to perform a sensitivity
power analysis in G*Power for a study where we have decided to use an alpha level of 5%,
and desire 90% power. The sensitivity power analysis reveals the designed study has 90%
power to detect effects of at least d = 1.23. Perhaps a researcher believes that a desired power
of 90% is quite high, and is of the opinion that it would still be interesting to perform a
218
