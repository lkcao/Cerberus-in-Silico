# VII Appendices

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 431-433. Cite as [Ding/193_vii_appendices.md p.N].

<!-- p.431 -->
Part VII
Appendices

<!-- p.432 -->

<!-- p.433 -->
A
Probability and Statistics
This book assumes that the readers have basic knowledge of probability theory
and statistical inference. Therefore, this chapter is not a comprehensive review
of probability and statistics. For easy reference, I review the key concepts that
are crucial for the main text.
A.1
Probability
A.1.1
Pearson correlation coefficient and squared multiple
correlation coefficient
For two random variables Y and X, define the Pearson correlation coefficient
as
ρY X =
cov(Y, X)
p
var(Y )var(X)
which measures the linear dependence of Y on X. The definition is symmetric
in Y and X in that
ρY X = ρXY .
With a random variable Y and a random vector X, define the squared
multiple correlation coefficient as
R2
Y X = corr2(Y, X) = cov(Y, X)cov(X)−1cov(X, Y )
var(Y )
where cov(Y, X) is a row vector and cov(X, Y ) is a column vector. It also
measures the linear dependence of Y on X. But this definition is not symmetric
in Y and X.
A.1.2
Multivariate Normal random vector
A multivariate Normal random vector N(µ, Σ) is determined by its mean
vector µ and covariance matrix Σ. Partition it into two parts:
 Y1
Y2

∼N
 µ1
µ2

,

Σ11
Σ12
Σ21
Σ22

.
407
