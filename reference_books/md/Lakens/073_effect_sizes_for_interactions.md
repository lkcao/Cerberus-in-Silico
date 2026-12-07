# Effect Sizes > Effect Sizes for Interactions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 161-164. Cite as [Lakens/073_effect_sizes_for_interactions.md p.N].

<!-- p.161 -->
6.8. Effect Sizes for Interactions
𝜀2
𝑝=
𝐹−1
𝐹+ dferror
dfeffect
The partial effect sizes 𝜂2
𝑝, 𝜀2
𝑝and 𝜔2
𝑝cannot be generalized across different designs. For this
reason, generalizedeta-squared(𝜂2
𝐺)andgeneralizedomega-squared(𝜔2
𝐺)havebeenproposed
(Olejnik & Algina, 2003), although they are not very popular. In part, this might be because
summarizing the effect size in an ANOVA design with a single index has limitations, and
perhaps it makes more sense to describe the pattern of results, as we will see in the section
below.
6.8 Effect Sizes for Interactions
TheeffectsizeusedforpoweranalysesforANOVAdesignsisCohen’sf. Fortwoindependent
groups, Cohen’s 𝑓= 0.5 * Cohen’s d. For more than two groups, Cohen’s f can be converted
into eta-squared and back with 𝑓=
𝜂2
(1−𝜂2) or 𝜂2 =
𝑓2
(1+𝑓2). When predicting interaction effects
in ANOVA designs, planning the study based on an expected effect size such as 𝜂2
𝑝or Cohen’s
f might not be the most intuitive approach.
Let’s start with the effect size for a simple two group comparison, and assume we have
observed a mean difference of 1, and a standard deviation of 2. This means that the standard-
ized effect size is d = 0.5. An independent t-test is mathematically identical to an F-test with
two groups. For an F-test, the effect size used for power analyses is Cohen’s f, which is cal-
culated based on the standard deviation of the population means divided by the population
standard deviation (which we know for our measure is 2), or:
𝑓= 𝜎𝑚
𝜎
(6.1)
where for equal sample sizes
𝜎𝑚= √
∑𝑘
𝑖=1(𝑚𝑖−𝑚)2
𝑘
.
(6.2)
In this formula m is the grand mean, k is the number of means, and 𝑚𝑖is the mean in each
group. The formula above might look a bit daunting, but calculating Cohen’s f is not that
difficult for two groups.
If we take the means of 0 and 1, and a standard deviation of 2, the grand mean (the m in the
formula above) is (0 + 1)/2 = 0.5. The formula says we should subtract this grand mean
from the mean of each group, square this value, and sum them. So we have (0 - 0.5)^2 and
(1 - 0.5)^2, which are both 0.25. We sum these values (0.25 + 0.25 = 0.5), divide them by
the number of groups (0.5/2 = 0.25), and take the square root, we find that 𝜎𝑚= 0.5. We
can now calculate Cohen’s f (using 𝜎= 2 for our measure):
151

<!-- p.162 -->
Chapter 6. Effect Sizes
𝑓= 𝜎𝑚
𝜎= 0.5
2 = 0.25
(6.3)
We confirm that for two groups Cohen’s f is half as large as Cohen’s d.
Now we have the basis to look at interaction effects. Different patterns of means in an
ANOVA can have the same Cohen’s f. There are two types of interactions, as visualized
below in Figure 6.7. In an ordinal interaction, the mean of one group (“B1”) is always
higher than the mean for the other group (“B2”). Disordinal interactions are also known
as ‘cross-over’ interactions, and occur when the group with the larger mean changes between
conditions. The difference is important, since the disordinal interaction in Figure 6.7 has a
larger effect size than the ordinal interaction.
0.00
0.25
0.50
0.75
1.00
A1
A2
A
Y
disordinal interaction
0.00
0.25
0.50
0.75
1.00
A1
A2
A
Y
ordinal interaction
B1
B2
Figure 6.7: Schematic illustration of a disordinal (or cross-over) and ordinal interaction.
Mathematically the interaction effect is computed as the cell mean minus the sum of the
grand mean, the marginal mean in each condition of one factor minus the grand mean, and
the marginal mean in each condition for the other factor minus grand mean (Maxwell &
Delaney, 2004).
Let’s consider two cases, one where we have a perfect disordinal interaction (the means of
0 and 1 flip around in the other condition, and are 1 and 0) or an ordinal interaction (the
effect is present in one condition, with means 0 and 1, but disappears in the other condition,
with means 0 and 0; see Figure 6.8).
152

