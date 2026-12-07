# Equivalence Testing and Interval Hypotheses > The Bayesian ROPE procedure

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 268-270. Cite as [Lakens/127_the_bayesian_rope_procedure.md p.N].

<!-- p.268 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
In the power analysis for an equivalence test example below, the lower bound is set to -5 (it
should be set low enough such that lowering it even further has no noticeable effect). We see
that the new power function in the TOSTER package takes the directional prediction into
account, and just as with directional predictions in a nil null hypothesis test, a directional
prediction in an equivalence test is more efficient, and only 70 observations are needed to
achieve 90% power.
# New TOSTER power functions allows power for expected non-zero effect.
TOSTER::power_t_TOST(power = 0.9, delta = 0,
alpha = 0.05, type = "two.sample",
low_eqbound = -5, high_eqbound = 0.5)
Two-sample TOST power calculation
power = 0.9
beta = 0.1
alpha = 0.05
n = 69.19784
delta = 0
sd = 1
bounds = -5.0, 0.5
NOTE: n is number in *each* group
Statistical software offers options for power analyses for some statistical tests, but not for all
tests. Just as with power analysis for a nil null hypothesis test, it can be necessary to use a
simulation-based approach to power analysis. In the interactive calculator below you can
perform a priori power analyses for an independent t-test. Explore the effects on the required
sample size of a wider or more narrow bound, tests again a null effect (a true difference of
0) or a non nill null (e.g., a small true difference) and a higher or lower desired statistical
power.
An interactive power analysis calculator for an equivalence test for an independent t-test is
available in the online version of this book.
9.5 The Bayesian ROPE procedure
In Bayesian estimation, one way to argue for the absence of a meaningful effect is the
region of practical equivalence (ROPE) procedure (Kruschke, 2013), which is “somewhat
analogous to frequentist equivalence testing” (Kruschke & Liddell, 2017). In the ROPE
procedure, an equivalence range is specified, just as in equivalence testing, but the Bayesian
highest density interval based on a posterior distribution (as explained in the chapter on
Bayesian statistics) is used instead of the confidence interval.
258

<!-- p.269 -->
9.5. The Bayesian ROPE procedure
If the prior used by Kruschke was perfectly uniform, and the ROPE procedure and an
equivalence test used the same confidence interval (e.g., 90%), the two tests would yield
identical results. There would only be philosophical differences in how the numbers are
interpreted. The BEST package in R that can be used to perform the ROPE procedure by
default uses a ‘broad’ prior, and therefore results of the ROPE procedure and an equivalence
test are not exactly the same, but they are very close. One might even argue the two tests are
‘practically equivalent’. The figures below show simulated normally distributed data for
two conditions (means of 0 and a standard deviation of 1) and the output of the ROPE
procedure and a TOST equivalence test.
259

<!-- p.270 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
The 90% HDI ranges from -0.06 to 0.39, with an estimated mean based on the prior and
the data of 0.164. The HDI falls completely between the upper and the lower bound
of the equivalence range, and therefore values more extreme than -0.5 or 0.5 are deemed
implausible. The 95% CI ranges from -0.07 to 0.36 with an observed mean difference of
0.15. We see that the numbers are not identical, because in Bayesian estimation the observed
values are combined with a prior, and the mean estimate is not purely based on the data. But
the results are very similar, and will in most cases lead to similar inferences. The BEST R
package also enables researchers to perform simulation based power analyses, which take a
long time but, when using a broad prior, yield a result that is basically identical to the sample
size from a power analysis for an equivalence test. The biggest benefit of ROPE over TOST
is that it allows you to incorporate prior information. If you have reliable prior information,
ROPE can use this information, which is especially useful if you don’t have a lot of data. If
you use informed priors, check the robustness of the posterior against reasonable changes
in the prior in sensitivity analyses.
9.6 Which interval width should be used?
Because the TOST procedure is based on two one-sided tests, a 90% confidence interval
is used when the one-sided tests are performed at an alpha level of 5%. Because both the
test against the upper bound and the test against the lower bound needs to be statistically
260
