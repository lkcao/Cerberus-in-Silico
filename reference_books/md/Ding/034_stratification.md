# II Randomized experiments > Stratification and Post-Stratification in Randomized Experiments > Stratification

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 85-87. Cite as [Ding/034_stratification.md p.N].

<!-- p.85 -->
5
Stratification and Post-Stratification in
Randomized Experiments
Block what you can and randomize what you cannot.
— Box et al. (1978, page 103)
This is the second most famous quote from George Box1. This chapter will
explain its meaning.
5.1
Stratification
A CRE may generate an undesired treatment allocation by chance. Let us
start with a CRE with a discrete covariate Xi ∈{1, . . . , K}, and define n[k] =
#{i : Xi = k} and π[k] = n[k]/n as the number and proportion of units in
stratum k (k = 1, . . . , K). A CRE assigns n1 units to the treatment group
and n0 units to the control group, which results in
n[k]1 = #{i : Xi = k, Zi = 1},
n[k]0 = #{i : Xi = k, Zi = 0}
units in the treatment and control groups, respectively, within stratum k. With
positive probability, n[k]1 or n[k]0 is zero for some k, that is, it is possible that
some strata only have treated or control units. Even if none of the n[k]1’s or
n[k]0’s are zero, with high probability
n[k]1
n1
−n[k]0
n0
̸= 0,
(5.1)
and the magnitude can be quite large. So the proportions of units in stratum
k are different across the treatment and control groups although on average
their difference is zero (see Problem 5.1):
E
n[k]1
n1
−n[k]0
n0

= 0.
(5.2)
1His most famous quote is “all models are wrong but some are useful” (Box, 1979, page
202).
59

<!-- p.86 -->
60
5 Stratification and Post-Stratification
When n[k]1/n1−n[k]0/n0 is large for some strata k’s, the treatment and control
groups have undesirable covariate imbalance. Such covariate imbalance deteri-
orates the quality of the experiment, making it difficult to interpret the results
of the experiment since the difference in the outcomes may be attributed to
the treatment or the covariate imbalance.
How can we actively avoid covariate imbalance in the experiment? We can
conduct stratified randomized experiments (SRE).
Definition 5.1 (SRE) Fix the n[k]1’s or n[k]0’s. We conduct K independent
CREs within the K strata of a discrete covariate X.
In agricultural experiments, the SRE is also called the randomized block
design, with the strata called the blocks. Analogously, stratified randomization
is also called block randomization.2 The total number of randomizations in an
SRE equals
K
Y
k=1
 n[k]
n[k]1

,
and each feasible randomization has equal probability. Within stratum k, the
proportion of units receiving the treatment is
e[k] = n[k]1
n[k]
,
which is also called the propensity score, a concept that will play a central
role in Part III of this book (see Definition 11.1). An SRE is different from a
CRE: first, all feasible randomizations in an SRE form a subset of all feasible
randomizations in a CRE, so
K
Y
k=1
 n[k]
n[k]1

<
 n
n1

;
second, e[k] is fixed in an SRE but random in a CRE.
For every unit i, we have potential outcomes Yi(1) and Yi(0), and individual
causal effect τi = Yi(1) −Yi(0). For stratum k, we have the stratum-specific
average causal effect
τ[k] = n−1
[k]
X
Xi=k
τi.
The average causal effect is
τ = n−1
n
X
i=1
τi = n−1
K
X
k=1
X
Xi=k
τi =
K
X
k=1
π[k]τ[k],
2Chapter 3.5.3 mentioned two Fisherian principles for experiments: randomization and
replication. Blocking is the third Fisherian principle.

<!-- p.87 -->
5.2 FRT
61
which is a weighted average of the stratum-specific average causal effects.
If we are interested in τ[k], then we can use the methods in Chapters 3 and
4 for the CRE within stratum k. Below I will discuss statistical inference for
τ.
5.2
FRT
5.2.1
Theory
In parallel with the discussion of a CRE, I will start with the FRT in an SRE.
The sharp null hypothesis is still
H0f : Yi(1) = Yi(0) for all units i = 1, . . . , n.
The fundamental idea of the FRT applies to any randomized experiment: we
can use any test statistic T = T(Z, Y , X), where Z, Y and X are the treat-
ment vector, observed outcome vector and the covariate matrix, respectively.
Under the SRE and H0f, the test statistic T has a known distribution because
Z has a known distribution under the SRE. However, we must be careful with
two subtle issues. First, when we simulate the treatment vector, we must per-
mute the treatment indicators within strata of X according to Definition 5.1.
The resulting FRT is sometimes called the conditional randomization test or
conditional permutation test. Second, we should choose test statistics that can
reflect the nature of the SRE. Below I give some canonical choices of the test
statistic.
Example 5.1 (Stratified estimator) Motivated by estimating τ (see Chap-
ter 5.3 below), we can use the following stratified estimator in the FRT:
ˆτS =
K
X
k=1
π[k]ˆτ[k],
where
ˆτ[k] = n−1
[k]1
n
X
i=1
I(Xi = k, Zi = 1)Yi −n−1
[k]0
n
X
i=1
I(Xi = k, Zi = 0)Yi
is the stratum-specific difference-in-means within stratum k.
Example 5.2 (Studentized stratified estimator) Motivated by the stu-
dentized statistic in the simple two-sample problem, we can use the following
studentized statistic for the stratified estimator in the FRT:
tS =
ˆτS
p ˆVS
,