<!-- p.163 -->
6.8. Effect Sizes for Interactions
−2
−1
0
1
2
3
a1
a2
a
mu
Means for each condition in the design
−2
−1
0
1
2
3
a1
a2
a
mu
Means for each condition in t
b1
b2
Figure 6.8: Disordinal (or cross-over) and ordinal interaction with means of 0 and 1, n = 50
per group, and an SD of 2.
We can calculate the interaction effect as follows (we will go through the steps in some detail).
First, let’s look at the disordinal interaction. The grand mean is (1 + 0 + 0 + 1) / 4 = 0.5.
We can compute the marginal means for A1, A2, B1, and B2, which is simply averaging per
row and column, which gets us for the A1 row (1+0)/2=0.5. For this perfect disordinal
interaction, all marginal means are 0.5. This means there are no main effects. There is no
main effect of factor A (because the marginal means for A1 and A2 are both exactly 0.5),
nor is there a main effect of B.
We can also calculate the interaction effect. For each cell we take the value in the cell (e.g.,
for a1b1 this is 1) and compute the difference between the cell mean and the additive effect
of the two factors as:
1 - (the grand mean of 0.5 + (the marginal mean of a1 minus the grand mean, or 0.5 - 0.5 =
0) + (the marginal mean of b1 minus the grand mean, or 0.5 - 0.5 = 0)). Thus, for each cell
we get:
a1b1: 1 - (0.5 + (0.5 - 0.5) + (0.5 - 0.5)) = 0.5
a1b2: 0 - (0.5 + (0.5 - 0.5) + (0.5 - 0.5)) = -0.5
a2b1: 0 - (0.5 + (0.5 - 0.5) + (0.5 - 0.5)) = -0.5
a2b2: 1 - (0.5 + (0.5 - 0.5) + (0.5 - 0.5)) = 0.5
153

<!-- p.164 -->
Chapter 6. Effect Sizes
Cohen’s 𝑓is then 𝑓= √
0.52+(−0.52)+(−0.52)+0.52
4
2
= 0.25
For the ordinal interaction the grand mean is (1 + 0 + 0 + 0) / 4, or 0.25. The marginal
means are a1: 0.5, a2: 0, b1: 0.5, and b2: 0.
Completing the calculation for all four cells for the ordinal interaction gives:
a1b1: 1 - (0.25 + (0.5 - 0.25) + (0.5 - 0.25)) = 0.25
a1b2: 0 - (0.25 + (0.5 - 0.25) + (0.0 - 0.25)) = -0.25
a2b1: 0 - (0.25 + (0.0 - 0.25) + (0.5 - 0.25)) = -0.25
a2b2: 0 - (0.25 + (0.0 - 0.25) + (0.0 - 0.25)) = 0.25
Cohen’s 𝑓is then 𝑓= √
0.252+(−0.252)+(−0.252)+0.252
4
2
= 0.125.
We see the effect size of the cross-over interaction (f = 0.25) is twice as large as the effect
size of the ordinal interaction (f = 0.125). This should make sense if we think about the
interaction as a test of contrasts. In the disordinal interaction we are comparing cells a1b1
and a2b2 against a1b2 and a2b1, or (1+1)/2 vs. (0+0)/2. Thus, if we see this as a t-test for
a contrast, we see the mean difference is 1. For the ordinal interaction, we have (1+0)/2
vs. (0+0)/2, so the mean difference is halved, namely 0.5. This obviously matters for the
statistical power we will have when we examine interaction effects in our experiments.
Just stating that you expect a ‘medium’ Cohen’s f effect size for an interaction effect in
your power analysis is not the best approach. Instead, start by thinking about the pattern of
means and standard deviations (and for within factors, the correlation between dependent
variables) and then compute the effect size from the data pattern. If you prefer not to do
so by hand, you can use Superpower (Lakens & Caldwell, 2021). This also holds for more
complex designs, such as multilevel models. In these cases, it is often the case that power
analyses are easier to perform with simulation-based approaches, than based on plugging a
single effect size in to power analysis software (DeBruine & Barr, 2021).
6.9 Why Effect Sizes Selected for Significance are Inflated
Another way to think about this is through the concept of a truncated distribution. If
effect sizes are only reported if the p-value is statistically significant, then we only have access
to effect sizes that are larger than some minimal value (S. F. Anderson et al., 2017; Taylor
& Muller, 1996). In the calculator above only effects larger than d = 0.4 can be significant,
so all effect sizes below this threshold are censored, and only effect sizes in the gray part of
the distribution will be available to researchers. Without the lower part of the effect size
distribution effect sizes will on average be inflated.
154
