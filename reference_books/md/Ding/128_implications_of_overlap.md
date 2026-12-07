# IV Difficulties and challenges of observational studies > Overlap in Observational Studies: Difficulties and Opportunities > Implications of overlap

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 293-295. Cite as [Ding/128_implications_of_overlap.md p.N].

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

<!-- p.294 -->
268
20 Overlap in Observational Studies: Difficulties and Opportunities
Theorem 20.1 Assumption 20.1 implies that η ≤e ≤1 −η and
p−1
p
X
k=1
E(Xk | Z = 1) −E(Xk | Z = 0)

≤
p−1/2C1/2 n
eλ1/2
1
+ (1 −e)λ1/2
0
o
,
(20.1)
where
C = (e −η)(1 −e −η)
e2(1 −e)2η(1 −η)
is a positive constant depending only on (e, η), and λ1 and λ0 are the maximum
eigenvalues of the covariance matrices cov(X | Z = 1) and cov(X | Z = 0),
respectively.
What is the order of the maximum eigenvalues in Theorem 20.1? D’Amour
et al. (2021) showed that it is usually smaller than O(p) unless the compo-
nents of X are highly correlated. If the components of X are highly correlated,
then some components are redundant after including other components. If the
components of X are not highly correlated, then the right-hand side converges
to zero. So the average difference in means of the covariates is close to zero,
that is, the treatment and control groups are nearly balanced in means av-
eraged over all dimensions of the covariates. Mathematically, the left-hand
side of (20.1) converging to zero rules out the possibility that all dimensions
of X have non-vanishing differences in means across the treatment and con-
trol groups. It is a strong requirement in observational studies with many
covariates.
20.1.1
Trimming in the presence of limited overlap
When Assumption 20.1 does not hold, it is common to trim the units based on
the estimated propensity scores (Crump et al., 2009; Yang and Ding, 2018b).
Trimming drops units within regions of little overlap, which changes the pop-
ulation and estimand. The restrictive implications of overlap in Assumption
20.1 suggest that trimming must be employed more often and one may need
to trim a large proportion of units to achieve desirable overlap in high dimen-
sions.
20.1.2
Outcome modeling in the presence of limited overlap
The somewhat negative results in D’Amour et al. (2021) also highlight the
limitation of focusing only on the propensity score in the presence of limited
overlap. This in some sense challenges Rubin (2008)’s view that “for objective
causal inference, design trumps analysis.” Rubin (2008) argued strongly for
the role of the “design” stage in observational studies. The “design” stage
focuses on the propensity score which may not satisfy the overlap condition
with many covariates.

<!-- p.295 -->
20.2 Causal inference with no overlap: regression discontinuity
269
With high dimensional covariates, outcome modeling becomes more im-
portant. In particular, if the outcome means only depend on a function of the
original covariates in that
E{Y (z) | X} = fz(r(X)),
(z = 0, 1)
then it suffices to control for r(X), a lower-dimensional summary of the orig-
inal covariates. See Problem 20.1 for more details. Due to the dimension re-
duction, the strict overlap condition on r(X) can be much weaker than the
strict overlap condition on X. This is conceptually straightforward, but the
corresponding theory and methods are missing.
20.2
Causal inference with no overlap: regression discon-
tinuity
Let us start from the simple case with a univariate X. An extreme treatment
assignment mechanism is a deterministic one:
Z = I(X ≥x0),
where x0 is a predetermined threshold. An interesting consequence of this
assignment is that the ignorability assumption holds automatically:
Z
{Y (1), Y (0)} | X
because Z is a deterministic function of X and a constant is independent of any
random variables. However, the overlap assumption is violated by definition:
e(X) = pr(Z = 1 | X) = 1(X ≥x0) =
(
1
if X ≥x0,
0
if X < x0.
So our analytic strategies discussed in Part IV are no longer applicable here.
We must change our perspective.
The discussion above seems contrived, with a deterministic treatment as-
signment. Interestingly, it has many applications in practice and is called
regression discontinuity. Below, I first review some canonical examples and
then give a mathematical formulation of this type of study.
20.2.1
Examples and graphical diagnostics
Example 20.1 Thistlethwaite and Campbell (1960) first proposed the idea of
regression-discontinuity analysis. Their motivating example was to study the
effect of students’ winning the Certificate of Merit on later career plans, where
