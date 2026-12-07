# Meta-analysis > Improving the reproducibility of meta-analyses

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 357-359. Cite as [Lakens/161_improving_the_reproducibility_of_meta_analyses.md p.N].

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

<!-- p.358 -->
Chapter 11. Meta-analysis
Facilitate cumulative science
Disclose all meta-analytic data (effect sizes, sample sizes for
each condition, test statistics and degrees of freedom, means,
standard deviations, and correlations between dependent
observations) for each data point. Quote relevant text from
studies that describe the meta-analytic data to prevent
confusion, such as when one effect size is selected from a
large number of tests reported in a study. When analyzing
subgroups, include quotes from the original study that
underlie this classification, and specify any subjective
decisions.
Facilitate quality control
Specify which effect size calculations are used and which
assumptions are made for missing data (e.g., assuming equal
sample sizes in each condition, imputed values for
unreported effect sizes), if necessary for each effect size
extracted from the literature. Specify who extracted and
coded the data, knowing it is preferable that two researchers
independently extract effect sizes from the literature.
Use reporting guidelines
A minimal requirement when reporting meta-analyses is to
adhere to one of the reporting standards (e.g., PRISMA).
The reporting guidelines ask authors of meta-analyses to
report essential information that should be made available
either in the main text of the article, or by providing a
completed checklist as supplementary material during review
and after publication.
Preregister
Whenever possible, pre-register the meta-analysis research
protocol (e.g., using PROSPERO) to distinguish between
confirmatory and exploratory analyses. Perform a
prospective meta-analysis where possible.
Facilitate reproducibility
Allow others to re-analyze the data to examine how sensitive
the results are to subjective choices such as inclusion criteria.
Always include a link to data files that can be directly
analyzed with statistical software, either by providing
completely reproducible scripts containing both the data
and the reported analyses in free software (e.g., R), or at the
very minimum a spreadsheet that contains all meta-analytic
data that can easily analyzed in any statistical program.
Recruit expertise
Consider consulting a librarian before you start the literature
search, and a statistician before coding the effect sizes, for
advice on how to make the literature search and effect size
calculations reproducible.
For another open educational resource on meta-analysis in R, see Doing Meta-Analysis in
348

<!-- p.359 -->
11.11. Test Yourself
R.
11.11 Test Yourself
Q1: What is true about the standard deviation of the sample, and the standard deviation of
the mean (or the standard error)?
• (A) As the sample size increases, the standard deviation of the sample becomes
smaller, and the standard deviation of the mean (or standard error) becomes
smaller.
•
(B) As the sample size increases, the standard deviation of the sample becomes more
accurate, and the standard deviation of the mean (or standard error) becomes
smaller.
• (C) As the sample size increases, the standard deviation of the sample becomes more
smaller, and the standard deviation of the mean (or standard error) becomes
more accurate.
• (D) As the sample size increases, the standard deviation of the sample becomes more
accurate, and the standard deviation of the mean (or standard error) becomes
more accurate.
Q2: If we would perform a meta-analysis by just averaging all observed effect sizes, an effect
size of d = 0.7 from a small study with 20 observations would influence the meta-analytic
effect size estimate just as much as a d = 0.3 from a study with 2000 observations. How is
the meta-analytic effect size estimate computed instead?
• (A) Effect sizes estimates from small studies undergo a small study correction before
being included.
•
(B) Effect size estimates from small studies are ignored when computing a
meta-analytic effect size estimate.
• (C) Effect sizes are weighed based on the precision of their estimate, determined by
the standard error.
• (D) Effect sizes are weighed based on how close they are to the meta-analytic effect
size estimate, with studies further removed receiving less weight.
Q3: The size of the squares indicating effect sizes in a forest plot vary as a function of the:
349
