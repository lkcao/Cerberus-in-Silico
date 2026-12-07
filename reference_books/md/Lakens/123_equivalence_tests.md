# Equivalence Testing and Interval Hypotheses > Equivalence tests

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 255-262. Cite as [Lakens/123_equivalence_tests.md p.N].

<!-- p.255 -->
9.1. Equivalence tests
When an equivalence test is reversed, a researcher designs a study to reject effects less extreme
than a smallest effect size of interest (see Panel D in Figure 9.1), it is called a minimum
effect test (Murphy & Myors, 1999). A researcher might not just be interested in rejecting
an effect of 0 (as in a null hypothesis significance test) but in rejecting a range of effects that
are too small to be meaningful. All else equal, a study designed to have high power for a
minimum effect requires more observations than if the goal had been to reject an effect of
zero. As the confidence interval needs to reject a value that is closer to the observed effect
size (e.g., 0.1 instead of 0) it needs to be more narrow, which requires more observations.
One benefit of a minimum effect test compared to a null hypothesis test is that there is no
distinction between statistical significance and practical significance. As the test value is
chosen to represent the minimum effect of interest, whenever it is rejected, the effect is both
statistically and practically significant (Murphy et al., 2014). Another benefit of minimum
effect tests is that, especially in correlational studies in the social sciences, variables are
often connected through causal structures that result in real but theoretically uninteresting
nonzero correlations between variables, which has been labeled the ‘crud factor’ (Meehl,
1990a; Orben & Lakens, 2020). Because an effect of zero is unlikely to be true in large
correlational datasets, rejecting a nil null hypothesis is not a severe test. Even if the hypothesis
is incorrect, it is likely that an effect of 0 will be rejected due to ‘crud’. For this reason, some
researchers have suggested to test against a minimum effect of r = 0.1, as correlations below
thisthresholdarequitecommonduetotheoreticallyirrelevantcorrelationsbetweenvariables
(C. J. Ferguson & Heene, 2021).
Figure 9.1 illustrates two-sided tests, but it is often more intuitive and logical to perform
one-sided tests. In that case, a minimum effect test would, for example, aim to reject effects
smaller than 0.1, and an equivalence test would aim to reject effects larger than for example
0.1. Instead of specifying an upper and lower bound of a range, it is sufficient to specify
a single value for one-sided tests. A final variation of a one-sided non-nil null hypothesis
test is known as a test for non-inferiority, which examines if an effect is larger than the
lower bound of an equivalence range. Such a test is for example performed when a novel
intervention should not be noticeably worse than an existing intervention, but it can be a
tiny bit worse. For example, if a difference between a novel and existing intervention is not
smaller than -0.1, and effects smaller than -0.1 can be rejected, one can conclude an effect is
non-inferior (Mazzolari et al., 2022; Schumi & Wittes, 2011). We see that extending nil null
hypothesis tests to non-nil null hypotheses allow researchers to ask questions that might be
more interesting.
9.1 Equivalence tests
Equivalence tests were first developed in pharmaceutical sciences (Hauck & Anderson,
1984; Westlake, 1972) and later formalized as the two one-sided tests (TOST) approach to
equivalence testing (Schuirmann, 1987; Seaman & Serlin, 1998; Wellek, 2010). The TOST
procedure entails performing two one-sided tests to examine whether the observed data is
245

