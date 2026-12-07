# Preregistration and Transparency > Journal Article Reporting Standards

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 405-408. Cite as [Lakens/177_journal_article_reporting_standards.md p.N].

<!-- p.405 -->
13.4. Journal Article Reporting Standards
Author Note on the title page that includes “Registration information if the study has been
registered”. The method and result sections receive a lot of attention in JARS, and these
two sections also deserve a lot of attention in a preregistration. Remember that a severe
test has a high probability of finding a predicted effect if the prediction is correct, and a
high probability of not finding a predicted effect if the prediction is incorrect. Practices that
inflate the Type 1 error rate increase the possibility of finding a predicted effect if a prediction
is actually wrong. Low power, unreliable measures, a flawed procedure, or a bad design
increase the possibility of not finding an effect when the prediction was actually correct.
Incorrect analyses risk answering a question that is unrelated to the prediction researchers
set out to test (sometimes referred to as a Type 3 error). As we see, JARS aims to address
these threats to the severity of a test by asking authors to provide detailed information in
their methods and results sections.
13.4 Journal Article Reporting Standards
Although in the following I will focus on quantitative experimental studies with random
assignment to conditions (you can download the JARS table here), JARS includes tables
for experiments without randomization, clinical trials, longitudinal designs, meta-analyses,
and replication studies. The following items in the JARS table are relevant for a preregistra-
tion:
1. Describe the unit of randomization and the procedure used to generate the random
assignment sequence, including details of any restriction (e.g., blocking, stratification).
2. Report inclusion and exclusion criteria, including any restrictions based on demographic
characteristics.
This prevents flexibility concerning the participants that will be included in the final analy-
sis.
3. Describe procedures for selecting participants, including
• Sampling method if a systematic sampling plan was implemented
• Percentage of the sample approached that actually participated
You might often not know what percentage of the sample you approach will participate,
and getting this information might require some pilot data, as you might not be able to
reach the desired final sample size (see below) with the sampling plan.
4. Describe the sample size, power, and precision, including
• Intended sample size
• Determination of sample size, including
– Power analysis, or methods used to determine precision of parameter estimates
– Explanation of any interim analyses and stopping rules employed
395

<!-- p.406 -->
Chapter 13. Preregistration and Transparency
Clearly stating the intended sample size prevents practices such as optional stopping, which
inflate the Type 1 error rate. Be aware (or if not, JARS will remind you) that you might end
up with an achieved sample size that differs from the intended sample size, and consider
possible reasons why you might not manage to collect the intended sample size. A sample
size needs to be justified, as do the assumptions in a power analysis (e.g., is the expected effect
size realistic, or is the smallest effect size of interest indeed of interest to others?). If you used
sequential analyses, specify how you controlled the Type 1 error rate while analyzing the
data repeatedly as it came in.
Because there is a range of possible sample size justifications, I recommend using the online
Shiny app that accompanies the sample size justification chapter. The Shiny app can be
found here. The Shiny app guides you through four steps.
First, researchers should specify the population they are sampling from. To describe the
sample, researchers can simply follow the JARS guidelines, such as the Quantitative Design
Reporting Standards:
Report major demographic characteristics (e.g., age, sex, ethnicity, socioe-
conomic status) and important topic-specific characteristics (e.g., achieve-
ment level in studies of educational interventions). In the case of animal
research, report the genus, species, and strain number or other specific
identification, such as the name and location of the supplier and the
stock designation. Give the number of animals and the animals’ sex,
age, weight, physiological condition, genetic modification status, geno-
type, health-immune status, drug or test naivete, and previous procedures
to which the animal may have been subjected. Report inclusion and
exclusion criteria, including any restrictions based on demographic char-
acteristics.
Researchers should also indicate if they can collect data from the entire sample (in which
case the sample size justification is completed), and if not, which resource limitations they
have (e.g., the time and money they have available for data collection).
In the second step, researchers should consider which effects of interest they can specify.
Ideally, they are able to determine a smallest effect size of interest, but other approaches can
alsobeused. Inthethirdstepresearchersspecifyaninferential goalsuchastestahypothesis,
or measure an effect with accuracy. Finally, researchers should specify the total sample size
(based on the number of participants and the number of observations per participant) and
explain the informational value of the study (e.g., why is the sample size large enough to
yield an informative answer to the research question?). After filling out the relevant fields in
the Shiny app, researchers can download a PDF file that contains a complete sample size
396

