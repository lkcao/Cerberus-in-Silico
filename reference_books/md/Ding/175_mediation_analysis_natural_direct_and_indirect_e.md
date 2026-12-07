# VI Causal Mechanisms with Post-Treatment Variables > Mediation Analysis: Natural Direct and Indirect Effects

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 391-391. Cite as [Ding/175_mediation_analysis_natural_direct_and_indirect_e.md p.N].

<!-- p.391 -->
27
Mediation Analysis: Natural Direct and
Indirect Effects
With an intermediate variable M between the treatment Z and outcome Y ,
the causal effects within principal strata defined by U = {M(1), M(0)} can
assess the treatment effect heterogeneity across latent groups U. When M
is indeed on the causal pathway from Z to Y , causal effects within some
principal strata, τ(1, 1) and τ(0, 0), can give information about the direct
effect of Z on Y . However, these direct effects are only for two latent groups.
The causal effects within the other two principal strata, τ(1, 0) and τ(0, 1),
contain both direct and indirect effects. Fundamentally, principal stratification
does not provide any information about the indirect effect of Z on Y through
M because it does not even assume that M can be intervened.
In the above discussion, I use the notions of “direct effect” and “indirect
effect” in a casual way. When M lies on the pathway from Z to Y , researchers
often want to assess the extent to which the effect of Z on Y is through M
and the extent to which the effect is through other pathways. This is called
mediation analysis. It is the topic of this chapter.
27.1
Motivating Examples
In mediation analysis, we have a treatment Z, an outcome Y , a mediator M,
and some background covariates X. Figure 27.1 illustrates their relationship.
Below we give some concrete examples.
X
x

'
Z
/
7
M
/ Y
FIGURE 27.1: Causal diagram for mediation analysis
365
