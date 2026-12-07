# Sample Size Justification > A-priori Power Analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 208-214. Cite as [Lakens/097_a_priori_power_analysis.md p.N].

<!-- p.208 -->
Chapter 8. Sample Size Justification
Which effect sizes will a design have decent
power to detect?
Report a sensitivity power analysis, and
report the effect sizes that can be detected
across a range of desired power levels (e.g.,
80%, 90%, and 95%) or plot a sensitivity
analysis.
8.6 A-priori Power Analysis
When designing a study where the goal is to test whether a statistically significant effect is
present, researchers often want to make sure their sample size is large enough to prevent
erroneousconclusionsforarangeofeffectsizestheycareabout. Inthisapproachtojustifying
a sample size, the value of information is to collect observations up to the point that the
probability of an erroneous inference is, in the long run, not larger than a desired value. If a
researcher performs a hypothesis test, there are four possible outcomes:
1. A false positive (or Type I error), determined by the 𝛼level. A test yields a significant
result, even though the null hypothesis is true.
2. A false negative (or Type II error), determined by 𝛽, or 1 - power. A test yields a
non-significant result, even though the alternative hypothesis is true.
3. A true negative, determined by 1-𝛼. A test yields a non-significant result when the
null hypothesis is true.
4. A true positive, determined by 1-𝛽. A test yields a significant result when the alterna-
tive hypothesis is true.
Given a specified effect size, alpha level, and power, an a-priori power analysis can be used
to calculate the number of observations required to achieve the desired error rates, given
the effect size. Power analyses can be performed based on standardized effect sizes or effect
sizes expressed on the original scale. It is important to know the standard deviation of the
effect (see the ‘Know Your Measure’ section) but I find it slightly more convenient to talk
about standardized effects in the context of sample size justifications. Figure 8.1 illustrates
how the statistical power increases as the number of observations (per group) increases in
an independent t test with a two-sided alpha level of 0.05. If we are interested in detecting
an effect of d = 0.5, a sample size of 90 per condition would give us more than 90% power.
Statistical power can be computed to determine the number of participants, or the number
of items (Westfall et al., 2014) but can also be performed for single case studies (Ferron &
Onghena, 1996; McIntosh & Rittmo, 2021).
Although it is common to set the Type I error rate to 5% and aim for 80% power, error rates
should be justified (Lakens, Adolfi, et al., 2018). As explained in the section on compromise
power analysis, the default recommendation to aim for 80% power lacks a solid justification.
In general, the lower the error rates (and thus the higher the power), the more informative
a study will be, but the more resources are required. Researchers should carefully weigh
198

<!-- p.209 -->
8.6. A-priori Power Analysis
the costs of increasing the sample size against the benefits of lower error rates, which would
probably make studies designed to achieve a power of 90% or 95% more common for articles
reporting a single study. An additional consideration is whether the researcher plans to
publish an article consisting of a set of replication and extension studies, in which case
the probability of observing multiple Type I errors will be very low, but the probability
of observing mixed results even when there is a true effect increases (Lakens & Etz, 2017),
which would also be a reason to aim for studies with low Type II error rates, perhaps even
by slightly increasing the alpha level for each individual study.
sample size (per group)
Power
0
10
20
30
40
50
60
70
80
90
100
0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
1
Figure 8.1: Power curve for an independent t test with an effect of d = 0.5 and alpha = 0.05
as a function of the sample size.
Figure 8.2 visualizes two distributions. The left distribution (dashed line) is centered at 0.
This is a model for the null hypothesis. If the null hypothesis is true a statistically significant
result will be observed if the effect size is extreme enough (in a two-sided test either in
199

<!-- p.210 -->
Chapter 8. Sample Size Justification
the positive or negative direction), but any significant result would be a Type I error (the
dark grey areas under the curve). If there is no true effect, formally statistical power for a
null hypothesis significance test is undefined. Any significant effects observed if the null
hypothesis is true are Type I errors, or false positives, which occur at the chosen alpha level.
The right distribution (solid line) is centered on an effect of d = 0.5. This is the specified
model for the alternative hypothesis in this study, illustrating the expectation of an effect
of d = 0.5 if the alternative hypothesis is true. Even though there is a true effect, studies
will not always find a statistically significant result. This happens when, due to random
variation, the observed effect size is too close to 0 to be statistically significant. Such results
are false negatives (the light grey area under the curve on the right). To increase power, we
can collect a larger sample size. As the sample size increases, the distributions become more
narrow, reducing the probability of a Type II error. These figures can be reproduced and
adapted in an online shiny app.
−1.5
−1.0
−0.5
0.0
0.5
1.0
1.5
2.0
0.0
1.0
2.0
3.0
Cohen's d
Density
Figure 8.2: Null (d = 0, grey dashed line) and alternative (d = 0.5, solid black line) hypothesis,
with alpha = 0.05 and n = 80 per group.
It is important to highlight that the goal of an a-priori power analysis is not to achieve
sufficient power for the true effect size. The true effect size is unknown. The goal of an
a-priori power analysis is to achieve sufficient power, given a specific assumption of the effect
size a researcher wants to detect. Just like a Type I error rate is the maximum probability
of making a Type I error conditional on the assumption that the null hypothesis is true,
an a-priori power analysis is computed under the assumption of a specific effect size. It
is unknown if this assumption is correct. All a researcher can do is to make sure their
assumptions are well justified. Statistical inferences based on a test where the Type II error
200

