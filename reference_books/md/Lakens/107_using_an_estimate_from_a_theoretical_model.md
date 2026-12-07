# Sample Size Justification > Using an Estimate from a Theoretical Model

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 226-226. Cite as [Lakens/107_using_an_estimate_from_a_theoretical_model.md p.N].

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
