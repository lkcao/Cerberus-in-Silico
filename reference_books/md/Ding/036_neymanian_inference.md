# II Randomized experiments > Stratification and Post-Stratification in Randomized Experiments > Neymanian inference

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 92-98. Cite as [Ding/036_neymanian_inference.md p.N].

<!-- p.92 -->
66
5 Stratification and Post-Stratification
5.3
Neymanian inference
5.3.1
Point and interval estimation
Statistical inference for an SRE builds on the fact that it essentially consists of
K independent CREs. Based on this, we can extend Neyman (1923)’s results
to the SRE. Within stratum k, the difference-in-means ˆτ[k] is unbiased for τ[k]
with variance
var(ˆτ[k]) =
S2
[k](1)
n[k]1
+
S2
[k](0)
n[k]0
−
S2
[k](τ)
n[k]
,
where S2
[k](1), S2
[k](0) and S2
[k](τ) are the stratum-specific variances of poten-
tial outcomes and the individual causal effects, respectively. Therefore, the
stratified estimator ˆτS = PK
k=1 π[k]ˆτ[k] is unbiased for τ = PK
k=1 π[k]τ[k] with
variance
var(ˆτS) =
K
X
k=1
π2
[k]var(ˆτ[k]).
If n[k]1 ≥2 and n[k]0 ≥2, then we can obtain the sample variances ˆS2
[k](1)
and ˆS2
[k](0) of the outcomes within stratum k and construct a conservative
variance estimator
ˆVS =
K
X
k=1
π2
[k]
 ˆS2
[k](1)
n[k]1
+
ˆS2
[k](0)
n[k]0
!
,
where ˆS2
[k](1) and ˆS2
[k](0) are the stratum-specific sample variances of the
outcomes under treatment and control, respectively. Based on a Normal ap-
proximation of ˆτS, we can construct a Wald-type 1 −α confidence interval for
τ:
ˆτS ± z1−α/2
q
ˆVS.
From a hypothesis testing perspective, under H0n : τ = 0, we can compare
tS = ˆτS/
p ˆVS with the standard Normal quantiles to obtain asymptotic p-
values. The statistic tS appears in Example 5.2 for the FRT. Chapter 8 later
will show that using tS in the FRT yields finite-sample exact p-value under
H0f and asymptotically valid p-value under H0n.
Here I omit the technical details for the CLT of ˆτS. See Liu and Yang
(2020) for a proof, which includes the two regimes with a few large strata
and many small strata. I will illustrate this theoretical issue using numerical
examples in Chapter 5.3.2 below.
5.3.2
Numerical examples
The following function computes the Neymanian point and variance estimators
under the SRE:

<!-- p.93 -->
5.3 Neymanian inference
67
Neyman_SRE = function(z, y, x)
{
xlevels = unique(x)
K
= length(xlevels)
PiK
= rep(0, K)
TauK
= rep(0, K)
varK
= rep(0, K)
for(k in 1:K)
{
xk
= xlevels[k]
zk
= z[x == xk]
yk
= y[x == xk]
PiK[k]
= length(zk)/length(z)
TauK[k]
= mean(yk[zk ==1]) - mean(yk[zk ==0])
varK[k]
= var(yk[zk ==1])/sum(zk) +
var(yk[zk ==0])/sum(1 - zk)
}
return(c(sum(PiK*TauK), sum(PiK^2*varK )))
}
The first simulation setting has K = 5 and each stratum has 80 units.
TauHat and VarHat are the point and variance estimators over 104 simulations.
> K
= 5
> n
= 80
> n1 = 50
> n0 = 30
> x
= rep (1:K, each = n)
> y0 = rexp(n*K, rate = x)
> y1 = y0 + 1
> zb = c(rep(1, n1), rep(0, n0))
> MC = 10^4
> TauHat = rep(0, MC)
> VarHat = rep(0, MC)
> for(mc in 1:MC)
+ {
+
z
= replicate(K, sample(zb))
+
z
= as.vector(z)
+
y
= z*y1 + (1-z)*y0
+
est = Neyman_SRE(z, y, x)
+
TauHat[mc] = est [1]
+
VarHat[mc] = est [2]
+ }
> var(TauHat)
[1]
0.002248925
> mean(VarHat)
[1]
0.002266396
The upper panel of Figure 5.2 shows the histogram of the point estimator,

