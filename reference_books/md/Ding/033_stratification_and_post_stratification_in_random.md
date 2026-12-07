# II Randomized experiments > Stratification and Post-Stratification in Randomized Experiments

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 85-85. Cite as [Ding/033_stratification_and_post_stratification_in_random.md p.N].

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
