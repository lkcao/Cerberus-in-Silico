# Sample Size Justification > The Distribution of Effect Sizes in a Research Area

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 231-232. Cite as [Lakens/110_the_distribution_of_effect_sizes_in_a_research_a.md p.N].

<!-- p.231 -->
8.19. The Distribution of Effect Sizes in a Research Area
for a range of effects we believe is most interesting to examine, and we would still have
approximately 50% power for quite small effects. For a sensitivity analysis to be meaningful,
the sensitivity curve should be compared against a smallest effect size of interest, or a range
of effect sizes that are expected. A sensitivity power analysis has no clear cut-offs to examine
(Bacchetti, 2010). Instead, the idea is to make a holistic trade-off between different effect
sizes one might observe or care about, and their associated statistical power.
8.19 The Distribution of Effect Sizes in a Research Area
In my personal experience the most commonly entered effect size estimate in an a-priori
power analysis for an independent t test is Cohen’s benchmark for a ‘medium’ effect size,
because of what is known as the default effect. When you open G*Power, a ‘medium’ effect
is the default option for an a-priori power analysis. Cohen’s benchmarks for small, medium,
and large effects should not be used in an a-priori power analysis (J. Cook et al., 2014; Correll
et al., 2020), and Cohen regretted having proposed these benchmarks (Funder & Ozer,
2019). The large variety in research topics means that any ‘default’ or ‘heuristic’ that is used
to compute statistical power is not just unlikely to correspond to your actual situation, but
it is also likely to lead to a sample size that is substantially misaligned with the question you
are trying to answer with the collected data.
Some researchers have wondered what a better default would be, if researchers have no
other basis to decide upon an effect size for an a-priori power analysis. Brysbaert (2019)
recommends d = 0.4 as a default in psychology, which is the average observed in replication
projects and several meta-analyses. It is impossible to know if this average effect size is
realistic, but it is clear there is huge heterogeneity across fields and research questions. Any
average effect size will often deviate substantially from the effect size that should be expected
in a planned study. Some researchers have suggested to change Cohen’s benchmarks based
on the distribution of effect sizes in a specific field (Bosco et al., 2015; Funder & Ozer, 2019;
Hill et al., 2008; Kraft, 2020; Lovakov & Agadullina, 2021). As always, when effect size
estimates are based on the published literature, one needs to evaluate the possibility that the
effect size estimates are inflated due to publication bias. Due to the large variation in effect
sizes within a specific research area, there is little use in choosing a large, medium, or small
effect size benchmark based on the empirical distribution of effect sizes in a field to perform
a power analysis.
Having some knowledge about the distribution of effect sizes in the literature can be useful
when interpreting the confidence interval around an effect size. If in a specific research area
almost no effects are larger than the value you could reject in an equivalence test (e.g., if
the observed effect size is 0, the design would only reject effects larger than for example d =
0.7), then it is a-priori unlikely that collecting the data would tell you something you didn’t
already know.
221

<!-- p.232 -->
Chapter 8. Sample Size Justification
It is more difficult to defend the use of a specific effect size derived from an empirical
distribution of effect sizes as a justification for the effect size used in an a-priori power
analysis. One might argue that the use of an effect size benchmark based on the distribution
of effects in the literature will outperform a wild guess, but this is not a strong enough
argument to form the basis of a sample size justification. There is a point where researchers
need to admit they are not ready to perform an a-priori power analysis due to a lack of clear
expectations (Scheel, Tiokhin, et al., 2021). Alternative sample size justifications, such as a
justification of the sample size based on resource constraints, perhaps in combination with a
sequential study design, might be more in line with the actual inferential goals of a study.
8.20 Additional Considerations When Designing an Informative
Study
So far, the focus has been on justifying the sample size for quantitative studies. There are a
number of related topics that can be useful to design an informative study. First, in addition
to a-priori or prospective power analysis and sensitivity power analysis, it is important to
discuss compromise power analysis (which is useful) and post-hoc or retrospective power
analysis (which is not useful, e.g., Zumbo & Hubley (1998), Lenth (2007)). When sample
sizes are justified based on an a-priori power analysis it can be very efficient to collect data
in sequential designs where data collection is continued or terminated based on interim
analyses of the data. Furthermore, it is worthwhile to consider ways to increase the power of
a test without increasing the sample size. An additional point of attention is to have a good
understanding of your dependent variable, especially it’s standard deviation. Finally, sample
size justification is just as important in qualitative studies, and although there has been much
less work on sample size justification in this domain, some proposals exist that researchers
can use to design an informative study. Each of these topics is discussed in turn.
8.21 Compromise Power Analysis
In a compromise power analysis the sample size and the effect are fixed, and the error rates
of the test are calculated, based on a desired ratio between the Type I and Type II error rate.
A compromise power analysis is useful both when a very large number of observations will
be collected, as when only a small number of observations can be collected.
In the first situation a researcher might be fortunate enough to be able to collect so many
observations that the statistical power for a test is very high for all effect sizes that are
deemed interesting. For example, imagine a researcher has access to 2000 employees who
are all required to answer questions during a yearly evaluation in a company where they are
testing an intervention that should reduce subjectively reported stress levels. You are quite
confident that an effect smaller than d = 0.2 is not large enough to be subjectively noticeable
222