<!-- p.94 -->
68
5 Stratification and Post-Stratification
which is symmetric and bell-shaped around the true parameter. From the
above, the average value of the variance estimator is almost identical to the
variance of the estimators because the individual causal effects are constant.
The second simulation setting has K = 50 and each stratum has 8 units.
> K
= 50
> n
= 8
> n1 = 5
> n0 = 3
> x
= rep (1:K, each = n)
> y0 = rexp(n*K, rate = log(x + 1))
> y1 = y0 + 1
> zb = c(rep(1, n1), rep(0, n0))
> MC = 10^4
> TauHat = rep(0, MC)
> VarHat = rep(0, MC)
> for(mc in 1:MC)
+ {
+
z
= replicate(K, sample(zb))
+
z
= as.vector(z)
+
y
= z*y1 + (1-z)*y0
+
est = Neyman_SRE(z, y, x)
+
TauHat[mc] = est [1]
+
VarHat[mc] = est [2]
+ }
>
> hist(TauHat , xlab = expression(hat(tau)[S]),
+
ylab = "", main = "many
small
strata",
+
border = FALSE , col = "grey",
+
breaks = 30, yaxt = ’n’,
+
xlim = c(0.8, 1.2))
> abline(v = 1)
>
> var(TauHat)
[1]
0.001443111
> mean(VarHat)
[1]
0.001473616
The lower panel of Figure 5.2 shows the histogram of the point estimator,
which is symmetric and bell-shaped around the true parameter. Again, the
average value of the variance estimator is almost identical to the variance of
the estimators because the individual causal effects are constant.
We finally use the Penn Bonus Experiment to illustrate the Neymanian
inference in an SRE. Applying the function Neyman_SRE to the dataset, we
obtain:
> penndata = read.table("Penn46_ascii.txt")
> z = penndata$treatment
> y = log(penndata$duration)
> block = penndata$quarter

<!-- p.95 -->
5.3 Neymanian inference
69
a few large strata
τ^S
0.8
0.9
1.0
1.1
1.2
many small strata
τ^S
0.8
0.9
1.0
1.1
1.2
FIGURE 5.2: Normal approximations under two regimes

<!-- p.96 -->
70
5 Stratification and Post-Stratification
> est = Neyman_SRE(z, y, block)
> est [1]
[1]
-0.08990646
> sqrt(est [2])
[1]
0.03079775
So the job training program significantly shortens the log of the duration time
before employment.
5.3.3
Comparing the SRE and the CRE
What are the benefits of the SRE compared with the CRE? I have motivated
the SRE from the covariate balance perspective. In addition, I will show that
better covariate balance in turn results in better estimation precision of the
average causal effect. To make a fair comparison, I assume that e[k] = e for all
k which ensures that the difference in means equals the stratified estimator:
ˆτ = ˆτS.
(5.3)
I leave the proof of (5.3) as Problem 5.2.
We now compare the sampling variances. The classic analysis of variance
technique motivates the decomposition of the total variance into the summa-
tion of the within-strata and between-strata variances, yielding
S2(1)
=
(n −1)−1
n
X
i=1
{Yi(1) −¯Y (1)}2
=
(n −1)−1
K
X
k=1
X
Xi=k
{Yi(1) −¯Y[k](1) + ¯Y[k](1) −¯Y (1)}2
=
(n −1)−1
K
X
k=1
X
Xi=k

{Yi(1) −¯Y[k](1)}2 + { ¯Y[k](1) −¯Y (1)}2
=
K
X
k=1
n[k] −1
n −1 S2
[k](1) + n[k]
n −1{ ¯Y[k](1) −¯Y (1)}2

,
and similarly,
S2(0)
=
K
X
k=1
n[k] −1
n −1 S2
[k](0) + n[k]
n −1{ ¯Y[k](0) −¯Y (0)}2

,
S2(τ)
=
K
X
k=1
n[k] −1
n −1 S2
[k](τ) + n[k]
n −1{τ[k] −τ}2

.
The variance of the difference-in-means estimator under the CRE decomposes

<!-- p.97 -->
5.3 Neymanian inference
71
into
varCRE(ˆτ)
=
S2(1)
n1
+ S2(0)
n0
−S2(τ)
n
=
K
X
k=1
 n[k] −1
