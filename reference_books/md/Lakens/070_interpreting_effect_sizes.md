# Effect Sizes > Interpreting effect sizes

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 155-157. Cite as [Lakens/070_interpreting_effect_sizes.md p.N].

<!-- p.155 -->
6.5. Interpreting effect sizes
by the standard deviation within the groups of observations. However, in the case of
correlated samples the most common standardizer is the standard deviation of the difference
scores. Testing whether two correlated means are significantly different from each other with
a paired samples t-test is the same as testing whether the difference scores of the correlated
means is significantly different from 0 in a one-sample t-test. Similarly, calculating the
effect size for the difference between two correlated means is similar to the effect size that is
calculated for a one sample t-test. The standardized mean difference effect size for within-
subjects designs is referred to as Cohen’s 𝑑𝑧, where the z alludes to the fact that the unit of
analysis is no longer x or y, but their difference, z, and can be calculated with:
𝑑𝑧=
𝑀𝑑𝑖𝑓
√
∑(𝑋𝑑𝑖𝑓−𝑀𝑑𝑖𝑓)2
𝑁−1
The effect size estimate Cohen’s 𝑑𝑧can also be calculated directly from the t-value and the
number of participants using the formula:
𝑑𝑧=
𝑡
√𝑛
Given the direct relationship between the t-value of a paired-samples t-test and Cohen’s 𝑑𝑧,
it is not surprising that software that performs power analyses for within-subjects designs
(e.g., G*Power) relies on Cohen’s 𝑑𝑧as input.
Maxwell & Delaney (2004) remark: ‘a major goal of developing effect size measures is
to provide a standard metric that meta-analysts and others can interpret across studies
that vary in their dependent variables as well as types of designs.’ Because Cohen’s 𝑑𝑧
takes the correlation between the dependent measures into account, it cannot be directly
compared with Cohen’s 𝑑𝑠. Some researchers prefer to use the average standard deviation of
both groups of observations as a standardizer (which ignores the correlation between the
observations), because this allows for a more direct comparison with Cohen’s 𝑑𝑠. This effect
size is referred to as Cohen’s 𝑑𝑎𝑣(Cumming, 2013), and is simply:
𝑑𝑎𝑣=
𝑀𝑑𝑖𝑓
𝑆𝐷1+𝑆𝐷2
2
6.5 Interpreting effect sizes
A commonly used interpretation of Cohen’s d is to refer to effect sizes as small (d = 0.2),
medium (d = 0.5), and large (d = 0.8) based on benchmarks suggested by Cohen (1988).
However, these values are arbitrary and should not be used. In practice, you will only see
them used in a form of circular reasoning: The effect is small, because it is d = 0.2, and d =
0.2 is small. We see that using the benchmarks adds nothing, beyond covering up the fact
145

