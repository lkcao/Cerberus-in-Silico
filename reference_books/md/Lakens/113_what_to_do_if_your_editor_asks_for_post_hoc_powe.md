# Sample Size Justification > What to do if Your Editor Asks for Post-hoc Power?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 236-238. Cite as [Lakens/113_what_to_do_if_your_editor_asks_for_post_hoc_powe.md p.N].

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

<!-- p.237 -->
8.22. What to do if Your Editor Asks for Post-hoc Power?
is true fall below the critical value, and half fall above the critical value. Therefore, a test
where we observed a p value identical to the alpha level will have exactly 50% power in a
post-hoc power analysis, as the analysis assumes the observed effect size is true.
For other statistical tests, where the alternative distribution is not symmetric (such as for the
t test, where the alternative hypothesis follows a non-central t distribution, see Figure 8.6), a
p = 0.05 does not directly translate to an observed power of 50%, but by plotting post-hoc
power against the observed p value we see that the two statistics are always directly related. As
Figure 8.10 shows, if the p value is non-significant (i.e., larger than 0.05) the observed power
will be less than approximately 50% in a t test. Lenth (2007) explains how observed power is
also completely determined by the observed p value for F tests, although the statement that
a non-significant p value implies a power less than 50% no longer holds.
p value
Observed power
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
Figure 8.10: Relationship between p values and power for an independent t test with alpha
= 0.05 and n = 10.
227

<!-- p.238 -->
Chapter 8. Sample Size Justification
When editors or reviewers ask researchers to report post-hoc power analyses they would like
to be able to distinguish between true negatives (concluding there is no effect, when there
is no effect) and false negatives (a Type II error, concluding there is no effect, when there
actually is an effect). Since reporting post-hoc power is just a different way of reporting the
p value, reporting the post-hoc power will not provide an answer to the question editors are
asking (Hoenig & Heisey, 2001; Lenth, 2007; Schulz & Grimes, 2005; Yuan & Maxwell,
2005). To be able to draw conclusions about the absence of a meaningful effect, one should
perform an equivalence test, and design a study with high power to reject the smallest
effect size of interest. Alternatively, if no smallest effect size of interest was specified when
designing the study, researchers can report a sensitivity power analysis.
8.23 Sequential Analyses
Whenever the sample size is justified based on an a-priori power analysis it can be very
efficient to collect data in a sequential design. Sequential designs control error rates across
multiple looks at the data (e.g., after 50, 100, and 150 observations have been collected)
and can reduce the average expected sample size that is collected compared to a fixed design
where data is only analyzed after the maximum sample size is collected (Proschan et al.,
2006; Wassmer & Brannath, 2016). Sequential designs have a long history (Dodge & Romig,
1929), and exist in many variations, such as the Sequential Probability Ratio Test (Wald,
1945), combining independent statistical tests (Westberg, 1985), group sequential designs
(Jennison & Turnbull, 2000), sequential Bayes factors (Schönbrodt et al., 2017), and safe
testing (Grünwald et al., 2019). Of these approaches, the Sequential Probability Ratio Test is
most efficient if data can be analyzed after every observation (Schnuerch & Erdfelder, 2020).
Group sequential designs, where data is collected in batches, provide more flexibility in data
collection, error control, and corrections for effect size estimates (Wassmer & Brannath,
2016). Safe tests provide optimal flexibility if there are dependencies between observations
(ter Schure & Grünwald, 2019).
Sequential designs are especially useful when there is considerable uncertainty about the
effect size, or when it is plausible that the true effect size is larger than the smallest effect size
of interest the study is designed to detect (Lakens, 2014). In such situations data collection
has the possibility to terminate early if the effect size is larger than the smallest effect size of
interest, but data collection can continue to the maximum sample size if needed. Sequential
designs can prevent waste when testing hypotheses, both by stopping early when the null
hypothesis can be rejected, as by stopping early if the presence of a smallest effect size of
interest can be rejected (i.e., stopping for futility). Group sequential designs are currently
the most widely used approach to sequential analyses, and can be planned and analyzed
using rpact or gsDesign. Shiny apps are available for both rpact and gsDesign.
228
