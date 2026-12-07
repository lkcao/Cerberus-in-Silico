# Sample Size Justification > Six Ways to Evaluate Which Effect Sizes are Interesting

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 203-204. Cite as [Lakens/093_six_ways_to_evaluate_which_effect_sizes_are_inte.md p.N].

<!-- p.203 -->
8.2. Six Ways to Evaluate Which Effect Sizes are Interesting
The extent to which these approaches make other researchers judge the data that is collected
as informative depends on the details of the question a researcher aimed to answer and the
parameters they chose when determining the sample size for their study. For example, a badly
performed a-priori power analysis can quickly lead to a study with very low informational
value. These six justifications are not mutually exclusive, and multiple approaches can be
considered when designing a study.
8.2 Six Ways to Evaluate Which Effect Sizes are Interesting
The informativeness of the data that is collected depends on the inferential goals a researcher
has, or in some cases, the inferential goals scientific peers will have. A shared feature of the
different inferential goals considered in this review article is the question which effect sizes a
researcherconsidersmeaningfultodistinguish. Thisimpliesthatresearchersneedtoevaluate
which effect sizes they consider interesting. These evaluations rely on a combination of
statistical properties and domain knowledge. In Table 8.2 six possibly useful considerations
are provided. This is not intended to be an exhaustive overview, but it presents common and
useful approaches that can be applied in practice. Not all evaluations are equally relevant
for all types of sample size justifications. The online Shiny app accompanying Lakens
(2022a) provides researchers with an interactive form that guides researchers through the
considerations for a sample size justification. These considerations often rely on the same
information (e.g., effect sizes, the number of observations, the standard deviation, etc.) so
these six considerations should be seen as a set of complementary approaches that can be
used to evaluate which effect sizes are of interest.
To start, researchers should consider what their smallest effect size of interest is. Second,
although only relevant when performing a hypothesis test, researchers should consider
which effect sizes could be statistically significant given a choice of an alpha level and sample
size. Third, it is important to consider the (range of) effect sizes that are expected. This
requires a careful consideration of the source of this expectation and the presence of possible
biases in these expectations. Fourth, it is useful to consider the width of the confidence
interval around possible values of the effect size in the population, and whether we can
expect this confidence interval to reject effects we considered a-priori plausible. Fifth, it
is worth evaluating the power of the test across a wide range of possible effect sizes in a
sensitivity power analysis. Sixth, a researcher can consider the effect size distribution of
related studies in the literature.
Table 8.2: Overview of possible ways to evaluate which effect sizes are interesting.
Type of evaluation
Which question should a researcher ask?
Smallest effect size of interest
What is the smallest effect size that is
considered theoretically or practically
interesting?
193

<!-- p.204 -->
Chapter 8. Sample Size Justification
Type of evaluation
Which question should a researcher ask?
The minimal statistically detectable effect
Given the test and sample size, what is the
critical effect size that can be statistically
significant?
Expected effect size
Which effect size is expected based on
theoretical predictions or previous research?
Width of confidence interval
Which effect sizes are excluded based on the
expected width of the confidence interval
around the effect size?
Sensitivity power analysis
Across a range of possible effect sizes, which
effects does a design have sufficient power to
detect when performing a hypothesis test?
Distribution of effect sizes in a research area
What is the empirical range of effect sizes in
a specific research area and which effects are
a priori unlikely to be observed?
8.3 The Value of Information
Since all scientists are faced with resource limitations, they need to balance the cost of
collecting each additional datapoint against the increase in information that datapoint
provides. This isreferredto as the valueofinformation(Eckermannet al., 2010). Calculating
the value of information is notoriously difficult (Detsky, 1990). Researchers need to specify
the cost of collecting data, and weigh the costs of data collection against the increase in
utility that having access to the data provides. From a value of information perspective not
every data point that can be collected is equally valuable (J. Halpern et al., 2001; Wilson,
2015). Whenever additional observations do not change inferences in a meaningful way,
the costs of data collection can outweigh the benefits.
The value of additional information will in most cases be a non-monotonic function, es-
pecially when it depends on multiple inferential goals. A researcher might be interested in
comparing an effect against a previously observed large effect in the literature, a theoreti-
cally predicted medium effect, and the smallest effect that would be practically relevant. In
such a situation the expected value of sampling information will lead to different optimal
sample sizes for each inferential goal. It could be valuable to collect informative data about
a large effect, with additional data having less (or even a negative) marginal utility, up to a
point where the data becomes increasingly informative about a medium effect size, with the
value of sampling additional information decreasing once more until the study becomes
increasingly informative about the presence or absence of a smallest effect of interest.
Because of the difficulty of quantifying the value of information, scientists typically use less
formalapproachestojustifytheamountofdatatheysetouttocollectinastudy. Eventhough
194
