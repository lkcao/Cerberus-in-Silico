# IV Difficulties and challenges of observational studies > E-Value: Evidence for Causation in Observational Studies with Unmeasured Confounding > Critiques and responses

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 267-269. Cite as [Ding/115_critiques_and_responses.md p.N].

<!-- p.267 -->
17.5 Critiques and responses
241
17.4.3
Non-zero true causal effect
Theorem 17.1 assumes no true causal effect of the treatment on the outcome.
Ding and VanderWeele (2016) proved a general theorem allowing for a non-
zero true causal effect.
Theorem 17.2 Modify the definition of rrUY |x as
rrUY |x = max
z=0,1
pr(Y = 1 | Z = z, U = 1, X = x)
pr(Y = 1 | Z = z, U = 0, X = x).
Assume (17.1). We have
rrtrue
ZY |x ≥rrobs
ZY |x
.
rrZU|xrrUY |x
rrZU|x + rrUY |x −1.
Theorem 17.1 is a special case of Theorem 17.2 with rrtrue
ZY |x = 1. See the
original paper of Ding and VanderWeele (2016) for the proof of Theorem 17.2.
Without assuming any additional assumptions, Theorem 17.2 states a lower
bound of the true risk ratio rrtrue
ZY |x given the observed risk ratio rrobs
ZY |x and
the two sensitivity parameters rrZU|x and rrUY |x.
When the treatment is apparently preventive to the outcome, the observed
risk ratio is smaller than 1. In this case, Theorems 17.1 and 17.2 are not
directly useful, and we must re-label the treatment levels and calculate the
E-value based on 1/rrobs
ZY |x.
17.5
Critiques and responses
Since the original paper was published, the E-value has become a standard
number reported in many epidemiologic studies. Nevertheless, it also attracted
critiques (Ioannidis et al., 2019). I will review some limitations of E-values
below.
17.5.1
E-value is just a monotone transformation of the risk
ratio
From Figure 17.2, we can see that if the risk ratio is large, then the E-value
rrobs
ZY |x +
q
rrobs
ZY |x(rrobs
ZY |x −1) is nearly 2rrobs
ZY |x which is linear in the risk
ratio. For a small risk ratio, the E-value is more nonlinear in rrobs
ZY |x. Critics
often say that the E-value is merely a monotone transformation of the point
estimator or the confidence limits of the risk ratio. So it does not provide any
additional information.
This is partially true. Indeed, the E-value is entirely based on the point

<!-- p.268 -->
242
17 E-Value
1.0
1.1
1.2
1.3
1.4
1.5
1.0
1.4
1.8
2.2
RR
E−value
1.0
1.5
2.0
2.5
3.0
1
2
3
4
5
RR
E−value
2
4
6
8
10
5
10
15
20
RR
E−value
FIGURE 17.2: E-value as a monotone transformation of the risk ratio: three
figures have different ranges of the risk ratio.
estimator or the confidence limits of the risk ratio. However, it has a meaning-
ful interpretation based on Theorem 17.1: to explain away the observed risk
ratio, the maximum of the confounding measures must be at least as large as
the E-value.
17.5.2
Calibration of the E-value
The E-value equals the maximum value of the association between the con-
founder and the treatment and that between the confounder and the outcome
to completely explain away an observed association. An obvious problem is
that this confounder is fundamentally latent. So it is not trivial to decide
whether a certain E-value is large or small. Another related problem is that
the E-value depends on how many observed covariates X we have controlled
for since it quantifies the strength of the residual confounding given X. There-
fore, E-values across studies are not directly comparable. The E-value provides
evidence for causation but this evidence should be assessed carefully based on
background knowledge of the problem of interest.
The following leave-one-covariate-out approach is an intuitive approach
to calibrating the E-value. With X = (X1, . . . , Xp), we can pretend that the
component Xj were not observed and compute the Z-Xj and Xj-Y risk ratios
given other observed covariates (j = 1, . . . , p). These risk ratios provide the
range for the confounding measures due to U if we believe that the unmeasured
U is not as strong as some of the observed covariates. However, I am not aware
of any formal justification for this approach.
17.5.3
It works the best for a binary outcome and the risk
ratio
Theorem 17.1 works well for a binary outcome and the risk ratio. Ding
and VanderWeele (2016) also proposed sensitivity analysis methods for other

<!-- p.269 -->
17.6 Homework Problems
243
causal parameters, including the risk difference for binary outcomes, the mean
ratio for non-negative outcomes, and the hazard ratio for survival outcomes.
However, they are not as elegant as the E-value for binary outcomes based
on the risk ratio. The next chapter will propose a simple sensitivity analysis
method for the average causal effect that can include the outcome regression,
IPW, and doubly robust estimators in Part III as special cases.
17.6
Homework Problems
17.1
A technical lemma for the proof of Theorem 17.1
Show that
f(x) = ax + 1
bx + 1
is increasing in x if a > b and decreasing in x is a < b.
17.2
Technical assumption for Theorem 17.1
Revisit the proof of Theorem 17.1. Assume Z
Y | (X, U). Show that if
rrZU|x > 1 but rrUY |x < 1, then rrobs
ZY |x < 1.
Remark: This result is intuitive. Condition on X. It says that if the Z-U
relationship is positive and the U-Y relationship is negative, then the Z-Y
relationship is negative given the conditional independence of Z and Y given
U. Based on this result, if we assume rrobs
ZY |x > 1 and rrZU|x > 1, then
rrUY |x > 1 must be true. Therefore, the third condition in (17.1) is in fact
redundant.
17.3
Lemma 17.1
Prove Lemma 17.1.
17.4
Schlesselman (1978)’s formula
For simplicity, we condition on X implicitly in this problem. Consider a binary
treatment Z, outcome Y , and unmeasured confounder U. Assume a common
risk ratio of the treatment on the outcome within both U = 0 and U = 1:
rrZY |U=0 = rrZY |U=1,
and also a common risk ratio of the confounder on the outcome within both
Z = 0 and Z = 1:
rrUY |Z=0 = rrUY |Z=1, denoted by γ.
Show that
rrobs
ZY
rrtrue
ZY
= 1 + (γ −1)pr(U = 1 | Z = 1)
1 + (γ −1)pr(U = 1 | Z = 0).
