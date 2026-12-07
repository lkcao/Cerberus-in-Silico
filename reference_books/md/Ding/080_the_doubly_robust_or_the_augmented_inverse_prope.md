# III Observational studies > The Doubly Robust or the Augmented Inverse Propensity Score Weighting Estimator for the Average Causal Effect

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 195-196. Cite as [Ding/080_the_doubly_robust_or_the_augmented_inverse_prope.md p.N].

<!-- p.195 -->
12
The Doubly Robust or the Augmented
Inverse Propensity Score Weighting
Estimator for the Average Causal Effect
Under ignorability Z
{Y (1), Y (0)} | X and overlap 0 < e(X) < 1, Chapter
11 has shown two identification formulas of the average causal effect τ =
E{Y (1) −Y (0)}. First, the outcome regression formula is
τ = E{µ1(X)} −E{µ0(X)}
(12.1)
where
µ1(X)
=
E{Y (1) | X} = E(Y | Z = 1, X),
µ0(X)
=
E{Y (0) | X} = E(Y | Z = 0, X)
are the two conditional mean functions of the outcome given covariates under
the treatment and control, respectively. Second, the IPW formula is
τ = E
 ZY
e(X)

−E
(1 −Z)Y
1 −e(X)

(12.2)
where
e(X) = pr(Z = 1 | X)
is the propensity score introduced in Chapter 11.
The outcome regression estimator requires fitting a model for the outcome
given the treatment and covariates. It is consistent if the outcome model
is correctly specified. The IPW estimator requires fitting a model for the
treatment given the covariates. It is consistent if the propensity score model
is correctly specified.
Mathematically, we have many combinations of (12.1) and (12.2) that lead
to different identification formulas of the average causal effect. Below I will dis-
cuss a particular combination that has appealing theoretical properties. This
combination motivates an estimator that is consistent if either the propensity
score or the outcome model is correctly specified. It is called the doubly robust
estimator, championed by James Robins (Scharfstein et al., 1999; Bang and
Robins, 2005).
169

<!-- p.196 -->
170
12 Doubly Robust Estimator
12.1
The doubly robust estimator
12.1.1
Population version
We posit a model for the conditional means of the outcome µ1(X, β1) and
µ0(X, β0), indexed by the parameters β1 and β0. For example, if the condi-
tional means are linear or logistic under the working model, then the param-
eters are just the regression coefficients. If the outcome model is correctly
specified, then µ1(X, β1) = µ1(X) and µ0(X, β0) = µ0(X). We posit a work-
ing model for the propensity score e(X, α), indexed by the parameter α. For
example, if the working model is logistic, then α is the regression coefficient.
If the propensity score model is correctly specified, then e(X, α) = e(X). In
practice, both models may be misspecified. Sometimes, we call them working
models due to the possibility of misspecification.
Define
˜µdr
1
=
E
Z{Y −µ1(X, β1)}
e(X, α)
+ µ1(X, β1)

,
(12.3)
˜µdr
0
=
E
(1 −Z){Y −µ0(X, β0)}
1 −e(X, α)
+ µ0(X, β0)

,
(12.4)
which can also be written as
˜µdr
1
=
E

ZY
e(X, α) −Z −e(X, α)
e(X, α)
µ1(X, β1)

,
(12.5)
˜µdr
0
=
E
 (1 −Z)Y
1 −e(X, α) −e(X, α) −Z
1 −e(X, α) µ0(X, β0)

.
(12.6)
The formulas in (12.3) and (12.4) augment the outcome regression estima-
tor by inverse propensity score weighting terms of the residuals. The formulas
in (12.5) and (12.6) augment the IPW estimator by the imputed outcomes. For
this reason, the doubly robust estimator is also called the augmented inverse
propensity score weighting (AIPW) estimator.
The augmentation strengthens the theoretical properties in the following
sense.
Theorem 12.1 Assume ignorability Z
{Y (1), Y (0)} | X and overlap 0 <
e(X) < 1.
1. If either e(X, α) = e(X) or µ1(X, β1) = µ1(X), then ˜µdr
1
=
E{Y (1)}.
2. If either e(X, α) = e(X) or µ0(X, β0) = µ0(X), then ˜µdr
0
=
E{Y (0)}.
3. If either e(X, α) = e(X) or {µ1(X, β1) = µ1(X), µ0(X, β0) =
µ0(X)}, then ˜µdr
1 −˜µdr
0 = τ.
