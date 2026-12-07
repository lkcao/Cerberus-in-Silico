# Sample Size Justification > Plot a Sensitivity Power Analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 228-231. Cite as [Lakens/109_plot_a_sensitivity_power_analysis.md p.N].

<!-- p.228 -->
Chapter 8. Sample Size Justification
−10
−5
0
5
10
0.0
0.2
Central and non−central t distributions
t
t(5, ncp = 0)
t(5, ncp = 2)
t(5, ncp = 3)
Figure 8.6: Central (black dashed line) and 2 non-central (dark grey and light grey dashed
lines) t distributions; ncp = noncentrality parameter.
8.18 Plot a Sensitivity Power Analysis
A sensitivity power analysis fixes the sample size, desired power, and alpha level, and answers
the question which effect size a study could detect with a desired power. A sensitivity power
analysis is therefore performed when the sample size is already known. Sometimes data
has already been collected to answer a different research question, or the data is retrieved
from an existing database, and you want to perform a sensitivity power analysis for a new
statistical analysis. Other times, you might not have carefully considered the sample size
when you initially collected the data, and want to reflect on the statistical power of the study
for (ranges of) effect sizes of interest when analyzing the results. Finally, it is possible that
the sample size will be collected in the future, but you know that due to resource constraints
the maximum sample size you can collect is limited, and you want to reflect on whether the
study has sufficient power for effects that you consider plausible and interesting (such as the
smallest effect size of interest, or the effect size that is expected).
Assume a researcher plans to perform a study where 30 observations will be collected in total,
15 in each between participant condition. Figure 8.7 shows how to perform a sensitivity
power analysis in G*Power for a study where we have decided to use an alpha level of 5%,
and desire 90% power. The sensitivity power analysis reveals the designed study has 90%
power to detect effects of at least d = 1.23. Perhaps a researcher believes that a desired power
of 90% is quite high, and is of the opinion that it would still be interesting to perform a
218

<!-- p.229 -->
8.18. Plot a Sensitivity Power Analysis
study if the statistical power was lower. It can then be useful to plot a sensitivity curve across
a range of smaller effect sizes.
Figure 8.7: Sensitivity power analysis in G*Power software.
The two dimensions of interest in a sensitivity power analysis are the effect sizes, and the
power to observe a significant effect assuming a specific effect size. Fixing the sample size,
these two dimensions can be plotted against each other to create a sensitivity curve. For
example, a sensitivity curve can be plotted in G*Power by clicking the ‘X-Y plot for a range
219

<!-- p.230 -->
Chapter 8. Sample Size Justification
of values’ button, as illustrated in Figure 8.8. Researchers can examine which power they
would have for an a-priori plausible range of effect sizes, or they can examine which effect
sizes would provide reasonable levels of power. In simulation-based approaches to power
analysis, sensitivity curves can be created by performing the power analysis for a range of
possible effect sizes. Even if 50% power is deemed acceptable (in which case deciding to act
as if the null hypothesis is true after a non-significant result is a relatively noisy decision
procedure), Figure 8.8 shows a study design where power is extremely low for a large range
of effect sizes that are reasonable to expect in most fields. Thus, a sensitivity power analysis
provides an additional approach to evaluate how informative the planned study is, and can
inform researchers that a specific design is unlikely to yield a significant effect for a range of
effects that one might realistically expect.
Figure 8.8: Plot of the effect size against the desired power when n = 15 per group and alpha
= 0.05.
If the number of observations per group had been larger, the evaluation might have been
more positive. We might not have had any specific effect size in mind, but if we had collected
150 observations per group, a sensitivity analysis could have shown that power was sufficient
220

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
