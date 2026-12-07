# III Observational studies > The Average Causal Effect on the Treated Units and Other Estimands

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 207-207. Cite as [Ding/086_the_average_causal_effect_on_the_treated_units_a.md p.N].

<!-- p.207 -->
13
The Average Causal Effect on the Treated
Units and Other Estimands
Chapters 10–12 focused on the identification and estimation of the average
causal effect τ = E{Y (1) −Y (0)} under the ignorability and overlap as-
sumptions. Conceptually, it is straightforward to extend the discussion to the
average causal effects on the treated and control units:
τT
=
E{Y (1) −Y (0) | Z = 1},
τC
=
E{Y (1) −Y (0) | Z = 0}.
If τT and τC differ from τ, then the average causal effects are heterogeneous
across the treatment and control groups. Whether we should estimate τT, τC
or τ depends on the practical question of interest.
Because of the symmetry, this chapter focuses on τT. Chapter 13.4 also
discusses extensions to other estimands.
13.1
Nonparametric identification of τT
The average causal effect on the treated units equals
τT = E(Y | Z = 1) −E{Y (0) | Z = 1},
where the first term E(Y | Z = 1) is directly identifiable from the data and
the second term E{Y (0) | Z = 1} is counterfactual. The key assumption to
identify the second term is the following ignorability and overlap assumptions.
Assumption 13.1 Z
Y (0) | X and e(X) < 1.
Because the key is to identify E{Y (0) | Z = 1}, we only need the “one-
sided” ignorability and overlap assumptions. Under Assumption 13.1, we have
the following identification result for τT.
Theorem 13.1 Under Assumption 13.1, we have
E{Y (0) | Z = 1}
=
E {E(Y | Z = 0, X) | Z = 1}
=
Z
E(Y | Z = 0, X = x)f(x | Z = 1)dx.
181
