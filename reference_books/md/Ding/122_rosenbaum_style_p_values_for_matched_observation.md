# IV Difficulties and challenges of observational studies > Rosenbaum-Style p-Values for Matched Observational Studies with Unmeasured Confounding

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 283-283. Cite as [Ding/122_rosenbaum_style_p_values_for_matched_observation.md p.N].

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
