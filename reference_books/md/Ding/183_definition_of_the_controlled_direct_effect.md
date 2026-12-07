# VI Causal Mechanisms with Post-Treatment Variables > Controlled Direct Effect > Definition of the controlled direct effect

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 407-407. Cite as [Ding/183_definition_of_the_controlled_direct_effect.md p.N].

<!-- p.407 -->
28
Controlled Direct Effect
The formulation of mediation analysis in Chapter 27 relies on the nested po-
tential outcomes, and fundamentally, some nested potential outcomes are not
observable in any physical experiments. If we stick to the Popperian philosophy
of science reviewed in Chapter 27.2.2, we should only define causal parame-
ters in terms of quantities that are observable under some experiments. This
chapter discusses an alternative view of causal inference with an intermediate
variable. In this view, we only define the direct effect but can not define the
indirect effect.
28.1
Definition of the controlled direct effect
We view Z and M as two treatment factors that can be manipulated, and
define potential outcomes Y (z, m) for z = 0, 1 and m ∈M. Based on these
potential outcomes, we can define the controlled direct effect (CDE) below.
Definition 28.1 (CDE) Define
cde(m) = E{Y (1, m) −Y (0, m)}.
By definition, cde(m) is the average causal effect of the treatment if
the intermediate variable is fixed at m. The parameter cde(m) can capture
the direct effect of the treatment holding the mediator at m. However, this
formulation cannot capture the indirect effect. In particular, the parameter
E{Y (z, 1) −Y (z, 0)} only measures the effect of the mediator on the outcome
holding the treatment at z. This is not a meaningful definition of the indirect
effect.
28.2
Identification and estimation of the controlled di-
rect effect
To identify cde(m), we need the following assumption, which requires that Z
and M are jointly randomized given X.
381
