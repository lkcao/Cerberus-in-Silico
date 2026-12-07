# Sequential Analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 295-297. Cite as [Lakens/140_sequential_analysis.md p.N].

<!-- p.295 -->
10
Sequential Analysis
Repeatedly analyzing incoming data while data collection is in progress has many advantages.
Researchers can stop the data collection at an interim analysis when they can reject the null
hypothesis or the smallest effect size of interest, even if they would be willing to collect
more data if needed, or if the results show there is an unexpected problem with the study
(e.g., participants misunderstand the instructions or questions). One could easily argue that
psychological researchers have an ethical obligation to repeatedly analyze accumulating data,
given that continuing data collection whenever the desired level of confidence is reached,
or whenever it is sufficiently clear that the expected effects are not present, is a waste of
the time of participants and the money provided by taxpayers. In addition to this ethical
argument, designing studies that make use of sequential analyses can be more efficient than
when data is only analyzed a single time, when the maximum sample size a researcher is
willing to collect has been reached.
Sequential analyses should not be confused with optional stopping, which was discussed
in the chapter on error control. In optional stopping, researchers use an unadjusted alpha
level (e.g., 5%) to repeatedly analyze the data as it comes in, which can substantially inflate
the Type 1 error rate. The critical difference with sequential analysis is that the Type 1
error rate is controlled. By lowering the alpha level at each interim analysis, the overall Type
I error rate can be controlled, much like a Bonferroni correction is used to prevent inflation
of the Type 1 error rate for multiple comparisons. Indeed, the Bonferroni correction is a
valid (but conservative) approach to control the error rate in sequential analyses (Wassmer
& Brannath, 2016).
In sequential analysis a researcher designs a study such that they are able to perform interim
analyses, say when 25%, 50%, and 75% of the data is collected. At each interim analysis
a test is performed at a corrected alpha level, so that over all planned analyses the desired
Type 1 error rate is maintained. Sequential analyses are commonly used in medical trials,
where quickly discovering an effective treatment can be a matter of life and death. If at
an interim analysis, researchers decide that a new drug is effective, in turn they may well
want to terminate the trial and give the working drug to patients in the control condition
285

<!-- p.296 -->
Chapter 10. Sequential Analysis
to improve their health, or even save their lives. For example, the safety and efficacy of the
Pfizer–BioNTech COVID-19 vaccine used an experimental design where they planned to
analyze the data 5 times, and controlled the overall Type 1 error rate by lowering the alpha
level for each interim analysis.
Figure 10.1: Screenshot of the planned interim analyses examining the safety and Efficacy
of the BNT162b2 mRNA Covid-19 Vaccine.
The use of sequential analyses is only slowly becoming more popular in many scientific
disciplines, but sequential analysis techniques have a long history. As early as 1929, Dodge
and Romig realized that analyzing the data sequentially was more efficient than doing so
once (Dodge & Romig, 1929). Wald (1945), who popularized the idea of sequential tests of
hypotheses in 1945, performed his work during the second world war. He was only allowed
to publish his findings after the war had ended, as he explains in a historical note:
Because of the substantial savings in the expected number of observations
effected by the sequential probability ratio test, and because of the simplic-
ity of this test procedure in practical applications, the National Defense
Research Committee considered these developments sufficiently useful for
the war effort to make it desirable to keep the results out of the reach of the
enemy, at least for a certain period of time. The author was, therefore,
requested to submit his findings in a restricted report which was dated
September, 1943.
Sequential analyses are well-established procedures, and have been developed in great de-
tail over the last decades (Jennison & Turnbull, 2000; Proschan et al., 2006; Wassmer &
Brannath, 2016). Here, we will explain the basics of how to control error rates in group
sequential analyses, perform a-priori power analysis and compare when sequential designs
will be more or less efficient than fixed designs. Before we discuss these topics, it is useful to
clarify some terminology. A look (also called stage) means analyzing all the data collected
286

<!-- p.297 -->
10.1. Choosing alpha levels for sequential analyses.
up to a specific point; that is, you look after 50, 100, and 150 observations, and analyze
all the data that has been collected up to that point. After 50 and 100 observations we
perform an interim analysis, and after 150 observations we perform the final analysis,
after which we always stop. Not all looks have to occur in practice. If the analysis reveals
a statistically significant result at look 1, data collection can be terminated. We can stop
because we reject 𝐻0 (e.g., in a null hypothesis significance test), or because we reject 𝐻1
(e.g., in an equivalence test). We can also stop for curtailment or for futility: It is either
impossible, or very unlikely for the final analysis to yield p < alpha. The overall alpha level
in a sequential design differs from the alpha level at each look. For example, if we want an
overall Type I error rate of 5% for a two-sided test with 3 looks, the alpha level for each look
could be 0.0221 (if we decide to use the correction for the alpha level proposed by Pocock
(1977)). In this chapter we will focus on group sequential designs, where data is collected
in multiple groups, but other sequential approaches exist, as explained in the chapter on
sample size justification.
10.1 Choosing alpha levels for sequential analyses.
If one would analyze the data at multiple looks without correcting the alpha level, the Type
1 error rate would inflate (Armitage et al., 1969). As Armitage and colleagues show, with
equally spaced looks, the alpha level inflates to 0.142 after 5 looks, 0.374 after 100 looks,
and 0.530 after 1000 looks. Looking at the data twice is conceptually similar to deciding if a
result is significant if one of two dependent variables shows a statistically significant effect.
However, an important difference is that in the case of sequential analyses the multiple tests
are not independent, but dependent. A test at look 2 combines the old data collected at
look 1 with the new data at look 2. This means the Type 1 error rate inflates less quickly
compared to independent tests, and we will see below this enables more efficient and flexible
solutions to controlling error rates.
When controlling the Type 1 error rate in sequential analyses, a decision needs to be made
about how to spend the alpha level across all looks at the data. For example, when a researcher
plans a study with one interim look and one final look at the data, boundary critical Z-values
need to be set for the first look (at n out of N observations) and the second look (at N
observations). These two critical values, 𝑐1 and 𝑐2 (for the first and the second analysis) need
to be chosen such that the overall probability (Pr) that the null hypothesis is rejected – when
in the first analysis the observed Z-score is larger than the critical value for the first look, 𝑍𝑛
≥𝑐1, and (if we did not reject the hypothesis in the first analysis, so 𝑍𝑛< 𝑐1, and we continue
data collection) when in the second analysis the observed Z-score is larger than the critical
value for the second look, 𝑍𝑁≥𝑐2 – equals the desired overall alpha level when the null
hypothesis is true. In formal terms, for a directional test:
𝑃𝑟{𝑍𝑛≥𝑐1} + 𝑃𝑟{𝑍𝑛< 𝑐1, 𝑍𝑁≥𝑐2} = 𝛼
287