(n −1)n1
S2
[k](1) + n[k] −1
(n −1)n0
S2
[k](0) −n[k] −1
(n −1)nS2
[k](τ)

+
K
X
k=1
 n[k] −1
(n −1)n1
{ ¯Y[k](1) −¯Y (1)}2 + n[k] −1
(n −1)n0
{ ¯Y[k](0) −¯Y (0)}2
−n[k] −1
(n −1)n{τ[k] −τ}2

.
With large n[k]’s, it is approximately
varCRE(ˆτ)
≈
K
X
k=1
π[k]
n1
S2
[k](1) + π[k]
n0
S2
[k](0) −π[k]
n S2
[k](τ)

+
K
X
k=1
π[k]
n1
{ ¯Y[k](1) −¯Y (1)}2 + π[k]
n0
{ ¯Y[k](0) −¯Y (0)}2 −π[k]
n {τ[k] −τ}2

.
The constant propensity scores assumption ensures
π[k]/n[k]1 = 1/(ne),
π[k]/n[k]0 = 1/{n(1 −e)},
π[k]/n[k] = 1/n,
which allow us to rewrite the variance of ˆτS under the SRE as
varSRE(ˆτS)
=
K
X
k=1
π2
[k]
"
S2
[k](1)
n[k]1
+
S2
[k](0)
n[k]0
−
S2
[k](τ)
n[k]
#
=
K
X
k=1
π[k]
n1
S2
[k](1) + π[k]
n0
S2
[k](0) −π[k]
n S2
[k](τ)

.
With large n[k]’s, approximately, the difference between varCRE(ˆτ) and
varSRE(ˆτS) is
K
X
k=1
π[k]
n1
{ ¯Y[k](1) −¯Y (1)}2 + π[k]
n0
{ ¯Y[k](0) −¯Y (0)}2 −π[k]
n (τ[k] −τ)2

which is nonnegative because it equals (see Problem 5.4)
K
X
k=1
π[k]
n
rn0
n1
{ ¯Y[k](1) −¯Y (1)} +
rn1
n0
{ ¯Y[k](0) −¯Y (0)}
2
≥0,
(5.4)

<!-- p.98 -->
72
5 Stratification and Post-Stratification
The difference in (5.4) is zero only in the extreme case that
rn0
n1
{ ¯Y[k](1) −¯Y (1)} +
rn1
n0
{ ¯Y[k](0) −¯Y (0)} = 0
for k = 1, . . . , K. When the covariate is predictive of the potential outcomes,
the above quantities are usually not all zeros, which ensures the efficiency
gain of the SRE compared with the CRE. Only in the extreme cases that
the covariate is not predictive at all, the large-sample efficiency gain is zero.
In those cases, the SRE can even result in less efficient estimators in finite
samples. The above discussion corroborates the quote from George Box at the
beginning of this chapter.
I will end this section with several remarks. First, the above comparison is
based on the sampling variance, and we can also compare the estimated vari-
ances under the SRE and the CRE. The results are similar. Second, increasing
K improves efficiency, but this argument depends on the large strata assump-
tion. So we face a trade-off in practice. We cannot arbitrarily increase K, and
the most extreme case is n[k]1 = n[k]0 = 1, which is called the matched-pairs
experiment and will be discussed in Chapter 7.
5.4
Post-stratification in a CRE
In a CRE with a discrete covariate X, the numbers of units receiving the
treatment and control are random within stratum k. In a SRE, these numbers
are fixed. But if we conduct conditional inference given n = {n[k]1, n[k]0}K
k=1,
then a CRE becomes a SRE. Mathematically, if none of the components of n
are zero, then
prCRE(Z = z | n) = prCRE(Z = z, n)
prCRE(n)
=
1
QK
k=1
  n[k]
n[k]1
,
(5.5)
that is, the conditional distribution of Z from a CRE given n is identical to
the distribution of Z from an SRE. I leave the proof of (5.5) as Problem 5.5.
So conditional on n, we can analyze a CRE with a discrete covariate X in the
same way as in a SRE. In particular, the FRT becomes a conditional FRT,
and the Neymanian analysis becomes post-stratification:
ˆτPS =
K
X
k=1
π[k]ˆτ[k],
which has an identical form as ˆτS. The variance of ˆτPS conditioning on n is
identical to the variance of ˆτS under the SRE.
