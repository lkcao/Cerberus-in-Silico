# IV Difficulties and challenges of observational studies > Rosenbaum-Style p-Values for Matched Observational Studies with Unmeasured Confounding > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 289-293. Cite as [Ding/126_homework_problems.md p.N].

<!-- p.289 -->
19.4 Homework Problems
263
gammastar
plot(Pvalue ~ Gamma , type = "l",
xlab = expression(Gamma),
ylab = "p-value")
abline(h = 0.05, lty = 2)
abline(v = gammastar , lty = 2)
The lead250 dataset is from the R package sensitivitymw. It contains
n = 250 matched pairs of a daily smoker and a control of nonsmoker, based
on observed covariates gender, age, race education level, and household income
from NHANES. The outcome is the blood lead level in µg/l. Figure 19.3(b)
shows the histogram of the within-pair differences of the outcomes and the
p-value against Γ based on the pair t-statistic. The following R code generates
Figure 19.3b.
par(mfrow = c(1, 2), mai = c(0.8 , 0.8, 0.3, 0.3))
data(lead250)
hist(lead250[, 1] - lead250[, 2],
main = "lead250",
xlab = expression(hat(tau)[i]),
freq = FALSE)
Gamma
= seq(1, 2.5, 0.001)
Pvalue = Gamma
for(i in 1: length(Gamma ))
{
Pvalue[i] = senmw(lead250 , gamma = Gamma[i], method = "t")$pval
}
gammastar = Gamma[which(Pvalue
>= 0.05)[1]]
gammastar
plot(Pvalue ~ Gamma , type = "l",
xlab = expression(Gamma), ylab = "p-value")
abline(h = 0.05, lty = 2)
abline(v = gammastar , lty = 2)
19.4
Homework Problems
19.1
A model for Assumption 19.1
Assumption 19.1 has the following equivalent form.
Assumption 19.2 The propensity score satisfies the following model
log
πij
1 −πij
= g(Xi) + γUij,
(i = 1, . . . , n; j = 1, 2)

<!-- p.290 -->
264
19 Sensitivity Analysis in Matching
erpcp
τ^i
Density
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
1
2
3
4
5
0.00
0.02
0.04
0.06
0.08
0.10
Γ
p−value
(a) erpcp data
lead250
τ^i
Density
−10
−5
0
5
10
15
20
25
0.00
0.02
0.04
0.06
0.08
0.10
0.12
1.0
1.5
2.0
2.5
0.00
0.05
0.10
0.15
0.20
0.25
Γ
p−value
(b) ead250 data
FIGURE 19.3: Two examples: histogram of the ˆτi’s and p-value as a function
of Γ

<!-- p.291 -->
19.4 Homework Problems
265
where g(·) is an unknown function and Uij ∈[0, 1] is a a bounded unobserved
covariate for unit (i, j).
Show that if Assumption 19.2 holds, then Assumption 19.1 must hold with
Γ = eγ.
Remark: Rosenbaum (2002b, page 108) also shows that if Assumption 19.1
holds, then Assumption 19.2 must hold for some Uij’s. Assumption 19.2 may
be easier to interpret because γ measures the log of the conditional odds ratio
of U on the treatment; see Chapter B.6 for the interpretation of the coefficients
in the logistic regression.
19.2
Application of Rosenbaum’s approach
Re-analyze Example 10.3 using Rosenbaum’s approach based on matching.
19.3
Recommended reading
Rosenbaum (2015) provides a tutorial for his two R packages for sensitivity
analysis with matched observational studies.

<!-- p.292 -->

<!-- p.293 -->
20
Overlap in Observational Studies:
Difficulties and Opportunities
20.1
Implications of overlap
In Part III of this book, causal inference with observational studies relies on
two critical assumptions: ignorability
Z
{Y (1), Y (0)} | X
and overlap
0 < e(X) < 1.
D’Amour et al. (2021) pointed out the tension between these two assump-
tions: typically, more covariates make the ignorability assumption more plau-
sible (ignoring M-bias discussed in Chapter 16.3.1), but more covariates make
the overlap assumption less plausible because the treatment becomes more
predictable given more covariates.
If some units have e(X) = 0 or e(X) = 1, then we have philosophic
difficulty in thinking about the counterfactual potential outcomes (King and
Zeng, 2006). In particular, if a unit deterministically receives the treatment,
then it may not be meaningful to conceive its potential outcome under the
control; if a unit deterministically receives the control, then it may not be
meaningful to conceive its potential outcome under the treatment. Even if the
true propensity score is not exactly 0 or 1, the estimated propensity score can
be very close to 0 or 1 in finite samples, which makes the estimators based on
IPW numerically unstable. I have discussed this issue in Chapter 11.
Many statistical analyses in fact require a strict version of overlap:
Assumption 20.1 (strict overlap) η ≤e(X) ≤1−η for some η ∈(0, 1/2).
However, D’Amour et al. (2021, Corollary 1) showed that Assumption
20.1 has very strong implications when the number of covariates is large. For
simplicity, I present only one of their results. Let Xk (k = 1, . . . , p) be the kth
component of the covariate X = (X1, . . . , Xp), and
e = pr(Z = 1)
be the proportion of the treated units.
267
