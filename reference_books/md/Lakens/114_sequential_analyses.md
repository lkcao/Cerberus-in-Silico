# Sample Size Justification > Sequential Analyses

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 238-238. Cite as [Lakens/114_sequential_analyses.md p.N].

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
