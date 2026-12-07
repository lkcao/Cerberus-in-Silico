# IV Difficulties and challenges of observational studies > Sensitivity Analysis for the Average Causal Effect with Unmeasured Confounding

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 273-273. Cite as [Ding/117_sensitivity_analysis_for_the_average_causal_effe.md p.N].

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
