# VI Causal Mechanisms with Post-Treatment Variables > Principal Stratification > The Problem of Conditioning on the Post-Treatment Variable

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 376-378. Cite as [Ding/169_the_problem_of_conditioning_on_the_post_treatmen.md p.N].

<!-- p.376 -->
350
26 Principal Stratification
after the treatment and is related to the outcome. It is possible that M is on
the causal pathway from Z to Y . Figure 26.1(a) illustrates this mechanism.
Example 26.1 corresponds to Figure 26.1(a). It is also possible that M is not
on the causal pathway from Z to Y . Figure 26.1(b) illustrates this mechanism.
Examples 26.2 and 26.3 correspond to Figure 26.1(b). Example 26.4 can cor-
respond to Figure 26.1(a) or (b), depending on the choice of the surrogate
endpoint.
U
~

Z
/
6
M
/ Y
(a) M is on the causal pathway from Z to Y , with Z randomized and U representing
unmeasured confounding
U
~

Z
/
6
M
Y
(b) M is not on the causal pathway from Z to Y , with Z randomized and U repre-
senting unmeasured confounding
FIGURE 26.1: Causal diagrams with a post-treatment variable M
In practice, the underlying causal diagrams can be much more complex
than those in Figure 26.1. This chapter follows Frangakis and Rubin (2002)’s
formulation which does not assume the underlying causal diagrams.
26.2
The
Problem
of
Conditioning
on
the
Post-
Treatment Variable
A naive method to deal with the post-treatment variable M is to condition
on its observed value as if it were a pretreatment covariate. However, M
is fundamentally different from X, because M is affected by the treatment
in general whereas X is not. It is also a “rule of thumb” that data analyzers
should not condition on any post-treatment variables in evaluating the average
causal effect of the treatment on the outcome (Cochran, 1957; Rosenbaum,
1984). Based on potential outcomes, Frangakis and Rubin (2002) gave the
following insightful explanation.

<!-- p.377 -->
26.3 The Problem of Conditioning on the Post-Treatment Variable
351
For simplicity, we focus on the CRE in this chapter.
Assumption 26.1 (CRE with an intermediate variable) We have
Z
{M(1), M(0), Y (1), Y (0), X}.
Conditioning on M = m, we compare
pr(Y | Z = 1, M = m)
(26.1)
and
pr(Y | Z = 0, M = m).
(26.2)
This comparison seems intuitive because it measures the difference in the
outcome distributions in the treated and control groups given the same value
of the post-treatment variable. When M is a pre-treatment covariate, this
comparison yields a reasonable subgroup effect. However, when M is a post-
treatment variable, the interpretation of this comparison is problematic. Under
Assumption 26.1, we can re-write the probabilities in (26.1) and (26.2) as
pr(Y | Z = 1, M = m)
=
pr{Y (1) | Z = 1, M(1) = m}
=
pr{Y (1) | M(1) = m}
and
pr(Y | Z = 0, M = m)
=
pr{Y (0) | Z = 0, M(0) = m}
=
pr{Y (0) | M(0) = m}.
Therefore, under CRE, comparing (26.1) and (26.2) is equivalent to comparing
the distributions of Y (1) and Y (0) for different subsets of units because the
units with M(1) = m are different from the units with M(0) = m if the Z
affects M. Consequently, the comparison conditioning on M = m does not
have a causal interpretation in general unless M(1) = M(0).1
Revisit Example 26.1. Comparing pr(Y | Z = 1, M = 1) and pr(Y |
Z = 0, M = 1) is equivalent to comparing the treated potential outcomes for
compliers and always-takers with the control potential outcomes for always-
takers, under the monotonicity assumption that M(1) ≥M(0). Part 3 of
Problem 22.8 has pointed out the drawbacks of this analysis.
Revisit Example 26.2. If the treatment improves the survival status, the
treatment can save more weak patients than the control. In this case, units
with M(1) = 1 are weaker than units with M(0) = 1, so the naive comparison
gives biased results that are in favor of the control.
1Based on the causal diagrams, we can reach the same conclusion. In Figure 26.1, even
though Z
U by randomization of Z, conditioning on M introduces the “collider bias” that
causes Z / U.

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
