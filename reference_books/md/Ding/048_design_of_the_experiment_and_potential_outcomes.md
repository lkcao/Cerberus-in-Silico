# II Randomized experiments > Matched-Pairs Experiment > Design of the experiment and potential outcomes

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 125-126. Cite as [Ding/048_design_of_the_experiment_and_potential_outcomes.md p.N].

<!-- p.125 -->
7
Matched-Pairs Experiment
The matched-pairs experiment (MPE) is the most extreme version of the SRE
with only one treated unit and one control unit within each stratum. In this
case, the strata are also called pairs. Although this type of experiment is a
special case of the SRE discussed in Chapter 5, it has its own estimation and
inference strategy. Moreover, it has many new features and it is closely related
to the “matching” strategy in observational studies which will be covered in
Chapter 15 later. So we discuss the MPE here, in its own chapter.
7.1
Design of the experiment and potential outcomes
Consider an experiment with 2n units. If we have predictive covariates to
the outcomes, we can pair units based on the similarity of covariates. With a
scalar covariate, we can order units based on this covariate and then form pairs
based on the adjacent units. With many covariates, we can define pairwise
distances between units and then form pairs based on these distances. In
this case, pair matching can be done using a greedy algorithm or an optimal
nonbipartite matching algorithm. The greedy algorithm pairs the two units
with the smallest distance, drops them from the pool of units, pairs the two
remaining units with the smallest distance, etc. The optimal nonbipartite
matching algorithm divides the 2n units into n pairs of two units to minimize
the sum of the within-pair distances. See Greevy et al. (2004) for more details
of the computational aspect of the MPE. In this chapter, we assume that the
pairs are formed based on the covariates, and discuss the subsequent design
and analysis issues.
Let (i, j) index the unit j in pair i, where i = 1, . . . , n and j = 1, 2.
Unit (i, j) has potential outcomes Yij(1) and Yij(0) under the treatment and
control, respectively. Within each pair, we randomly assign one unit to receive
the treatment and the other to receive the control. Let
Zi =
(
1,
if the first unit receives the treatment,
0,
if the second unit receives the treatment.
We can formally define MPE based on the treatment assignment mechanism.
99

<!-- p.126 -->
100
7 Matched-Pairs Experiment
Definition 7.1 (MPE) We have
(Zi)n
i=1
IID
∼Bernoulli(1/2).
(7.1)
The observed outcomes within pair i are
Yi1 = ZiYi1(1) + (1 −Zi)Yi1(0) =
(
Yi1(1),
if Zi = 1;
Yi1(0),
if Zi = 0;
and
Yi2 = ZiYi2(0) + (1 −Zi)Yi2(1) =
(
Yi2(0),
if Zi = 1;
Yi2(1),
if Zi = 0.
So the observed data are (Zi, Yi1, Yi2)n
i=1.
7.2
FRT
Similar to the discussion before, we can always use the FRT to test the sharp
null hypothesis:
H0f : Yij(1) = Yij(0) for all i = 1, . . . n and j = 1, 2.
When conducting the FRT, we need to simulate the distribution of
(Z1, . . . , Zn) from (7.1). I will discuss some canonical choices of test statistics
based on the within-pair differences between the treated and control outcomes:
ˆτi
=
outcome under treatment −outcome under control (within pair i)
=
(2Zi −1)(Yi1 −Yi2)
=
Si(Yi1 −Yi2),
where the Si = 2Zi −1 are IID random signs with mean 0 and variance
1, for i = 1, . . . , n. Since the pairs with zero ˆτi’s do not contribute to the
randomization distribution, we drop those pairs in the discussion of the FRT.
Example 7.1 (paired t statistic) The average of the within-pair differ-
ences is
ˆτ = n−1
n
X
i=1
ˆτi.
Under H0f,
E(ˆτ) = 0
and
var(ˆτ) = n−2
n
X
i=1
var(ˆτi) = n−2
n
X
i=1
var(Si)(Yi1 −Yi2)2 = n−2
n
X
i=1
ˆτ 2
i .
