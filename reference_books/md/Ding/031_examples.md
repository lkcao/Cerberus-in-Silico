# II Randomized experiments > Neymanian Repeated Sampling Inference in Completely Randomized Experiments > Examples

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 76-81. Cite as [Ding/031_examples.md p.N].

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

<!-- p.77 -->
4.5 Examples
51
variances, the coverage rates differ across the three sets of simulations. Only
with constant causal effects, the estimated variance is identical to the true
variance, verifying point 3 of Theorem 4.1.
Figure 4.2 also shows the Normal density curves based on the CLT for ˆτ.
They are very close to the histogram over simulations, verifying Theorem 4.2.
4.5.2
Heavy-tailed outcome and failure of Normal approxi-
mations
The CLT of ˆτ in Theorem 4.2 holds under some regularity conditions. Those
conditions will be violated with heavy-tailed potential outcomes. We can mod-
ify the above simulation studies to illustrate this point. Assume the individual
causal effects are constant but the control potential outcomes are contami-
nated by a Cauchy component with probability 0.1, 0.3, or 0.5. The following
code generates the potential outcomes with the probability of contamination
being 0.1.
eps = rbinom(n, 1, 0.1)
y0 = (1 - eps)*rexp(n) + eps*rcauchy(n)
y1 = y0 + 1
Figures 4.3 and 4.4 show two realizations of the histograms of ˆτ−τ with the
corresponding Normal approximations. With heavy-tailed potential outcomes,
the Normal approximations are quite poor. Moreover, unlike Figure 4.2, the
histograms are quite sensitive to the random seed of the simulation.
4.5.3
Application
I analyzed the lalonde data in Chapter 3.4 to illustrate the idea of the FRT.
Now I use the data to illustrate the theory in this chapter.
> library(Matching)
> data(lalonde)
> z = lalonde$treat
> y = lalonde$re78
We can easily calculate the point estimator and standard error based on
the formulas in Theorem 4.1:
> n1= sum(z)
> n0= length(z) - n1
> tauhat = mean(y[z==1]) - mean(y[z==0])
> vhat
= var(y[z==1])/n1 + var(y[z==0])/n0
> sehat
= sqrt(vhat)
> tauhat
[1]
1794.343
> sehat
[1]
670.9967

<!-- p.78 -->
52
4 Completely Randomized Experiment and Neymanian Inference
0
1
2
3
4
5
1
2
3
4
5
6
Y0
Y1
τi = τ
τ^ −τ
−0.6
−0.4
−0.2
0.0
0.2
0.4
0.6
0
1
2
3
4
5
1
2
3
4
5
6
Y0
Y1
negative corr between Y(1) and Y(0)
τ^ −τ
−0.6
−0.4
−0.2
0.0
0.2
0.4
0.6
0
1
2
3
4
5
1
2
3
4
5
6
Y0
Y1
uncorrelated Y(1) and Y(0)
τ^ −τ
−0.6
−0.4
−0.2
0.0
0.2
0.4
0.6
FIGURE 4.2: Left: joint distributions of the potential outcomes with the same
marginal distributions. Right: sampling distribution of ˆτ −τ over 104 simula-
tions with different joint distributions of the potential outcomes.

<!-- p.79 -->
4.5 Examples
53
τi = τ
prob comtamination = 0.1
−4
−2
0
2
4
τi = τ
prob comtamination = 0.3
−4
−2
0
2
4
τi = τ
prob comtamination = 0.5
−4
−2
0
2
4
FIGURE 4.3: Sampling distribution of ˆτ −τ with contaminated potential
outcomes (with different contamination probabilities): realization one

<!-- p.80 -->
54
4 Completely Randomized Experiment and Neymanian Inference
τi = τ
prob comtamination = 0.1
−4
−2
0
2
4
τi = τ
prob comtamination = 0.3
−4
−2
0
2
4
τi = τ
prob comtamination = 0.5
−4
−2
0
2
4
FIGURE 4.4: Sampling distribution of ˆτ −τ with contaminated potential
outcomes (with different contamination probabilities): realization two

<!-- p.81 -->
4.6 Homework Problems
55
Practitioners often use OLS to estimate the average causal effect which
also gives a standard error.
> olsfit = lm(y ~ z)
> summary(olsfit)$coef[2, 1: 2]
Estimate
Std. Error
1794.3431
632.8536
However, the above standard error seems too small compared to the one based
on Theorem 4.1. This can be solved by using the EHW robust standard error.
> library(car)
> sqrt(hccm(olsfit )[2, 2])
[1]
672.6823
> sqrt(hccm(olsfit , type = "hc0")[2, 2])
[1]
669.3155
> sqrt(hccm(olsfit , type = "hc2")[2, 2])
[1]
670.9967
4.6
Homework Problems
4.1
Proof of Lemma 4.1
Prove Lemma 4.1.
4.2
Alternative proof of Theorem 4.1
Under a CRE, calculate
var{ ˆ¯Y (1)},
var{ ˆ¯Y (0)},
cov{ ˆ¯Y (1), ˆ¯Y (0)}
and use these formulas to calculate var(ˆτ).
Remark: Use the results in Chapter C.
4.3
Neymanian inference and OLS
Prove (4.3)–(4.5). Moreover, prove that the HC2 variant of the EHW robust
variance estimator recovers ˆV exactly.
Remark: Chapter B reviews some important technical results about OLS.
4.4
Treatment effect heterogeneity
Show that S2(τ) = 0 implies that S2(1) = S2(0). Given a counterexample
with S2(1) = S2(0) but S2(τ) ̸= 0.
Show that S2(1) < S2(0) implies that
S(Y (0), τ) = (n −1)−1
n
X
i=1
{Yi(0) −¯Y (0)}(τi −τ) < 0.
