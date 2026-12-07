# V Instrumental variables > An Econometric Perspective of the Instrumental Variable > The Just-Identified Case

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 346-347. Cite as [Ding/149_the_just_identified_case.md p.N].

<!-- p.346 -->
320
23 An Econometric Perspective of the Instrumental Variable
The mathematical requirement (23.3) seems simple. However, it is a
key challenge in empirical research to find such a variable Z that satisfies
(23.3). Since the condition (23.3) involves the unobservable ε, it is generally
untestable.
23.4
The Just-Identified Case
We first consider the case in which Z and D have the same dimension and
E(ZDT) has full rank. The condition E(εZ) = 0 implies that
E{Z(Y −DTβ)} = 0.
Solve the linear equations to obtain
E(ZY ) = E(ZDT)β =⇒β = E(ZDT)−1E(ZY )
if E(ZDT) is not degenerate. The OLS is a special case if E(εD) = 0, i.e., D
acts as an IV for itself. The resulting moment estimator is
ˆβiv =
 n
X
i=1
ZiDT
i
!−1
n
X
i=1
ZiYi.
(23.4)
It can be insightful to work out the details for the case with a scalar D
and Z. See Example 23.7 below.
Example 23.7 In the simple case with an intercept and scalar D and Z, we
have the model
 Y = α + βD + ε,
E(ε) = 0,
cov(ε, Z) = 0,
Under this model, we have
cov(Z, Y ) = βcov(Z, D)
which implies
β = cov(Z, Y )
cov(Z, D).
Standardize the numerator and denominator by var(Z) to obtain
β = cov(Z, Y )/var(Z)
cov(Z, D)/var(Z),
which equals the ratio between the coefficients of Z in the OLS fits of Y and D

<!-- p.347 -->
23.5 The Over-Identified Case
321
on Z. If Z is binary, these coefficients are differences in means (see Problem
B.2), and β reduces to
β = E(Y | Z = 1) −E(Y | Z = 0)
E(D | Z = 1) −E(D | Z = 0).
This is identical to the identification formula in Theorem 21.1. That is, with
a binary IV Z and a binary treatment D, the IV estimator recovers the CACE
under the potential outcomes framework. This is a key result in Imbens and
Angrist (1994) and Angrist et al. (1996).
23.5
The Over-Identified Case
The discussion in Section 23.4 focuses on the just-identified case. When Z
has a lower dimension than D and E(ZDT) does not have full column rank,
the equation E(ZY ) = E(ZDT)β has infinitely many solutions. This is the
under-identified case in which the coefficient β cannot be uniquely determined
even with Z. It is a challenging case beyond the scope of this book. To ensure
identifiability, we need at least as many IVs as the endogenous regressors.
When Z has a higher dimension than D and E(ZDT) has full column rank,
we have many ways to determine β from E(ZY ) = E(ZDT)β. What is more,
the sample analog
n−1
n
X
i=1
ZiYi = n−1
n
X
i=1
ZiDT
i β
may not have any solution because the number of equations is larger than the
number of unknown parameters.
A computational trick for the over-identified case is the two-stage least
squares (TSLS) estimator (Theil, 1953; Basmann, 1957). It is a clever compu-
tational trick, which has two steps.
Definition 23.3 (Two-stage least squares) Define the TSLS estimator of
the coefficient of D with Z being the IV as follows.
1. Run OLS of D on Z, and obtain the fitted value ˆDi (i =
1, . . . , n). If Di is a vector, then we need to run component-wise
OLS to obtain ˆDi. Put the fitted vectors in a matrix ˆD with rows
ˆDT
i ;
2. Run OLS of Y on ˆD, and obtain the coefficient ˆβtsls.