<!-- p.407 -->
13.4. Journal Article Reporting Standards
justification.
5. Describe planned data diagnostics, including
• Criteria for post-data collection exclusion of participants, if any
• Criteria for deciding when to infer missing data and methods used for imputation
of missing data
• Defining and processing of statistical outliers
• Analyses of data distributions
• Data transformations to be used, if any
After collecting the data, the first step is to examine the data quality, and test assumptions
for the planned analytic methods. It is common to exclude data from participants who
did not follow instructions, and these decision procedures should be prespecified. At each
preregistration you will discover additional unforeseen consequences that will be added to
these sections. If data is missing, you might not want to remove a participant entirely, but
use a method to impute missing data. Because outliers can have an undue influence on the
results, you might want to preregister ways to mitigate the impact of outliers. For practical
recommendations on how to classify, detect, and manage outliers, see (Leys et al., 2019).
If you are planning to perform statistical tests that have assumptions (e.g., the assumption
of normality for Welch’s t-test) you need to preregister how you will decide whether these
assumptions are met, and if not, what you will do.
6. Describe the analytic strategy for inferential statistics and protection against experiment-
wise error for
• Primary hypotheses
• Secondary hypotheses
• Exploratory hypotheses
The difference between these three levels of hypotheses is not adequately explained in the
JARS material, but H. Cooper (2020) explains the distinction a bit more, although it
remains quite vague. The way I would distinguish these three categories is as follows. First,
a study is designed to answer a primary hypothesis. The Type 1 and Type 2 error rates for
this primary hypothesis are as low as the researcher can afford to make them. Secondary
hypotheses are questions that a researcher considers interesting when planning the study,
but that are not the main goal of the study. Secondary hypotheses might concern additional
variables that are collected, or even sub-group analyses that are deemed interesting from the
outset. For these hypotheses, the Type 1 error rate is still controlled at a level the researchers
consider justifiable. However, the Type 2 error rate is not controlled for secondary analyses.
The effect that is expected on additional variables might be much smaller than the effect for
the primary hypothesis, or analyses on subgroups will have smaller sample sizes. Therefore,
the study will yield an informative answer if a significant effect is observed, but a non-
significant effect can not be interpreted because the study lacked power (both to reject
the null hypothesis, are for an equivalence test). By labeling a question as a secondary
397

<!-- p.408 -->
Chapter 13. Preregistration and Transparency
hypothesis, a researcher specifies in advance that non-significant effects will not lead to clear
conclusions.
Finally, there is a left-over category of analyses that are performed in an article. I would refer
to this category as exploratory results, not exploratory hypotheses, because a researcher
might not have hypothesized these analyses at all, but comes up with these tests during
data analysis. JARS requires researchers to report such results ‘in terms of both substantive
findings and error rates that may be uncontrolled’. An exploratory result might be deemed
impressive by readers, or not, depending on their prior belief, but it has not been severely
tested (Ditroilo et al., 2025). All findings need to be independently replicated if we want
to be able to build on them - but all else equal, this requirement is more imminent for
exploratory results.
13.5 Deviating from a Preregistration
Although some researchers manage to report a study that was performed exactly in line with
their preregistration, many researchers deviate from their preregistration when they perform
their study and analyze their data (Akker et al., 2023). Common reasons for deviations
are collected sample sizes that do not match the preregistered sample size, excluding data
from the analysis for reasons not prespecified, performing a different statistical test than
preregistered, or implementing changes to the analysis plan due to errors during the data
collection. A deviation from a preregistration would occur when researchers preregistered to
analyzealldata, butafterinspectionofthedata, decidetoexcludeasubsetoftheobservations,
and subsequently use the results of the analysis based on a subset of the data as the basis of
their claim, while the analysis they originally planned is ignored.
The goal of a statistical hypothesis test in an error statistical philosophy is to make valid
claims that are severely tested (Mayo & Spanos, 2011). One justifiable reason to deviate
from a preregistered statistical analysis plan is to increase the validity of the scientific claim
– even if doing so comes at the expense of the severity of the test. Validity refers to “the
approximate truth of an inference” (Shadish et al., 2001). When researchers can make a
convincing argument that the preregistered analysis plan leads to a statistical test with low
validity, a less severe but more valid test of the hypothesis might lead to a claim that has
more verisimilitude, or truth-likeness (Niiniluoto, 1998).
Both validity, which is a property of the inference, and severity, which is a property of the test
are continuous dimensions. A statistical test can be more or less severe, and the inference can
be more or less valid. It is important to note that in practice a claim based on a hypothesis
test that contains a deviation from a preregistration will be more severely tested than a claim
based on a non-preregistered test. Such deviations should not just be reported, but the
consequences of the deviation should also be evaluated. Table 1 provides four examples of
tests with lower or higher severity and lower or higher validity.
398
