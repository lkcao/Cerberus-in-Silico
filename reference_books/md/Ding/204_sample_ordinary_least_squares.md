# VII Appendices > Linear and Logistic Regressions > Sample ordinary least squares

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 448-449. Cite as [Ding/204_sample_ordinary_least_squares.md p.N].

<!-- p.448 -->
422
B Linear and Logistic Regressions
Example B.3 (univariate population OLS without an intercept) Without
intercept, we can define
γ = arg min
c
E{(y −cx)2}
which equals
γ = E(xy)
E(x2) .
When x has mean zero, γ equals the β in Example B.2.
We can also rewrite (B.1) as
y = xTβ + ε,
(B.2)
which holds by the definition of the population OLS coefficient and residual
without any modeling assumption. We call (B.2) the population OLS decom-
position.
B.2
Sample ordinary least squares
Based on data (xi, yi)n
i=1
IID
∼(x, y), we can easily obtain the moment estimator
for the population OLS coefficient
ˆβ =
 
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
xiyi
!
,
and the residuals ˆεi = yi −xT
i ˆβ. This is called the sample OLS or simply the
OLS. The OLS coefficient ˆβ minimizes the residual sum of squares
ˆβ = arg min
b
n−1
n
X
i=1
(yi −xT
i b)2,
so it must satisfy
n
X
i=1
xi(yi −xT
i ˆβ) = 0,
which is sometimes called the Normal equation. The fitted values, also called
the linear projections of yi on xi, equal
ˆyi = xT
i ˆβ
(i = 1, . . . , n).
Using the matrix notation
X =



xT
1
...
xT
n


,
Y =



y1
...
yn


,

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
