# IV Difficulties and challenges of observational studies > Rosenbaum-Style p-Values for Matched Observational Studies with Unmeasured Confounding > A model for sensitivity analysis with matched data

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 283-284. Cite as [Ding/123_a_model_for_sensitivity_analysis_with_matched_da.md p.N].

<!-- p.283 -->
19
Rosenbaum-Style p-Values for Matched
Observational Studies with Unmeasured
Confounding
Rosenbaum (1987b) introduced a sensitivity analysis technique for matched
observational studies. Although it works for general matched studies (Rosen-
baum, 2002b), the theory is most elegant for one-to-one matching. Different
from Chapters 17 and 18, Rosenbaum-type sensitivity analysis works best
for matched observational studies for testing the sharp null hypothesis of no
individual treatment effect.
19.1
A model for sensitivity analysis with matched data
Consider a matched observational study, with (i, j) indexing unit j in pair i
(i = 1, . . . , n; j = 1, 2). With exactly matched pairs, unit (i, 1) and unit (i, 2)
have the same covariates Xi. Assume IID sampling, and extend Definition
11.1 to define the propensity score as
eij = pr{Zij = 1 | Xi, Yij(1), Yij(0)}.
Let Si = {Yi1(1), Yi1(0), Yi2(1), Yi2(0)} denote the set of all potential outcomes
within pair i. Conditioning on the event that Zi1 + Zi2 = 1, we have
πi1
=
pr{Zi1 = 1 | Xi, Si, Zi1 + Zi2 = 1}
=
pr{Zi1 = 1, Zi2 = 0 | Xi, Si}
pr{Zi1 + Zi2 = 1 | Xi, Si}
=
pr{Zi1 = 1, Zi2 = 0 | Xi, Si}
pr{Zi1 = 1, Zi2 = 0 | Xi, Si} + pr{Zi1 = 0, Zi2 = 1 | Xi, Si}
=
ei1(1 −ei2)
ei1(1 −ei2) + (1 −ei1)ei2
Define oij = eij/(1 −eij) as the odds of the treatment for unit (i, j), and we
have
πi1 =
oi1
oi1 + oi2
.
257

<!-- p.284 -->
258
19 Sensitivity Analysis in Matching
Under ignorability, eij is only a function of Xi, and therefore, ei1 = ei2 and
πi1 = 1/2. Thus the treatment assignment mechanism conditional on covari-
ates and potential outcomes is equivalent to that from an MPE with equal
treatment and control probabilities. This is a strategy to analyze matched
observational studies we discussed in Chapter 15.1.
In general, eij is also a function of the unobserved potential outcomes, and
it can range from 0 to 1. Rosenbaum (1987b)’s model for sensitivity analysis
imposes bounds on the odds ratio oi1/oi2.
Assumption 19.1 (Rosenbaum’s sensitivity analysis model) The odds
ratios are bounded by
oi1/oi2 ≤Γ,
oi2/oi1 ≤Γ,
(i = 1, . . . , n)
for some pre-specified Γ ≥1. Equivalently,
1
1 + Γ ≤πi1 ≤
Γ
1 + Γ
(i = 1, . . . , n)
for some pre-specified Γ ≥1.
Under Assumption 19.1, we have a biased MPE with unequal and varying
treatment and control probabilities across pairs. When Γ = 1, we have πi1 =
1/2 and thus a standard MPE. Therefore, Γ > 1 measures the deviation from
the ideal MPE due to the omitted variables in matching.
19.2
Worst-case p-values under Rosenbaum’s sensitivity
analysis model
Consider testing the sharp null hypothesis
H0f : Yij(1) = Yij(0) for i = 1, . . . , n and j = 1, 2
based on the within-pair differences ˆτi = (2Zi1 −1)(Yi1 −Yi2) (i = 1, . . . , n).
Under H0f, |ˆτi| is fixed but Si = I(ˆτi > 0) is random if ˆτi ̸= 0. Consider the
following class of test statistics:
T =
n
X
i=1
Siqi,
where qi ≥0 is a function of (|ˆτ1|, . . . , |ˆτn|). Special cases include the sign
statistic, the pair t statistic (up to some constant shift), and the Wilcoxon
signed-rank statistic:
T =
n
X
i=1
Si,
T =
n
X
i=1
Si|ˆτi|,
T =
n
X
i=1
SiRi,
