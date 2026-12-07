# II Randomized experiments > Matched-Pairs Experiment

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 125-125. Cite as [Ding/047_matched_pairs_experiment.md p.N].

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
