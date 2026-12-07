# V Instrumental variables > An Econometric Perspective of the Instrumental Variable > The Over-Identified Case

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 347-349. Cite as [Ding/150_the_over_identified_case.md p.N].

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

<!-- p.348 -->
322
23 An Econometric Perspective of the Instrumental Variable
To see why TSLS works, we need more algebra. Write it more explicitly as
ˆβtsls
=
 n
X
i=1
ˆDi ˆDT
i
!−1
n
X
i=1
ˆDiYi
(23.5)
=
 n
X
i=1
ˆDi ˆDT
i
!−1
n
X
i=1
ˆDi(DT
i β + εi)
=
 n
X
i=1
ˆDi ˆDT
i
!−1
n
X
i=1
ˆDiDT
i β +
 n
X
i=1
ˆDi ˆDT
i
!−1
n
X
i=1
ˆDiεi.
The first stage OLS fit ensures Di = ˆDi + ˇDi with orthogonal fitted values
and residuals, that is,
n
X
i=1
ˆDi ˇDT
i = 0
(23.6)
is a zero square matrix with the same dimension as Di. The orthogonality
(23.6) implies
n
X
i=1
ˆDiDT
i =
n
X
i=1
ˆDi ˆDT
i ,
which further implies that
ˆβtsls = β +
 n
X
i=1
ˆDi ˆDT
i
!−1
n
X
i=1
ˆDiεi.
(23.7)
The first stage OLS fit also ensures
ˆDi = ˆΓTZi
(23.8)
which implies that
ˆβtsls = β +
(
ˆΓT
 
n−1
n
X
i=1
ZiZT
i
!
ˆΓ
)−1
ˆΓT
 
n−1
n
X
i=1
Ziεi
!
.
(23.9)
Based on (23.9), we can see the consistency of the TSLS estimator by the law
of large numbers and the fact that the term n−1 Pn
i=1 Ziεi has probability
limit E(Zε) = 0. We can also use (23.9) to show that when Z and D have the
same dimension, ˆβtsls is numerically identical to ˆβiv defined in Section 23.4,
which is left as Problem 23.1.
Based on (23.7), we can obtain the standard error as follows. We first
obtain the residual ˆεi = Yi −ˆβT
tslsDi, and then obtain the robust variance
estimator as
ˆVtsls =
 n
X
i=1
ˆDi ˆDT
i
!−1  n
X
i=1
ˆε2
i ˆDi ˆDT
i
!  n
X
i=1
ˆDi ˆDT
i
!−1
.

<!-- p.349 -->
23.6 A Special Case: A Single IV for a Single Endogenous Treatment
323
Importantly, the ˆεi’s are not the residual from the second stage OLS Yi −
ˆβT
tsls ˆDi, so ˆVtsls differs from the robust variance estimator from the second
stage OLS.
23.6
A Special Case: A Single IV for a Single Endoge-
nous Treatment
This section focuses on a simple case with a single IV and a single endoge-
nous treatment. It has wide applications. Consider the following structural
equations:
 Yi = β0 + β1Di + βT
2Xi + εi,
Di = γ0 + γ1Zi + γT
2Xi + ε2i,
(23.10)
where Di is a scalar endogenous regressor representing the treatment variable
of interest (i.e., E(εiDi) ̸= 0), Zi is a scalar IV for Di (i.e., E(εiZi) = 0), and
Xi contains other exogenous regressors (i.e., E(εiXi) = 0). This is a special
case with D replaced by (1, D, X) and Z replaced by (1, Z, X).
23.6.1
Two-stage least squares
The TSLS estimator in Definition 23.3 simplifies to the following form.
Definition 23.4 (TSLS with a single endogenous regressor) Based on
(23.10), the TSLS estimator has the following two steps.
1. Run OLS of D on (1, Z, X), obtain the fitted values ˆDi (i =
1, . . . , n), and vectorize them as ˆD;
2. Run OLS of Y on (1, ˆD, X), and obtain the coefficient ˆβtsls,
and in particular, ˆβ1,tsls, the coefficient of ˆD.
23.6.2
Indirect least squares
The structural equation (23.10) implies
Yi
=
β0 + β1(γ0 + γ1Zi + γT
2Xi + ε2i) + βT
2Xi + εi
=
(β0 + β1γ0) + β1γ1Zi + (β2 + β1γ2)TXi + (εi + β1ε2i).
Define Γ0 = β0 + β1γ0, Γ1 = β1γ1, Γ2 = β2 + β1γ2, and ε1i = εi + β1ε2i. We
have the following equations
 Yi = Γ0 + Γ1Zi + ΓT
2Xi + ε1i,
Di = γ0 + γ1Zi + γT
2Xi + ε2i,
(23.11)
