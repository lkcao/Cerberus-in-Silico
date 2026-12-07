# II Randomized experiments > Neymanian Repeated Sampling Inference in Completely Randomized Experiments > Regression analysis of the CRE

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 75-76. Cite as [Ding/030_regression_analysis_of_the_cre.md p.N].

<!-- p.75 -->
4.5 Regression analysis of the CRE
49
Third, because the treatment group is a simple random sample of size n1
from the n units, Lemma C.3 ensures that the sample variance of Yi(1)’s is
unbiased for its population variance:
E{ ˆS2(1)} = S2(1).
Similarly, E{ ˆS2(0)} = S2(0). Therefore, ˆV is unbiased for the first two terms
in (4.1).
4.4
Regression analysis of the CRE
Practitioners often use regression-based inference for the average causal effect
τ. A standard approach is to run the ordinary least squares (OLS) of the
outcomes on the treatment indicators with an intercept
(ˆα, ˆβ) = arg min
(a,b)
n
X
i=1
(Yi −a −bZi)2,
and use the coefficient of the treatment ˆβ as the estimator for the average
causal effect. We can show the coefficient ˆβ equals the difference in means:
ˆβ = ˆτ.
(4.3)
However, the usual variance estimator from the OLS (see (B.4) in Chapter
B), e.g., the output from the lm function of R, equals
ˆVols
=
n (n1 −1)
(n −2)n1n0
ˆS2(1) + n (n0 −1)
(n −2)n1n0
ˆS2(0)
(4.4)
≈
ˆS2(1)
n0
+
ˆS2(0)
n1
,
where the approximation holds with large n1 and n0. It differs from ˆV even
with large n1 and n0.
Fortunately, the Eicker–Huber–White (EHW) robust variance estimator
(see (B.3) in Chapter B) is close to ˆV :
ˆVehw
=
ˆS2(1)
n1
n1 −1
n1
+
ˆS2(0)
n0
n0 −1
n0
(4.5)
≈
ˆS2(1)
n1
+
ˆS2(0)
n0
where the approximation holds with large n1 and n0. It is almost identical to
ˆV . Moreover, the so-called HC2 variant of the EHW robust variance estimator
is identical to ˆV . The hccm function in the car package returns the EHW robust
variance estimator as well as its HC2 variant.
Problem 4.3 provides more technical details for (4.3)–(4.5).

<!-- p.76 -->
50
4 Completely Randomized Experiment and Neymanian Inference
4.5
Examples
4.5.1
Simulation
I first choose the sample size as n = 100 with 60 treated and 40 control units,
and generate the potential outcomes with constant individual causal effects.
n
= 100
n1 = 60
n0 = 40
y0 = rexp(n)
y0 = sort(y0 , decreasing = TRUE)
y1 = y0 + 1
With the Science Table fixed, I repeatedly generate CREs and apply Theorem
4.1 to obtain the point estimator, the conservative variance estimator, and the
confidence interval based on the Normal approximation. The (1, 1)th panel of
Figure 4.2 shows the scatter plot of the potential outcomes, and the (1, 2)th
panel of Figure 4.2 shows the histogram of ˆτ −τ.
I then change the potential outcomes by sorting the control potential out-
comes in reverse order
y0 = sort(y0 , decreasing = FALSE)
and repeat the above simulation. The (2, 1)th panel of Figure 4.2 shows the
scatter plot of the potential outcomes, and the (2, 2)th panel of Figure 4.2
shows the histogram of ˆτ −τ.
I finally permute the control potential outcomes randomly
y0 = sample(y0)
and repeat the above simulation. The (3, 1)th panel of Figure 4.2 shows the
scatter plot of the potential outcomes, and the (2, 2)th panel of Figure 4.2
shows the histogram of ˆτ −τ.
Importantly, in the above three sets of simulations, the correlations be-
tween potential outcomes are different but the marginal distributions are the
same. The following table compares the true variances, the average estimated
variances, and the coverage rates of the 95% confidence intervals.
constant
negative
independent
var
0.036
0.007
0.020
estimated
var
0.036
0.036
0.036
coverege
rate
0.947
1.000
0.989
The true variance depends on the correlation between the potential outcomes,
with positively correlated potential outcomes corresponding to a larger sam-
pling variance. This verifies (4.2). The estimated variances are almost identical
because the formula of ˆV depends only on the marginal distributions of the
potential outcomes. Due to the discrepancy between the true and estimated