<!-- p.211 -->
8.6. A-priori Power Analysis
rate is controlled are conditional on the assumption of a specific effect size. They allow the
inference that, assuming the true effect size is at least as large as that used in the a-priori power
analysis, the maximum Type II error rate in a study is not larger than a desired value.
This point is perhaps best illustrated if we consider a study where an a-priori power analysis
is performed both for a test of the presence of an effect, as for a test of the absence of an effect.
When designing a study, it essential to consider the possibility that there is no effect (e.g.,
a mean difference of zero). An a-priori power analysis can be performed both for a null
hypothesis significance test, as for a test of the absence of a meaningful effect, such as an
equivalence test that can statistically provide support for the null hypothesis by rejecting
the presence of effects that are large enough to matter (Lakens, 2017; Meyners, 2012; J. L.
Rogers et al., 1993). When multiple primary tests will be performed based on the same
sample, each analysis requires a dedicated sample size justification. If possible, a sample size is
collected that guarantees that all tests are informative, which means that the collected sample
size is based on the largest sample size returned by any of the a-priori power analyses.
For example, if the goal of a study is to detect or reject an effect size of d = 0.4 with 90%
power, and the alpha level is set to 0.05 for a two-sided independent t test, a researcher would
need to collect 133 participants in each condition for an informative null hypothesis test,
and 136 participants in each condition for an informative equivalence test. Therefore, the
researcher should aim to collect 272 (that is, 136 participants in each condition) participants
in total for an informative result for both tests that are planned. This does not guarantee
a study has sufficient power for the true effect size (which can never be known), but it
guarantees the study has sufficient power given an assumption of the effect a researcher is
interested in detecting or rejecting. Therefore, an a-priori power analysis is useful, as long as
a researcher can justify the effect sizes they are interested in.
If researchers correct the alpha level when testing multiple hypotheses, the a-priori power
analysisshouldbebasedonthiscorrectedalphalevel. Forexample, iffourtestsareperformed,
an overall Type I error rate of 5% is desired, and a Bonferroni correction is used, the a-priori
power analysis should be based on a corrected alpha level of .0125.
An a-priori power analysis can be performed analytically or by performing computer simu-
lations. Analytic solutions are faster but less flexible. A common challenge researchers face
when attempting to perform power analyses for more complex or uncommon tests is that
available software does not offer analytic solutions. In these cases simulations can provide a
flexible solution to perform power analyses for any test (Morris et al., 2019). The following
code is an example of a power analysis in R based on 10000 simulations for a one-sample t test
against zero for a sample size of 20, assuming a true effect of d = 0.5. All simulations consist
of first randomly generating data based on assumptions of the data generating mechanism
(e.g., a normal distribution with a mean of 0.5 and a standard deviation of 1), followed by a
test performed on the data. By computing the percentage of significant results, power can
be computed for any design.
201