<!-- p.256 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
surprisingly larger than a lower equivalence boundary (Δ𝐿), or surprisingly smaller than an
upper equivalence boundary (Δ𝑈):
𝑡𝐿= 𝑀1 −𝑀2 −Δ𝐿
𝜎√
1
𝑛1 +
1
𝑛2
and
𝑡𝑈= 𝑀1 −𝑀2−Δ𝑈
𝜎√
1
𝑛1 +
1
𝑛2
where M indicates the means of each sample, n is the sample size, and σ is the pooled
standard deviation:
𝜎= √
(𝑛1 −1)sd
2
1 + (𝑛2 −1)sd
2
2
𝑛1 + 𝑛2 −2
If both one-sided tests are significant, we can reject the presence of effects large enough to
be meaningful. The formulas are highly similar to the normal formula for the t-statistic.
The difference between a NHST t-test and the TOST procedure is that the lower equiva-
lence boundary Δ𝐿and the upper equivalence boundary Δ𝑈are subtracted from the mean
difference between groups (in a normal t-test, we compare the mean difference against 0,
and thus the delta drops out of the formula because it is 0).
To perform an equivalence test, you don’t need to learn any new statistical tests, as it is just
the well-known t-test against a different value than 0. It is somewhat surprising that the use
of ttests to perform equivalence tests is not taught alongside their use in null hypothesis
significance tests, as there is some indication that this could prevent common misunder-
standings of p-values (Parkhurst, 2001). Let’s look at an example of an equivalence test using
the TOST procedure.
In a study where researchers are manipulating fatigue by asking participants to carry heavy
boxes around, the researchers want to ensure the manipulation does not inadvertently
alter participants’ moods. The researchers assess positive and negative emotions in both
conditions, and want to claim there are no differences in positive mood. Let’s assume that
positive mood in the experimental fatigue condition (𝑚1 = 4.55, 𝑠𝑑1 = 1.05, 𝑛1 = 15) did
not differ from the mood in the the control condition (𝑚2 = 4.87, 𝑠𝑑2 = 1.11, 𝑛2 = 15). The
researchers conclude: “Mood did not differ between conditions, t = -0.81, p = .42”. Of
course, mood did differ between conditions, as 4.55 - 4.87 = -0.32. The claim is that there
was no meaningful difference in mood, but to make such a claim in a correct manner, we
first need to specify which difference in mood is large enough to be meaningful. For now,
let’s assume the researcher consider any effect less extreme half a scale point too small to be
246

<!-- p.257 -->
9.1. Equivalence tests
meaningful. We now test if the observed mean difference of -0.32 is small enough such that
we can reject the presence of effects that are large enough to matter.
The TOSTER package (originally created by myself but recently redesigned by Aaron
Caldwell) can be used to plot two t-distributions and their critical regions indicating when
we can reject the presence of effects smaller than -0.5 and larger than 0.5. It can take some
time to get used to the idea that we are rejecting values more extreme than the equivalence
bounds. Try to consistently ask in any hypothesis test: Which values can the test reject? In a
nil null hypothesis test, we can reject an effect of 0, and in the equivalence test in the Figure
below, we can reject values lower than -0.5 and higher than 0.5. In Figure 9.2 we see two
t-distributions centered on the upper and lower bound of the specified equivalence range
(-0.5 and 0.5).
res <- TOSTER::tsum_TOST(m1 = 4.55, m2 = 4.87, sd1 = 1.05, sd2 = 1.11,
n1 = 15, n2 = 15, low_eqbound = -0.5, high_eqbound = 0.5)
plot(res, type = "tnull")
Mean Difference
−0.5
0.5
−2
−1
0
1
2
Note: green indicates rejection region for null equivalence and MET hypotheses
Figure 9.2: The mean difference and its confidence interval plotted below the t-distributions
used to perform the two-one-sided tests against -0.5 and 0.5.
Below the two curves we see a line that represents the confidence interval ranging from
-0.99 to 0.35, and a dot on the line that indicates the observed mean difference of -0.32.
Let’s first look at the left curve. We see the green highlighted area in the tails that highlights
which observed mean differences would be extreme enough to statistically reject an effect
247

