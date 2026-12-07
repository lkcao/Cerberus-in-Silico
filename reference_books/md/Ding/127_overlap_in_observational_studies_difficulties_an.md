# IV Difficulties and challenges of observational studies > Overlap in Observational Studies: Difficulties and Opportunities

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 293-293. Cite as [Ding/127_overlap_in_observational_studies_difficulties_an.md p.N].

<!-- p.293 -->
20
Overlap in Observational Studies:
Difficulties and Opportunities
20.1
Implications of overlap
In Part III of this book, causal inference with observational studies relies on
two critical assumptions: ignorability
Z
{Y (1), Y (0)} | X
and overlap
0 < e(X) < 1.
D’Amour et al. (2021) pointed out the tension between these two assump-
tions: typically, more covariates make the ignorability assumption more plau-
sible (ignoring M-bias discussed in Chapter 16.3.1), but more covariates make
the overlap assumption less plausible because the treatment becomes more
predictable given more covariates.
If some units have e(X) = 0 or e(X) = 1, then we have philosophic
difficulty in thinking about the counterfactual potential outcomes (King and
Zeng, 2006). In particular, if a unit deterministically receives the treatment,
then it may not be meaningful to conceive its potential outcome under the
control; if a unit deterministically receives the control, then it may not be
meaningful to conceive its potential outcome under the treatment. Even if the
true propensity score is not exactly 0 or 1, the estimated propensity score can
be very close to 0 or 1 in finite samples, which makes the estimators based on
IPW numerically unstable. I have discussed this issue in Chapter 11.
Many statistical analyses in fact require a strict version of overlap:
Assumption 20.1 (strict overlap) η ≤e(X) ≤1−η for some η ∈(0, 1/2).
However, D’Amour et al. (2021, Corollary 1) showed that Assumption
20.1 has very strong implications when the number of covariates is large. For
simplicity, I present only one of their results. Let Xk (k = 1, . . . , p) be the kth
component of the covariate X = (X1, . . . , Xp), and
e = pr(Z = 1)
be the proportion of the treated units.
267