<!-- p.212 -->
Chapter 8. Sample Size Justification
p <- numeric(10000)
# to store p-values
for (i in 1:10000) {
# simulate 10k tests
x <- rnorm(n = 20, mean = 0.5, sd = 1)
p[i] <- t.test(x)$p.value # store p-value
}
sum(p < 0.05) / 10000 # Compute power
There is a wide range of tools available to perform power analyses. Whichever tool a re-
searcher decides to use, it will take time to learn how to use the software correctly to perform
a meaningful a-priori power analysis. Resources to educate psychologists about power
analysis consist of book-length treatments (Aberson, 2019; Cohen, 1988; Julious, 2004;
Murphy et al., 2014), general introductions (Baguley, 2004; Brysbaert, 2019; Faul et al.,
2007; Maxwell et al., 2008; M. Perugini et al., 2018), and an increasing number of applied
tutorials for specific tests (Brysbaert & Stevens, 2018; DeBruine & Barr, 2021; P. Green
& MacLeod, 2016; Kruschke, 2013; Lakens & Caldwell, 2021; Schoemann et al., 2017;
Westfall et al., 2014). It is important to be trained in the basics of power analysis, and it
can be extremely beneficial to learn how to perform simulation-based power analyses. At
the same time, it is often recommended to enlist the help of an expert, especially when a
researcher lacks experience with a power analysis for a specific test.
When reporting an a-priori power analysis, make sure that the power analysis is completely
reproducible. If power analyses are performed in R it is possible to share the analysis script
and information about the version of the package. In many software packages it is possible to
export the power analysis that is performed as a PDF file. For example, in G*Power analyses
can be exported under the ‘protocol of power analysis’ tab. If the software package provides
no way to export the analysis, add a screenshot of the power analysis to the supplementary
files.
202

<!-- p.213 -->
8.6. A-priori Power Analysis
Figure 8.3: All details about the power analysis that is performed can be exported in
G*Power.
The reproducible report needs to be accompanied by justifications for the choices that were
made with respect to the values used in the power analysis. If the effect size used in the
power analysis is based on previous research, the factors presented in Table 8.5 (if the effect
size is based on a meta-analysis) or Table 8.6 (if the effect size is based on a single study)
should be discussed. If an effect size estimate is based on the existing literature, provide a
full citation, and preferably a direct quote from the article where the effect size estimate is
reported. If the effect size is based on a smallest effect size of interest, this value should not
just be stated, but justified (e.g., based on theoretical predictions or practical implications,
see Lakens, Scheel, et al. (2018)). For an overview of all aspects that should be reported
when describing an a-priori power analysis, see Table 8.4.
Table 8.4: Overview of recommendations when reporting an a-priori power analysis.
What to take into account?
How to take it into account?
List all primary analyses that are planned.
Specify all planned primary analyses that
test hypotheses for which Type I and Type
II error rates should be controlled.
Specify the alpha level for each analysis.
List and justify the Type I error rate for each
analysis. Make sure to correct for multiple
comparisons where needed.
What is the desired power?
List and justify the desired power (or Type
II error rate) for each analysis.
203

<!-- p.214 -->
Chapter 8. Sample Size Justification
What to take into account?
How to take it into account?
For each power analysis, specify the effect
size metric, the effect size, and the
justification for powering for this effect size.
Report the effect size metric (e.g., Cohen’s
d, Cohen’s f), the effect size (e.g., 0.3). and
the justification for the effect size, and
whether it is based is based on a smallest
effect size of interest, a meta-analytic effect
size estimate, the estimate of a single
previous study, or some other source.
Consider the possibility that the null
hypothesis is true.
Perform a power analysis for the test that is
planned to examine the absence of a
meaningful effect (e.g., power for an
equivalence test).
Make sure the power analysis is
reproducible.
Include the code used to run the power
analysis, or print a report containing the
details about the power analyses that has
been performed.
8.7 Planning for Precision
Some researchers have suggested to justify sample sizes based on a desired level of precision
of the estimate (Cumming & Calin-Jageman, 2016; Kruschke, 2018; Maxwell et al., 2008).
The goal when justifying a sample size based on precision is to collect data to achieve a
desired width of the confidence interval around a parameter estimate. The width of the
confidence interval around the parameter estimate depends on the standard deviation and
the number of observations. The only aspect a researcher needs to justify for a sample size
justification based on accuracy is the desired width of the confidence interval with respect
to their inferential goal, and their assumption about the population standard deviation of
the measure.
If a researcher has determined the desired accuracy, and has a good estimate of the true
standard deviation of the measure, it is straightforward to calculate the sample size needed
for a desired level of accuracy. For example, when measuring the IQ of a group of individuals
a researcher might desire to estimate the IQ score within an error range of 2 IQ points for
95% of the observed means, in the long run. The required sample size to achieve this desired
level of accuracy (assuming normally distributed data) can be computed by:
𝑁= (𝑧⋅𝑠𝑑
𝑒𝑟𝑟𝑜𝑟)
2
where N is the number of observations, z is the critical value related to the desired confidence
interval, sd is the standard deviation of IQ scores in the population, and error is the width of
204
