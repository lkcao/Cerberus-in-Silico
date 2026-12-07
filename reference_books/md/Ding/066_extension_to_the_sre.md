# II Randomized experiments > Bridging Finite and Super Population Causal Inference > Extension to the SRE

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 159-160. Cite as [Ding/066_extension_to_the_sre.md p.N].

<!-- p.159 -->
9.3 Extension to the SRE
133
> ## bias
> mean(res[1, ])
[1]
-0.0001247585
> ## empirical
standard
deviation
> sd(res[1, ])
[1]
0.1507773
> ## estimated
EHW
standard
error
> mean(res[2, ])
[1]
0.1388657
> ## coverage
based on EHW
standard
error
> mean ((res[1, ] -1.96*res[2, ])*(res[1, ]+1.96*res[2, ]) <=0)
[1] 0.927
> ## estimated
super
population
standard
error
> mean(res[3, ])
[1]
0.1531519
> ## coverage
based on population
standard
error
> mean ((res[1, ] -1.96*res[3, ])*(res[1, ]+1.96*res[3, ]) <=0)
[1] 0.9525
9.3
Extension to the SRE
We can extend the discussion in Section 9.1 to the SRE since it is equivalent to
independent CREs within strata. The notation below will be slightly different
from that in Chapter 5.
Assume that
{Zi, Yi(1), Yi(0), Xi}
IID
∼{Z, Y (1), Y (0), X}.
With a discrete covariate Xi ∈{1, . . . , K}, we can formulate the SRE as
below.
Definition 9.4 (SRE under the super population framework) We have
Z
{Y (1), Y (0)} | X.
Under Definition 9.4, the conditional average causal effect can be rewritten
as
τ[k]
=
E{Y (1) −Y (0) | X = k}
=
E(Y | Z = 1, X = k) −E(Y | Z = 0, X = k),

<!-- p.160 -->
134
9 Bridging finite and super population causal inference
so the average causal effect can be rewritten as
τ
=
E{Y (1) −Y (0)}
=
K
X
k=1
pr(X = k)E{Y (1) −Y (0) | X = k}
=
K
X
k=1
pr(X = k)τ[k].
The discussion in Section 9.1 holds within all strata, so we can derive the
superpopulation analog for the SRE. When there are more than two treatment
and control units within each stratum, we can use ˆVS as the variance estimator
for var(ˆτS).
We will see the exact form of Definition 9.4 in Part III later.
9.4
Homework Problems
9.1
OLS decomposition of the observed outcome under the CRE
Based on (9.2) and (9.3), show that the OLS decomposition of the observed
outcome on the treatment, covariates, and their interaction is
Y = α0 + αZZ + αT
XX + αT
ZXXZ + ε
where
α0 = γ0,
αZ = γ1 −γ0,
αX = β0,
αZX = β1 −β0
and
ε = Zε(1) + (1 −Z)ε(0).
That is,
(α0, αZ, αX, αZX) = arg
min
a0,aZ,aX,aZX E(Y −a0 −aZZ −aT
XX −aT
ZXXZ)2.
9.2
Variance estimation of Lin (2013)’s estimator under the super population
framework
Under the super population framework, simulate {Xi, Zi, Yi(1), Yi(0)}n
i=1 with
β1 ̸= β0 in (9.2) and (9.3). Calculate Lin (2013)’s estimator in each simulated
dataset. Compare the true variance and the following estimated variances:
1.
the EHW robust variance estimator;
2.
the EHW robust variance estimator with the correction term de-
fined in (9.4);
