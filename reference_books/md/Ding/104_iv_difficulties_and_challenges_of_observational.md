# IV Difficulties and challenges of observational studies

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 243-245. Cite as [Ding/104_iv_difficulties_and_challenges_of_observational.md p.N].

<!-- p.243 -->
Part IV
Difficulties and challenges
of observational studies

<!-- p.244 -->

<!-- p.245 -->
16
Difficulties of Unconfoundedness in
Observational Studies for Causal Effects
Part III of this book discusses causal inference with observational studies
under two assumptions: unconfoundedness and overlap. Both are strong as-
sumptions and are likely to be violated in practice. This chapter will discuss
the difficulties of the unconfoundedness assumption. Chapters 17–19 will dis-
cuss various strategies for sensitivity analysis in observational studies with
unmeasured confounding. Chapter 20 will discuss the difficulties of the over-
lap assumption.
16.1
Some basics of the causal diagram
Pearl (1995) introduced the causal diagram as a powerful tool for causal infer-
ence in empirical research. Pearl (2000) is a textbook on the causal diagram.
Here I introduce the causal diagram as an intuitive tool for illustrating the
causal relationships among variables.
For example, if we have the causal diagram
X
~
 
Z
/ Y
and focus on the causal effect of Z on Y , we can read it as the following
data-generating process:





X ∼FX(x),
Z = fZ(X, εZ),
Y (z) = fY (X, z, εY (z)),
where εZ
εY (z) for both z = 0, 1. In the above, covariates X are generated
from a distribution FX(x), the treatment assignment is a function of X with
a random error term εZ, and the potential outcome Y (z) is a function of X,
z and a random error term εY (z). We can easily read from the equations that
Z
Y (z) | X, i.e., the unconfoundedness assumption holds.
219
