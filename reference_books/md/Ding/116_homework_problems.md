# IV Difficulties and challenges of observational studies > E-Value: Evidence for Causation in Observational Studies with Unmeasured Confounding > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 269-273. Cite as [Ding/116_homework_problems.md p.N].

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

<!-- p.270 -->
244
17 E-Value
Remark: First verify that if rrZY |U=0 = rrZY |U=1 then
rrtrue
ZY = rrZY |U=0 = rrZY |U=1.
This identity shows the collapsibility of the risk ratio. In epidemiology, the
risk ratio is a collapsible measure of association.
Schlesselman (1978)’s formula does not assume conditional independence
Z
Y | U, but assumes homogeneity of the Z-Y and U-Y risk ratios. It is
a classic formula for sensitivity analysis. It is an identity that is simple to
implement with pre-specified
{γ, pr(U = 1 | Z = 1), pr(U = 1 | Z = 0)}.
However, it involves more sensitivity parameters than Theorem 17.1. Even
though Theorem 17.1 only gives an inequality, it is not a loose inequality
compared to Schlesselman (1978)’s formula under stronger assumptions. With
Theorem 17.1, Schlesselman (1978)’s formula is only of historical interest.
17.5
E-value after logistic regression: data analysis
This problem uses the same dataset as Example 17.2.
Report the E-value for the outcome preeclampsia.
17.6
Cornfield-type inequalities for the risk difference
Consider binary Z, Y, U, and condition on X implicitly. Assume latent ignor-
ability given U. Show that under Z
Y | U, we have
rdobs
ZY = rdZU × rdUY
(17.3)
where rdobs
ZY is the observed risk difference of Z on Y , and rdZU and rdUY
are the treatment-confounder and confounder-outcome risk differences, respec-
tively (recall the definition of the risk difference in Chapter 1.2.2).
Remark: Without loss of generality, assume that rdobs
ZY , rdZU, rdUY are
all positive. Then (17.3) implies that
min(rdZU, rdUY ) ≥rdobs
ZY
and
max(rdZU, rdUY ) ≥
q
rdobs
ZY .
These are the Cornfield inequalities for the risk difference with a binary
confounder. They show that for an unmeasured confounder to explain away
an observed risk difference rdobs
ZY , the treatment-confounder and confounder-
outcome risk differences must both be larger than rdobs
ZY , and the maximum
of them must be larger than the square root of rdobs
ZY .
Cornfield et al. (1959) obtained, but did not appreciate the significance of
(17.3). Gastwirth et al. (1998) and Poole (2010) discussed the first Cornfield

<!-- p.271 -->
17.6 Homework Problems
245
condition for the risk difference, and Ding and VanderWeele (2014) discussed
the second.
Ding and VanderWeele (2014) also derived more general results without
assuming a binary U. Unfortunately, the results for a general U are weaker
than those above for a binary U, that is, the inequalities become looser with
more levels of U. This motivated Ding and VanderWeele (2016) to focus on the
Cornfield inequalities for the risk ratio, which do not deteriorate with more
levels of U.
17.7
Recommended reading
Ding and VanderWeele (2016) extended and unified the Cornfield-type sensi-
tivity analysis, which is the theoretical basis for the notion of E-value.

<!-- p.272 -->

<!-- p.273 -->
18
Sensitivity Analysis for the Average Causal
Effect with Unmeasured Confounding
Cornfield-type sensitivity analysis works best for binary outcomes on the risk
ratio scale, conditional on the observed covariates. Although Ding and Van-
derWeele (2016) also proposed Cornfield-type sensitivity analysis methods for
the average causal effect, they are not general enough and are not convenient
to apply. Below I give a more direct approach to sensitivity analysis based on
the conditional expectations of the potential outcomes. The advantage of this
approach is that it can deal with commonly used estimators for the average
causal effect under the sensitivity analysis framework. The idea appeared in
the early work of Robins (1999) and Scharfstein et al. (1999). This chapter is
based on Lu and Ding (2023)’s recent formulation.
The approach is closely related to the idea of deriving worse-case bounds on
the average potential outcomes. I will first review the simpler idea of bounds,
and then extend the approach to sensitivity analysis.
18.1
Introduction
Recall the canonical setup of an observational study with {Zi, Xi, Yi(1), Yi(0)}n
i=1
IID
∼
{Z, X, Y (1), Y (0)} and focus on the average causal effect
τ = E{Y (1) −Y (0)}.
It decomposes to
τ
=
[E(Y | Z = 1)pr(Z = 1) + E{Y (1) | Z = 0}pr(Z = 0)]
−[E{Y (0) | Z = 1}pr(Z = 1) + E(Y | Z = 0)pr(Z = 0)] .
So the fundamental difficulty is to estimate the counterfactual means
E{Y (1) | Z = 0},
E{Y (0) | Z = 1}.
There are in general two extreme strategies to estimate them.
We have discussed the first strategy in Part III, which relies on ignorability.
247
