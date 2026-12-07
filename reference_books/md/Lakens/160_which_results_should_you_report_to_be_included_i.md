# Meta-analysis > Which results should you report to be included in a future meta-analysis?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 356-357. Cite as [Lakens/160_which_results_should_you_report_to_be_included_i.md p.N].

<!-- p.356 -->
Chapter 11. Meta-analysis
observations in each study, an unbiased meta-analysis can provide better statistical infer-
ences. Furthermore, including an internal meta-analysis in a multi-study paper (when all
studies are sufficiently similar) can be a way to reduce the file-drawer problem, by allowing
researchers to publish mixed results. At the same time, researchers have raised the concern
that if researchers selectively report studies when they perform an internal meta-analysis
they simply increase the flexibility in the data analysis, and are more likely to erroneously
claim support for their hypothesis (Vosgerau et al., 2019). Researchers should publish all
well-designed studies they have performed in a research line, and if the studies are similar
and unbiased, a meta-analysis will improve inferences. At the same time, the result of a
meta-analysis may be biased, and should not be interpreted as the final answer. For this
reason, an analysis of the heterogeneity of effect size estimates, and the use of statistical
techniques to detect bias, are an essential part of any meta-analysis.
11.9 Which results should you report to be included in a future
meta-analysis?
It would be a useful educational exercise for any researcher who publishes quantitative
studies to code a dozen studies for a meta-analysis. A notorious problem when performing a
meta-analysis is that researchers do not report all the results a meta-analyst needs in order to
include the study in their meta-analysis. Sometimes the original researcher can be contacted
and the missing information can be provided, but as every single study is just a data-point in
a future meta-analysis, it is best to report all the required results to be included in a future
meta-analysis.
Thesingle best approachto guaranteethatall requiredinformationfora future meta-analysis
is available to meta-analysts is to share the (anonymized) data and analysis code with the
manuscript. This will enable meta-analysts to compute any statistical information they need.
Access to individual observations allows meta-analysts to perform analyses on subgroups,
and makes it possible to perform more advanced statistical tests (Stewart & Tierney, 2002).
Finally, access to the raw data, instead of only access to the summary statistics, makes it easier
to find flawed individual studies that should not be included in a meta-analysis (Lawrence
et al., 2021). As open data becomes the norm, efforts to standardize measures and develop
specifications for datasets will facilitate the availability of raw data as input for meta-analyses.
This will also facilitate the re-use of data, and allow researchers to perform meta-analyses
unrelated to the main research question. If you want to share the raw data you will collect,
make sure you address this in your informed consent form.
When summarizing data in a scientific article, report the number of observations associated
with each statistical test. Most articles will mention the total sample size, but if some obser-
vations are removed while cleaning the data, also report the final number of observations
included in a test. When a statistical test is based on multiple conditions (e.g., a t-test), report
the sample size in each independent group. If this information is missing, meta-analysts
346

<!-- p.357 -->
11.10. Improving the reproducibility of meta-analyses
will often have to assume that the total number of observations is distributed equally across
conditions, which is not always correct. Report full test results for significant and non-
significant results (e.g., never write F < 1, ns). Write out the full test result, including an effect
size estimate, regardless of the p-value, as non-significant results are especially important to
be included in meta-analyses. When reporting effect sizes, report how they were computed
(e.g., when reporting standardized mean differences, did you compute Cohen’s d or Hedges’
g). Report exact p-values for each test, or the full test statistics that can be used to recompute
the p-value. Report means and standard deviations for each group of observations, and
for within-subject designs, report the correlation between dependent variables (which is
currently almost always never reported, but is needed to compute Cohen’s 𝑑𝑎𝑣and perform
simulation based power analyses based on the predicted data pattern). It might be useful
to use a table to summarize all statistical tests if many tests are reported, but the raw data
cannot be shared (for example in the supplemental material).
11.10 Improving the reproducibility of meta-analyses
Although meta-analyses do not provide definitive conclusions, they are typically interpreted
as state-of-the-art empirical knowledge about a specific effect or research area. Large-scale
meta-analyses often accumulate a massive number of citations and influence future research
and theory development. It is therefore essential that published meta-analyses are of the
highest possible quality.
At the same time, the conclusions from meta-analyses are often open for debate and are
subject to change as new data becomes available. We recently proposed practical recom-
mendations to increase the reproducibility of meta-analyses to facilitate quality control,
improve reporting guidelines, allow researchers to re-analyze meta-analyses based on al-
ternative inclusion criteria, and future-proof meta-analyses by making sure the collected
meta-analytic data is shared so that continuously accumulating meta-analyses can be per-
formed, and so that novel statistical techniques can be applied on the collected data as they
become available (Lakens et al., 2016). The need for the improvement in reproducibility
of meta-analysis is clear - a recent review of 150 meta-analyses in Psychological Bulletin
revealed that only 1 meta-analysis shared the statistical code (Polanin et al., 2020). This is un-
acceptable in the current day and age. In addition to inspecting how well your meta-analysis
adheres to the JARS Quantitative Meta-Analysis Reporting Standards, following the rec-
ommendations summarized in Table 11.1 should substantially improve the state-of-the-art
in meta-analyses.
Table 11.1: Six practical recommendations to improve the quality and reproducibility of
meta-analyses.
What?
How?
347