<!-- p.156 -->
Chapter 6. Effect Sizes
that we did not actually interpret the size of the effect. Furthermore, benchmarks for what is
a ‘medium’ and ‘large’ effect do not even correspond between Cohen’s d and r (as explained
by McGrath & Meyer (2006); see the ‘Test Yourself’ Q12). Any verbal classification based
on benchmarks ignores the fact that any effect can be practically meaningful, such as an
intervention that leads to a reliable reduction in suicide rates with an effect size of d = 0.1.
In other cases, an effect size of d = 0.1 might have no consequence at all, for example because
such an effect is smaller than the just noticeable difference, and is therefore too small to be
noticed by individuals in the real world.
Psychologists rely primarily on standardized effect sizes, where difference scores are divided
by the standard deviation. Standardized effect sizes are convenient to compared effects
across studies with different measures, and to combine effects in meta-analyses Lakens
(2013). However, standardized effect metrics hinder the meaningful interpretation of effects
in psychology, as they can reflect either a difference in means, or a difference in standard
deviation, or any combination of the two. As an illustrative example, the ratio effect reveals
thatpeoplefinditeasiertoindicatewhichoftwonumberrepresentsthelargerquantitywhen
the ratio between the numbers is large (e.g., 2 vs. 8) than small (e.g., 4 vs. 5). These numerical
comparisons tasks have been used to study the development of numerical processing in
children. As noted by Lyons and colleagues (2015), and illustrated in Figure 6.5, the average
effect in raw scores (reaction times in milliseconds) declines over grades (pane a). But because
the variability declines even more (pane b), the standardized effect size shows the opposite
pattern than the raw effect size (pane c). Not surprisingly given this conflicting pattern, the
authors ask: “Hence the real question: what is a meaningful effect-size?” (Lyons et al., 2015,
p. 1032).
Figure 6.5: Figure from Lyons et al (2015) plotting mean differences (a), variance (b), and
standardized effect size (c).
Publication bias and flexibility in the data analysis inflate effect size estimates. Innovations
such as Registered Reports (Chambers & Tzavella, 2022; Nosek & Lakens, 2014) in-
creasingly lead to the availability of unbiased effect size estimates in the scientific literature.
Registered Reports are scientific publications which have been reviewed before the data has
been collected based on the introduction, method, and proposed statistical analysis plan,
and published regardless of whether the results were statistically significant or not. One con-
sequence of no longer selectively publishing significant studies is that many effect sizes will
turn out to be smaller than researchers thought. For example, in the 100 replication studies
146

<!-- p.157 -->
6.6. Correlations and Variance Explained
performed in the Reproducibility Project: Psychology, observed effect sizes in replication
studies were on average half the size of those observed in the original studies (Open Science
Collaboration, 2015).
To not just report but interpret an effect size, nothing is gained by the common practice of
finding the corresponding verbal label of ‘small’, ‘medium’, or ‘large’. Instead, researchers
who want to argue that an effect is meaningful need to provide empirical and falsifiable
arguments for such a claim (Anvari et al., 2021; Primbs et al., 2022). One approach to argue
that effect sizes are meaningful is by explicitly specifying a smallest effect size of interest, for
example based on a cost-benefit analysis. Alternatively, researchers can interpret effect sizes
relative to other effects in the literature (Baguley, 2009; Funder & Ozer, 2019).
6.6 Correlations and Variance Explained
The r family effect sizes are based on the proportion of variance that is explained by group
membership (e.g., a correlation of r = 0.5 indicates 25% of the variance (𝑟2) is explained by
the difference between groups). You might remember that r is used to refer to a correlation.
The correlation of two continuous variables can range from 0 (completely unrelated) to 1
(perfect positive relationship) or -1 (perfect negative relationship). To get a better feel of
correlations, play the interactive game below where you guess the correlation between two
variables based on a scatterplot. The game will compute your accuracy across the guesses.
An interactive version of this game is available in the online edition of this textbook.
The r family effect sizes are calculated from the sum of squares (the difference between
individual observations and the mean for the group, squared and summed) for the effect,
divided by the sums of squares for other factors in the design. Earlier, I mentioned that the
median effect size in psychology is 𝑑𝑠= 0.43. However, the authors actually report their
results as a correlation, r = 0.21. We can convert Cohen’s d into r (but take care that this
only applies to 𝑑𝑠, not 𝑑𝑧):
𝑟=
𝑑𝑠
√𝑑2𝑠
+ 𝑁2−2𝑁
𝑛1×𝑛2
N is the total sample size of both groups, whereas 𝑛1 and 𝑛2 are the sample sizes of the
individual groups you are comparing (it is common to use capital 𝑁for the total sample size,
and lowercase n for sample sizes per group). You can go to http://rpsychologist.com/d3/
correlation/ to look at a good visualization of the proportion of variance that is explained
by group membership, and the relationship between r and 𝑟2. The amount of variance
explained is often quite a small number, and we see in Figure 6.6 that a correlation of 0.21
(the median from the meta-meta-analysis by Richard and colleagues) we see the proportion
of variance explained is only 4.4%. Funder and Ozer (2019) warn against misinterpreting
147