<!-- p.258 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
of -0.5. Our observed mean difference of -0.32 lies very close to -0.5, and if we look at the
left distribution, the mean is not far enough away from -0.5 to fall in the green area that
indicates when observed differences would be statistically significant. We can also perform
the equivalence test using the TOSTER package, and look at the results.
TOSTER::tsum_TOST(m1 = 4.55,
m2 = 4.87,
sd1 = 1.05,
sd2 = 1.11,
n1 = 15,
n2 = 15,
low_eqbound = -0.5,
high_eqbound = 0.5)
Welch Two Sample t-test
The equivalence test was non-significant, t(27.91) = 0.456, p = 3.26e-01
The null hypothesis test was non-significant, t(27.91) = -0.811, p = 4.24e-01
NHST: don't reject null significance hypothesis that the effect is equal to zero
TOST: don't reject null equivalence hypothesis
TOST Results
t
df p.value
t-test
-0.8111 27.91
0.424
TOST Lower
0.4563 27.91
0.326
TOST Upper -2.0785 27.91
0.023
Effect Sizes
Estimate
SE
C.I. Conf. Level
Raw
-0.3200 0.3945 [-0.9912, 0.3512]
0.9
Hedges's g(av)
-0.2881 0.3799 [-0.8733, 0.3021]
0.9
Note: SMD confidence intervals are an approximation. See vignette("SMD_calcs").
In the line ‘t-test’ the output shows the traditional nil null hypothesis significance test (which
we already knew was not statistically significant: t = 0.46, p = 0.42. Just like the default t-test
in R, the tsum_TOST function will by default calculate Welch’s t-test (instead of Student’s
t-test), which is a better default (Delacre et al., 2017), but you can request Student’s t-test
by adding var.equal = TRUE as an argument to the function.
We also see a test indicated by TOST Lower. This is the first one-sided test examining if we
can reject effects lower than -0.5. From the test result, we see this is not the case: t = 0.46,
p = 0.33. This is an ordinary t-test, just against an effect of -0.5. Because we cannot reject
differences more extreme than -0.5, it is possible that a difference we consider meaningful
(e.g., a difference of -0.60) is present. When we look at the one-sided test against the upper
bound of the equivalence range (0.5) we see that we can statistically reject the presence of
248

<!-- p.259 -->
9.1. Equivalence tests
mood effects larger than 0.5, as in the line TOST Upper we see t = -2.08, p = 0.02. Our
final conclusion is therefore that, even though we can reject effects more extreme than 0.5
based on the observed mean difference of -0.32, we cannot reject effects more extreme than
-0.5. Therefore, we cannot completely reject the presence of meaningful mood effects. As
the data does not allow us to claim the effect is different from 0, nor that the effect is, if
anything, too small to matter (based on an equivalence range from -0.5 to 0.5), the data are
inconclusive. We cannot distinguish between a Type 2 error (there is an effect, but in this
study we just did not detect it) or a true negative (there really is no effect large enough to
matter).
Note that because we fail to reject the one-sided test against the lower equivalence bound,
the possibility remains that there is a true effect size that is large enough to be considered
meaningful. This statement is true, even when the effect size we have observed (-0.32) is
closer to zero than to the equivalence bound of -0.5. One might think the observed effect size
needs to be more extreme (i.e., < -0.5 or > 0.5) than the equivalence bound to maintain the
possibility that there is an effect that is large enough to be considered meaningful. But that
is not required. The 90% CI indicates that some values below -0.5 cannot be rejected. As
we can expect that 90% of confidence intervals in the long run capture the true population
parameter, it is perfectly possible that the true effect size is more extreme than -0.5. And,
the effect might even be more extreme than the values captured by this confidence interval,
as 10% of the time, the computed confidence interval is expected to not contain the true
effect size. Therefore, when we fail to reject the smallest effect size of interest, we retain the
possibility that an effect of interest exists. If we can reject the nil null hypothesis, but fail to
reject values more extreme than the equivalence bounds, then we can claim there is an effect,
and it might be large enough to be meaningful.
One way to reduce the probability of an inconclusive effect is to collect sufficient data.
Let’s imagine the researchers had not collected 15 participants in each condition, but 200
participants. They otherwise observe exactly the same data. As explained in the chapter
on confidence intervals, as the sample size increases, the confidence interval becomes more
narrow. For a TOST equivalence test to be able to reject both the upper and lower bound of
the equivalence range, the confidence interval needs to fall completely within the equivalence
range. In Figure 9.3 we see the same result as in Figure 9.2, but now if we had collected 200
observations. Because of the larger sample size, the confidence is more narrow than when
we collected 15 participants. We see that the 90% confidence interval around the observed
mean difference now excludes both the upper and lower equivalence bound. This means
that we can now reject effects outside of the equivalence range (even though barely, with a p
= 0.048 as the one-sided test against the lower equivalence bound is only just statistically
significant).
result <- TOSTER::tsum_TOST(m1 = 4.55, m2 = 4.87, sd1 = 1.05, sd2 = 1.11, n1 = 200, n2
= 200, low_eqbound = -0.5, high_eqbound = 0.5)
↪
# plot the result
249

<!-- p.260 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
plot(result, type = "tnull", estimates = "raw")
# print the result
result
Welch Two Sample t-test
The equivalence test was significant, t(396.78) = 1.666, p = 4.82e-02
The null hypothesis test was significant, t(396.78) = -2.962, p = 3.24e-03
NHST: reject null significance hypothesis that the effect is equal to zero
TOST: reject null equivalence hypothesis
TOST Results
t
df p.value
t-test
-2.962 396.8
0.003
TOST Lower
1.666 396.8
0.048
TOST Upper -7.590 396.8 < 0.001
Effect Sizes
Estimate
SE
C.I. Conf. Level
Raw
-0.3200 0.1080 [-0.4981, -0.1419]
0.9
Hedges's g(av)
-0.2956 0.1008 [-0.4605, -0.1304]
0.9
Note: SMD confidence intervals are an approximation. See vignette("SMD_calcs").
250

<!-- p.261 -->
9.1. Equivalence tests
Mean Difference
−0.5
0.5
−0.5
0.0
0.5
Note: green indicates rejection region for null equivalence and MET hypotheses
Figure 9.3: The mean difference and its confidence interval for an equivalence test with an
equivalence range of -0.5 and 0.5.
In Figure 9.4 we see the the same results, but now visualized as a confidence density plot
(Schweder & Hjort, 2016), which is a graphical summary of the distribution of confidence.
A confidence density plot allows you to see which effects can be rejected with difference
confidence interval widths. We see the bounds of the green area (corresponding to a 90% con-
fidence interval) fall inside the equivalence bounds. Thus, the equivalence test is statistically
significant, and we can statistically reject the presence of effects outside the equivalence range.
We can also see that the 95% confidence interval excludes 0, and therefore, a traditional null
hypothesis significance test is also statistically significant.
251

<!-- p.262 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
Mean Difference
−0.5
0.5
−0.50
−0.25
0.00
0.25
0.50
Confidence Interval
0.68
0.9
0.95
0.999
Figure 9.4: The mean difference and its confidence interval for an equivalence test with an
equivalence range of -0.5 and 0.5.
In other words, both the null hypothesis test and the equivalence test have yielded significant
results. This means we can claim that the observed effect is statistically different from zero,
and that the effect is statistically smaller than effects we deemed large enough to matter
when we specified the equivalence range from -0.5 to 0.5. This illustrates how combining
equivalence tests and nil null hypothesis tests can prevent us from mistaking statistically
significant effects for practically significant effects. In this case, with 200 participants, we
can reject an effect of 0, but the effect, if any, is not large enough to be meaningful. In the
interactive calculator below you can perform an equivalence test for an independent t-test
by specifying the means, standard deviations, sample sizes, and bounds. Examine the test
results for different settings, such as large sample sizes, small sample sizes, a large true effect,
and a null effect.
An interactive equivalence test calculator for an independent t-test is available in the online
version of this book.
9.2 Reporting Equivalence Tests
It is common practice to only report the test yielding the higher p-value of the two one-sided
tests when reporting an equivalence test. Because both one-sided tests need to be statistically
significant to reject the null hypothesis in an equivalence test (i.e., the presence of effects
252
