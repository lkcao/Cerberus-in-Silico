# Sample Size Justification > Resource Constraints

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 205-208. Cite as [Lakens/096_resource_constraints.md p.N].

<!-- p.205 -->
8.4. Measuring (Almost) the Entire Population
the cost-benefit analysis is not always made explicit in reported sample size justifications, the
value of information perspective is almost always implicitly the underlying framework that
sample size justifications are based on. Throughout the subsequent discussion of sample
size justifications, the importance of considering the value of information given inferential
goals will repeatedly be highlighted.
8.4 Measuring (Almost) the Entire Population
In some instances it might be possible to collect data from (almost) the entire population
under investigation. For example, researchers might use census data, are able to collect data
from all employees at a firm or study a small population of top athletes. Whenever it is possi-
ble to measure the entire population, the sample size justification becomes straightforward:
the researcher used all the data that is available.
8.5 Resource Constraints
A common reason for the number of observations in a study is that resource constraints
limit the amount of data that can be collected at a reasonable cost (Lenth, 2001). In practice,
sample sizes are always limited by the resources that are available. Researchers practically
always have resource limitations, and therefore even when resource constraints are not the
primary justification for the sample size in a study, it is always a secondary justification.
Despite the omnipresence of resource limitations, the topic often receives little attention
in texts on experimental design (for an example of an exception, see Metin Bulus & Dong
(2021)). This might make it feel like acknowledging resource constraints is not appropriate,
but the opposite is true: Because resource limitations always play a role, a responsible
scientistcarefullyevaluatesresourceconstraintswhendesigningastudy. Resourceconstraint
justifications are based on a trade-off between the costs of data collection, and the value
of having access to the information the data provides. Even if researchers do not explicitly
quantify this trade-off, it is revealed in their actions. For example, researchers rarely spend
all the resources they have on a single study. Given resource constraints, researchers are
confrontedwithanoptimizationproblemofhowtospendresourcesacrossmultipleresearch
questions.
Time and money are two resource limitations all scientists face. A PhD student has a certain
time to complete a PhD thesis, and is typically expected to complete multiple research lines
in this time. In addition to time limitations, researchers have limited financial resources that
often directly influence how much data can be collected. A third limitation in some research
lines is that there might simply be a very small number of individuals from whom data
can be collected, such as when studying patients with a rare disease. A resource constraint
justification puts limited resources at the center of the justification for the sample size that
195

<!-- p.206 -->
Chapter 8. Sample Size Justification
will be collected, and starts with the resources a scientist has available. These resources are
translated into an expected number of observations (N) that a researcher expects they will
be able to collect with an amount of money in a given time. The challenge is to evaluate
whether collecting N observations is worthwhile. How do we decide if a study will be
informative, and when should we conclude that data collection is not worthwhile?
When evaluating whether resource constraints make data collection uninformative, re-
searchers need to explicitly consider which inferential goals they have when collecting data
(Parker & Berman, 2003). Having data always provides more knowledge about the research
question than not having data, so in an absolute sense, all data that is collected has value.
However, it is possible that the benefits of collecting the data are outweighed by the costs of
data collection.
It is most straightforward to evaluate whether data collection has value when we know for
certain that someone will make a decision, with or without data. In such situations any
additional data will reduce the error rates of a well-calibrated decision process, even if only
ever so slightly. For example, without data we will not perform better than a coin flip if we
guess which of two conditions has a higher true mean score on a measure. With some data,
we can perform better than a coin flip by picking the condition that has the highest mean.
With a small amount of data we would still very likely make a mistake, but the error rate is
smaller than without any data. In these cases, the value of information might be positive, as
long as the reduction in error rates is more beneficial than the cost of data collection.
Another way in which a small dataset can be valuable is if its existence eventually makes it
possible to perform a meta-analysis (Maxwell & Kelley, 2011). This argument in favor of
collecting a small dataset requires 1) that researchers share the data in a way that a future
meta-analyst can find it, and 2) that there is a decent probability that someone will perform
a high-quality meta-analysis that will include this data in the future (S. D. Halpern et al.,
2002). The uncertainty about whether there will ever be such a meta-analysis should be
weighed against the costs of data collection.
One way to increase the probability of a future meta-analysis is if researchers commit to
performing this meta-analysis themselves, by combining several studies they have performed
into a small-scale meta-analysis (Cumming, 2014). For example, a researcher might plan
to repeat a study for the next 12 years in a class they teach, with the expectation that after
12 years a meta-analysis of 12 studies would be sufficient to draw informative inferences
(but see ter Schure & Grünwald (2019)). If it is not plausible that a researcher will collect all
the required data by themselves, they can attempt to set up a collaboration where fellow
researchers in their field commit to collecting similar data with identical measures. If it is
not likely that sufficient data will emerge over time to reach the inferential goals, there might
be no value in collecting the data.
Even if a researcher believes it is worth collecting data because a future meta-analysis will
be performed, they will most likely perform a statistical test on the data. To make sure
their expectations about the results of such a test are well-calibrated, it is important to
consider which effect sizes are of interest, and to perform a sensitivity power analysis to
196

<!-- p.207 -->
8.5. Resource Constraints
evaluate the probability of a Type II error for effects of interest. From the six ways to
evaluate which effect sizes are interesting that will be discussed in the second part of this
review, it is useful to consider the smallest effect size that can be statistically significant,
the expected width of the confidence interval around the effect size, and effects that can
be expected in a specific research area, and to evaluate the power for these effect sizes in a
sensitivity power analysis. If a decision or claim is made, a compromise power analysis is
worthwhile to consider when deciding upon the error rates while planning the study. When
reporting a resource constraints sample size justification it is recommended to address the
five considerations in Table 8.3). Addressing these points explicitly facilitates evaluating if
the data is worthwhile to collect. To make it easier to address all relevant points explicitly,
an interactive form to implement the recommendations in this chapter can be found at
https://shiny.ieis.tue.nl/sample_size_justification/.
Table 8.3: Overview of recommendations when reporting a sample size justification based
on resource constraints.
What to address
How to address it?
Will a future meta-analysis be performed?
Consider the plausibility that sufficient
highly similar studies will be performed in
the future to make a meta-analysis possible.
Will a decision or claim be made regardless
of the amount of data that is available?
If a decision is made then any data that is
collected will reduce error rates. Consider
using a compromise power analysis to
determine Type I and Type II error rates.
Are the costs worth the reduction in errors?
What is the critical effect size?
Report and interpret the critical effect size,
with a focus on whether a expected effect
sizes could yield significant results. If not
indicate the interpretation of the data will
not be based on p values.
What is the width of the confidence
interval?
Report and interpret the width of the
confidence interval. What will an estimate
with this much uncertainty be useful for? If
the null hypothesis is true, would rejecting
effects outside of the confidence interval be
worthwhile (ignoring how a design might
have low power to actually test against these
values)?
197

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
