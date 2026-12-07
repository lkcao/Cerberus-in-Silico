# VI Causal Mechanisms with Post-Treatment Variables > Principal Stratification > Conditioning on the Potential Values of the Post-Treatment Variable

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 378-379. Cite as [Ding/170_conditioning_on_the_potential_values_of_the_post.md p.N].

<!-- p.378 -->
352
26 Principal Stratification
26.3
Conditioning on the Potential Values of the Post-
Treatment Variable
Frangakis and Rubin (2002) proposed to condition on the joint potential value
of the post-treatment variable U = {M(1), M(0)} and compare
pr{Y (1) | M(1) = m1, M(0) = m0}
and
pr{Y (0) | M(1) = m1, M(0) = m0}
for some (m1, m0). This is a comparison of the potential outcomes under
treatment and control for the same subset of units with M(1) = m1 and
M(0) = m0. Frangakis and Rubin (2002) called this strategy principal strat-
ification, viewing {M(1), M(0)} as a pre-treatment covariate. Based on this
idea, we can define
τ(m1, m0) = E{Y (1) −Y (0) | M(1) = m1, M(0) = m0}
as the principal stratification average causal effect for the subgroup with
M(1) = m1, M(0) = m0. For a binary M, we have four subgroups







τ(1, 1)
=
E{Y (1) −Y (0) | M(1) = 1, M(0) = 1},
τ(1, 0)
=
E{Y (1) −Y (0) | M(1) = 1, M(0) = 0},
τ(0, 1)
=
E{Y (1) −Y (0) | M(1) = 0, M(0) = 1},
τ(0, 0)
=
E{Y (1) −Y (0) | M(1) = 0, M(0) = 0}.
(26.3)
Since {M(1), M(0)} is unaffected by the treatment, it is a covariate so
τ(m1, m0) is a subgroup causal effect. For subgroups with M(1) = M(0), the
treatment does not change the intermediate variable, so τ(1, 1) and τ(0, 0)
measure the dissociative effects. For other subgroups with m1 ̸= m0, the prin-
cipal stratification average causal effects τ(m1, m0) measure the associative
effects. The terminology is from Frangakis and Rubin (2002), which does not
assume that M is on the causal pathway from Z to Y . When we have Figure
26.1(a), we can interpret the dissociative effects as direct effects of Z on Y
that act independent of M, although we cannot simply interpret the associa-
tive effects as direct or indirect effects of Z on Y .
Example 26.1 (noncompliance) With noncompliance, (26.3) consists of
the average causal effects for always takers, compliers, defiers, and never tak-
ers (Imbens and Angrist, 1994; Angrist et al., 1996).
Example 26.2 (truncation by death) Because the outcome is well-defined
only if the patient survives, three subgroup causal effects in (26.3) are not
meaningful, and the only well-defined subgroup effect is
τ(1, 1) = E{Y (1) −Y (0) | M(1) = 1, M(0) = 1}.
(26.4)

<!-- p.379 -->
26.4 Statistical Inference and Its Difficulty
353
It is called the survivor average causal effect (Rubin, 2006a). It is the aver-
age causal effect of the treatment on the outcome for those units who survive
regardless of the treatment status.
Example 26.3 (unemployment) The unemployment problem is isomor-
phic to the truncation-by-death problem because the wage is well-defined only
if the unit is employed in the first place. Therefore, the only well-defined sub-
group effect is (26.4), the employed average causal effect. Previously, Heckman
(1979) proposed a model, now called the Heckman Selection Model, to deal with
unemployment in modeling the wage, viewing the wages of those unemployed
as missing values2. However, Zhang and Rubin (2003) and Zhang et al. (2009)
argued that τ(1, 1) is a more meaningful quantity under the potential outcomes
framework.
Example 26.4 (surrogate endpoint) Intuitively, we want to assess the ef-
fect of the treatment on the outcome via the effect of the treatment on the
surrogate endpoint. Therefore, a good surrogate endpoint should satisfy two
conditions: first, if the treatment does not affect the surrogate, then it does
not affect the outcome either; second, if the treatment affects the surrogate,
then it affects the outcome too. The first condition is called the “causal ne-
cessity” by Frangakis and Rubin (2002), and the second condition is called
the “causal sufficiency” by Gilbert and Hudgens (2008). Based on (26.3) for
a binary surrogate endpoint, causal necessity requires that τ(1, 1) and τ(0, 0)
are zero, and causal sufficiency requires that τ(1, 0) and τ(0, 1) are not zero.
26.4
Statistical Inference and Its Difficulty
In Example 26.1, if we have randomization, monotonicity, and exclusion re-
striction, then we can identify the complier average causal effect τ(1, 0). This
is the key result derived in Chapter 21.
However, in other examples, we cannot impose the exclusion restriction
assumption. For instance, τ(1, 1) is the main parameter of interest in Examples
26.2 and 26.3, and τ(1, 1) and τ(0, 0) are both of interest in Example 26.4.
2Heckman won the Nobel prize of economics in 2000 “for his development of theory
and methods for analyzing selective samples.” His model contains two stages. First, the
employment status is determined by a latent linear model
Mi = 1(XT
i β + ui ≥0).
Second, the latent log wage is determined by a linear model
Y ∗
i = WT
i γ + vi
and Y ∗
i is observed as Yi only if Mi = 1. In his two-stage model, the covariates Xi and Wi
may differ, and the errors (ui, vi) are correlated bivariate Normal.
