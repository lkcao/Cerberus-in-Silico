# Sample Size Justification > Compromise Power Analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 232-236. Cite as [Lakens/112_compromise_power_analysis.md p.N].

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

<!-- p.233 -->
8.21. Compromise Power Analysis
for individuals (Jaeschke et al., 1989). With an alpha level of 0.05 the researcher would have
a statistical power of 0.994, or a Type II error rate of 0.006. This means that for the smallest
effect size of interest of d = 0.2 the researcher is 8.3 times more likely to make a Type I error
than a Type II error.
Although the original idea of designing studies that control Type I and Type II error rates
was that researchers would need to justify their error rates (Neyman & Pearson, 1933), a
common heuristic is to set the Type I error rate to 0.05 and the Type II error rate to 0.20,
meaning that a Type I error is 4 times as unlikely as a Type II error. This default use of 80%
power (or a Type II error rate/𝛽of 0.20) is based on a personal preference of Cohen (1988),
who writes:
It is proposed here as a convention that, when the investigator has no
other basis for setting the desired power value, the value .80 be used. This
means that 𝛽is set at .20. This arbitrary but reasonable value is offered
for several reasons (Cohen, 1965, pp. 98-99). The chief among them
takes into consideration the implicit convention for 𝛼of .05. The 𝛽of
.20 is chosen with the idea that the general relative seriousness of these
two kinds of errors is of the order of .20/.05, i.e., that Type I errors are
of the order of four times as serious as Type II errors. This .80 desired
power convention is offered with the hope that it will be ignored whenever
an investigator can find a basis in his substantive concerns in his specific
research investigation to choose a value ad hoc.
We see that conventions are built on conventions: the norm to aim for 80% power is built
on the norm to set the alpha level at 5%. What we should take away from Cohen is not that
we should aim for 80% power, but that we should justify our error rates based on the relative
seriousness of each error. This is where compromise power analysis comes in. If you share
Cohen’s belief that a Type I error is 4 times as serious as a Type II error, and building on
our earlier study on 2000 employees, it makes sense to adjust the Type I error rate when
the Type II error rate is low for all effect sizes of interest (Cascio & Zedeck, 1983). Indeed,
Erdfelder et al. (1996) created the G*Power software in part to give researchers a tool to
perform compromise power analysis.
223

<!-- p.234 -->
Chapter 8. Sample Size Justification
Figure 8.9: Compromise power analysis in G*Power.
Figure 8.9 illustrates how a compromise power analysis is performed in G*Power when a
Type I error is deemed to be equally costly as a Type II error (that is, when the 𝛽/𝛼ratio = 1),
which for a study with 1000 observations per condition would lead to a Type I error and a
Type II error of 0.0179. As Faul, Erdfelder, Lang, and Buchner (2007) write:
224

<!-- p.235 -->
8.21. Compromise Power Analysis
Of course, compromise power analyses can easily result in unconventional
significance levels greater than 𝛼= .05 (in the case of small samples or
effect sizes) or less than 𝛼= .001 (in the case of large samples or effect
sizes). However, we believe that the benefit of balanced Type I and Type II
error risks often offsets the costs of violating significance level conventions.
This brings us to the second situation where a compromise power analysis can be useful,
which is when we know the statistical power in our study is low. Although it is highly
undesirable to make decisions when error rates are high, if one finds oneself in a situation
where a decision must be made based on little information, Winer (1962) writes:
The frequent use of the .05 and .01 levels of significance is a matter of
convention having little scientific or logical basis. When the power of tests
is likely to be low under these levels of significance, and when Type I and
Type II errors are of approximately equal importance, the .30 and .20
levels of significance may be more appropriate than the .05 and .01 levels.
For example, if we plan to perform a two-sided t test, can feasibly collect at most 50 obser-
vations in each independent group, and expect a population effect size of 0.5, we would
have 70% power if we set our alpha level to 0.05. Alternatively, using compromise power
analysis, we can choose to weigh both types of error equally (𝛽/𝛼ratio = 1) by setting both
the alpha level and Type II error rate to 0.149. Doing so, we would have 85.10% power
to detect the expected population effect size of d = 0.5 instead. The choice of 𝛼and 𝛽in
a compromise power analysis can be extended to take prior probabilities of the null and
alternative hypothesis into account (Maier & Lakens, 2022; Miller & Ulrich, 2019; Murphy
et al., 2014).
A compromise power analysis requires a researcher to specify the sample size. This sample
size itself requires a justification, so a compromise power analysis will typically be performed
together with a resource constraint justification for a sample size. It is especially important
to perform a compromise power analysis if your resource constraint justification is strongly
based on the need to make a decision, in which case a researcher should think carefully
about the Type I and Type II error rates stakeholders are willing to accept. However, a
compromise power analysis also makes sense if the sample size is very large, but a researcher
did not have the freedom to set the sample size. This might happen if, for example, data
collection is part of a larger international study and the sample size is based on other research
questions. In designs where the Type II error rate is very small (and power is very high) some
statisticians have also recommended to lower the alpha level to prevent Lindley’s paradox, a
situation where a significant effect (p < 𝛼) is evidence for the null hypothesis (Good, 1992;
Jeffreys, 1939). Lowering the alpha level as a function of the statistical power of the test can
225

<!-- p.236 -->
Chapter 8. Sample Size Justification
prevent this paradox, providing another argument for a compromise power analysis when
sample sizes are large (Maier & Lakens, 2022). Finally, a compromise power analysis needs a
justification for the effect size, either based on a smallest effect size of interest or an effect size
that is expected. Table 8.7 lists three aspects that should be discussed alongside a reported
compromise power analysis.
Table 8.7: Overview of recommendations when justifying error rates based on a compromise
power analysis.
What to take into account
How to take it into account?
What is the justification for the sample size?
Specify why a specific sample size is collected
(e.g., based on resource constraints or other
factors that determined the sample size).
What is the justification for the effect size?
Is the effect size based on a smallest effect
size of interest or an expected effect size?
What is the desired ratio of Type I vs Type II
error rates?
Weigh the relative costs of a Type I and a
Type II error by carefully evaluating the
consequences of each type of error.
8.22 What to do if Your Editor Asks for Post-hoc Power?
Post-hoc, retrospective, or observed power is used to describe the statistical power of the test
that is computed assuming the effect size that has been estimated from the collected data
is the true effect size (Lenth, 2007; Zumbo & Hubley, 1998). Post-hoc power is therefore
not performed before looking at the data, based on effect sizes that are deemed interesting,
as in an a-priori power analysis, and it is unlike a sensitivity power analysis where a range
of interesting effect sizes is evaluated. Because a post-hoc or retrospective power analysis
is based on the effect size observed in the data that has been collected, it does not add any
information beyond the reported p value, but it presents the same information in a different
way. Despite this fact, editors and reviewers often ask authors to perform post-hoc power
analysis to interpret non-significant results. This is not a sensible request, and whenever it
is made, you should not comply with it. Instead, you should perform a sensitivity power
analysis, and discuss the power for the smallest effect size of interest and a realistic range of
expected effect sizes.
Post-hoc power is directly related to the p value of the statistical test (Hoenig & Heisey, 2001).
For a z test where the p value is exactly 0.05, post-hoc power is always 50%. The reason for
this relationship is that when a p value is observed that equals the alpha level of the test (e.g.,
0.05), the observed z score of the test is exactly equal to the critical value of the test (e.g.,
z = 1.96 in a two-sided test with a 5% alpha level). Whenever the alternative hypothesis is
centered on the critical value half the values we expect to observe if this alternative hypothesis
226
