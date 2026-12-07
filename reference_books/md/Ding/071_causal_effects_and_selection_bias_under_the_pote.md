# III Observational studies > Observational Studies, Selection Bias, and Nonparametric Identification of Causal Effects > Causal effects and selection bias under the potential outcomes framework

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 167-168. Cite as [Ding/071_causal_effects_and_selection_bias_under_the_pote.md p.N].

<!-- p.167 -->
10.2 Causal effects and selection bias under the potential outcomes framework 141
10.2
Causal effects and selection bias under the potential
outcomes framework
For unit i (i = 1, . . . , n), we have pretreatment covariates Xi, a binary treat-
ment indicator Zi, and an observed outcome Yi with two potential outcomes
Yi(1) and Yi(0) under the treatment and control, respectively. For simplicity,
we assume
{Xi, Zi, Yi(1), Yi(0)}n
i=1
IID
∼{X, Z, Y (1), Y (0)}.
So we can drop the subscript i for quantities of this population. The causal
effects of interest are the average causal effect
τ = E{Y (1) −Y (0)},
the average causal effect on the treated units
τT = E{Y (1) −Y (0) | Z = 1},
and the average causal effect on the control units:
τC = E{Y (1) −Y (0) | Z = 0}.
By the linearity of the expectation, we have
τT
=
E{Y (1) | Z = 1} −E{Y (0) | Z = 1}
=
E(Y | Z = 1) −E{Y (0) | Z = 1}
and
τC
=
E{Y (1) | Z = 0} −E{Y (0) | Z = 0}
=
E{Y (1) | Z = 0} −E(Y | Z = 0).
In the above two formulas of τT and τC, the quantities E(Y | Z = 1) and
E(Y | Z = 0) are directly estimable from the data, but the quantities E{Y (0) |
Z = 1} and E{Y (1) | Z = 0} are not. The latter two are counterfactuals
because they are the means of the potential outcomes corresponding to the
treatment level that is the opposite of the actual received treatment.
The simple difference in means, also known as the prima facie2 causal
effect,
τPF
=
E(Y | Z = 1) −E(Y | Z = 0)
=
E{Y (1) | Z = 1} −E{Y (0) | Z = 0}
2It is a Latin phrase, which means “based on the first impression” or “accepted as correct
until proved otherwise.” Holland (1986) used this phrase.

<!-- p.168 -->
142
10 Observational Studies
is generally biased for the causal effects defined above. For example,
τPF −τT = E{Y (0) | Z = 1} −E{Y (0) | Z = 0}
and
τPF −τC = E{Y (1) | Z = 1} −E{Y (1) | Z = 0}
are not zero in general, and they quantify the selection bias. They measure
the differences in the means of the potential outcomes across the treatment
and control groups.
Why is randomization so important? Rubin (1978) first used potential
outcomes to quantify the benefit of randomization. We have used the fact in
Chapter 9 that
Z
{Y (1), Y (0)}
(10.1)
in the CRE, which implies that the selection bias terms are both zero:
τPF −τT = E{Y (0) | Z = 1} −E{Y (0) | Z = 0} = 0
and
τPF −τC = E{Y (1) | Z = 1} −E{Y (1) | Z = 0} = 0.
So under the CRE in (10.1), we have
τ = τT = τC = τPF.
(10.2)
From the above discussion, the fundamental benefit of randomization is to
balance the distributions of the potential outcomes across the treatment and
control groups. This is a much stronger guarantee than balancing the distri-
butions of the observed covariates.
Without randomization, the selection bias terms can be arbitrarily large,
especially for unbounded outcomes. This highlights the fundamental difficulty
of causal inference with observational studies.
10.3
Sufficient conditions for nonparametric identifica-
tion of causal effects
10.3.1
Identification
Causal inference with observational studies is challenging. It relies on strong
assumptions. A strategy is to use the information from the pretreatment co-
variates and assume that conditioning on the observed covariates X, the se-
lection bias terms are zero, that is,
E{Y (0) | Z = 1, X}
=
E{Y (0) | Z = 0, X},
(10.3)
E{Y (1) | Z = 1, X}
=
E{Y (1) | Z = 0, X}.
(10.4)
