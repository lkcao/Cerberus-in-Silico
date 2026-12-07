# IV Difficulties and challenges of observational studies > Difficulties of Unconfoundedness in Observational Studies for Causal Effects > Some basics of the causal diagram

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 245-246. Cite as [Ding/106_some_basics_of_the_causal_diagram.md p.N].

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

<!-- p.246 -->
22016 Difficulties of Unconfoundedness in Observational Studies for Causal Effects
If we have a causal diagram
X

&
U

x
Z
/ Y
we can read it as the following data-generating process:









X ∼FX(x),
U ∼FU(u),
Z = fZ(X, U, εZ),
Y (z) = fY (X, U, z, εY (z)),
where εZ
εY (z) for both z = 0, 1. We can easily read from the equations
that Z
Y (z) | (X, U) but Z / Y (z) | X, i.e., the unconfoundedness assump-
tion holds conditional on (X, U) but does not hold conditional on X only.
In this case, U is an unmeasured confounder. In this diagram, U is called an
unmeasured confounder.
16.2
Assessing the unconfoundedness assumption
The unconfoundedness assumption
Z
Y (1) | X,
Z
Y (0) | X
implies that
pr{Y (1) | Z = 1, X}
=
pr{Y (1) | Z = 0, X},
pr{Y (0) | Z = 1, X}
=
pr{Y (0) | Z = 0, X}.
So the unconfoundedness assumption basically requires that the counter-
factual distribution pr{Y (1) | Z = 0, X} equals the observed distribution
pr{Y (1) | Z = 1, X}, and the counterfactual distribution pr{Y (0) | Z = 1, X}
equals the observed distribution pr{Y (0) | Z = 0, X}. Because the coun-
terfactual distributions are not directly identifiable from the data, the un-
confoundedness assumption is fundamentally untestable without additional
assumptions. I will discuss two strategies to assess the unconfoundedness as-
sumption. Here, “assess” is a weaker notion than “test”. The former is referred
to as supplementary analysis that supports or undermines the initial analysis,
but the latter is referred to as formal statistical testing.
