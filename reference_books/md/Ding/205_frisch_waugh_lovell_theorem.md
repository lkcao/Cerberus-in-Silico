# VII Appendices > Linear and Logistic Regressions > Frisch–Waugh–Lovell Theorem

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 449-450. Cite as [Ding/205_frisch_waugh_lovell_theorem.md p.N].

<!-- p.449 -->
B.3 Frisch–Waugh–Lovell Theorem
423
we can write the OLS coefficient as
ˆβ = (XTX)−1XTY
and the fitted vector as
ˆY = X ˆβ = X(XTX)−1XTY.
Define the hat matrix as
H = X(XTX)−1XT.
Then we also have ˆY = HY , justifying the name “hat matrix.” The diagonal
elements of H, hii’s, are often called the leverage scores.
Assuming finite fourth moments of (x, y), we can use the law of large
numbers and the CLT to show that
√n(ˆβ −β) →N(0, V )
in distribution with V = B−1MB−1, where B = E(xxT) and M = E(ε2xxT).
So a moment estimator for the asymptotic variance of ˆβ is
ˆVehw = n−1
 
n−1
n
X
i=1
xixT
i
!−1  
n−1
n
X
i=1
ˆε2
i xixT
i
!  
n−1
n
X
i=1
xixT
i
!−1
, (B.3)
which is called the Eicker–Huber–White (EHW) robust covariance estimator
(Eicker, 1967; Huber, 1967; White, 1980). We can show that n ˆVehw →V in
probability. Based on ˆβ and ˆVehw, we can make inference about the population
OLS coefficient β.
There are many variants of the EHW robust covariance estimator based
on the leverage scores (Long and Ervin, 2000). In particular, the HC1 variant
modifies ˆε2
i to ˆε2
i /(n−p), the HC2 variant modifies ˆε2
i to ˆε2
i /(1−hii), and the
HC3 variant modifies ˆε2
i to ˆε2
i /(1 −hii)2, in the definition of ˆVehw.
B.3
Frisch–Waugh–Lovell Theorem
The Frisch–Waugh–Lovell (FWL) theorem has two versions: one at the popu-
lation level and the other at the sample level. It reduces multivariate OLS to
univariate OLS and therefore facilitates the understanding and calculation of
the OLS coefficients. Below I will present special cases of the FWL theorem
which are enough for this book.
Theorem B.1 (population FWL) The coefficient of x1 in the OLS fit of
y on (x1, x2, . . . , xp) equals the coefficient of ˜x1 in the OLS fit of y or ˜y on
˜x1, where ˜y is the residual from the OLS fit of y on (x2, . . . , xp) and ˜x1 is the
residual from the OLS fit of x1 on (x2, . . . , xp).

<!-- p.450 -->
424
B Linear and Logistic Regressions
In Theorem B.1, residualizing x1 is crucial but residualizing y is not.
Theorem B.2 (sample FWL) With data (Y, X1, X2, . . . , Xp) containing
column vectors, the coefficient of X1 in the OLS fit of Y on (X1, X2, . . . , Xp)
equals the coefficient of ˜X1 in the OLS fit of Y or ˜Y on ˜X1, where ˜Y is the
residual vector from the OLS fit of Y on (X2, . . . , Xp) and ˜X1 is the residual
vector from the OLS fit of X1 on (X2, . . . , Xp).
Again, in Theorem B.2, residualizing X1 is crucial but residualizing Y is
not. Ding (2021) gives more numerical properties related to the sample FWL
theorem.
B.4
Linear model
Sometimes, we impose a stronger model assumption which requires the con-
ditional mean of y given x is linear:
E(y | x) = xTβ
or, equivalently,
y = xTβ + ε
with
E(ε | x) = 0,
which is called the restricted mean model. Under this model, the population
OLS coefficient is the true parameter of interest:

E(xxT)
	−1 E(xy) =

E(xxT)
	−1 E {xE(y | x)}
=

E(xxT)
	−1 E(xxTβ)
= β.
Moreover, the population OLS coefficient does not depend on the distribution
of x. The asymptotic inference in Section B.1 applies to this model too.
In the special case with var(ε | x) = σ2, the asymptotic variance of the
OLS coefficient reduces to
V = σ2{E(xxT)}−1
so a simpler moment estimator for the asymptotic variance of ˆβ is
ˆVols = ˆσ2
 n
X
i=1
xixT
i
!−1
(B.4)
where ˆσ2 = (n−p)−1 Pn
i=1 ˆε2
i is an unbiased estimator for σ2, recalling that n
