# Sample Size Justification > Increasing Power Without Increasing the Sample Size

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 238-242. Cite as [Lakens/115_increasing_power_without_increasing_the_sample_s.md p.N].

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

<!-- p.239 -->
8.24. Increasing Power Without Increasing the Sample Size
8.24 Increasing Power Without Increasing the Sample Size
The most straightforward approach to increase the informational value of studies is to
increase the sample size. Because resources are often limited, it is also worthwhile to explore
different approaches to increasing the power of a test without increasing the sample size.
The first option is to use directional (one-sided) tests where relevant, instead of two-sided
tests. Researchers often make directional predictions, such as ‘we predict X is larger than Y’.
The statistical test that logically follows from this prediction is a directional (or one-sided) t
test. A directional test moves the Type I error rate to one side of the tail of the distribution,
which lowers the critical value, and therefore requires less observations to achieve the same
statistical power.
Although there is some discussion about when directional tests are appropriate, they are
perfectly defensible from a Neyman-Pearson perspective on hypothesis testing (Cho & Abe,
2013), which makes a (preregistered) directional test a straightforward approach to both
increase the power of a test, as the riskiness of the prediction. However, there might be
situations where you do not want to ask a directional question. Sometimes, especially in
research with applied consequences, it might be important to examine if a null effect can be
rejected, even if the effect is in the opposite direction as predicted. For example, when you are
evaluating a recently introduced educational intervention, and you predict the intervention
will increase the performance of students, you might want to explore the possibility that
students perform worse, to be able to recommend abandoning the new intervention. In
such cases it is also possible to distribute the error rate in a ‘lop-sided’ manner, for example
assigning a stricter error rate to effects in the negative than in the positive direction (Rice &
Gaines, 1994).
Another approach to increase the power without increasing the sample size, is to increase the
alpha level of the test, as explained in the section on compromise power analysis. Obviously,
this comes at an increased probability of making a Type I error. The risk of making either
type of error should be carefully weighed, which typically requires taking into account the
prior probability that the null hypothesis is true (Cascio & Zedeck, 1983; Miller & Ulrich,
2019; Mudge et al., 2012; Murphy et al., 2014). If you have to make a decision, or want to
make a claim, and the data you can feasibly collect is limited, increasing the alpha level is
justified, either based on a compromise power analysis, or based on a cost-benefit analysis
(Baguley, 2004; Field et al., 2004).
Another widely recommended approach to increase the power of a study is use a within
participant design where possible. In almost all cases where a researcher is interested in
detecting a difference between groups, a within participant design will require collecting
less participants than a between participant design. The reason for the decrease in the
sample size is explained by the equation below from Maxwell et al. (2017). The number of
participants needed in a two group within-participants design (NW) relative to the number
of participants needed in a two group between-participants design (NB), assuming normal
distributions, is:
229

<!-- p.240 -->
Chapter 8. Sample Size Justification
𝑁𝑊= 𝑁𝐵(1 −𝜌)
2
The required number of participants is divided by two because in a within-participants
design with two conditions every participant provides two data points. The extent to which
this reduces the sample size compared to a between-participants design also depends on
the correlation between the dependent variables (e.g., the correlation between the measure
collected in a control task and an experimental task), as indicated by the (1-𝜌) part of the
equation. If the correlation is 0, a within-participants design simply needs half as many
participants as a between participant design (e.g., 64 instead 128 participants). The higher
the correlation, the larger the relative benefit of within-participants designs, and whenever
the correlation is negative (up to -1) the relative benefit disappears.
In Figure 8.11 we see two normally distributed scores with a mean difference of 6, where the
standard deviation of each mean is 15, and the correlation between the measurements is 0.
The standard deviation of the difference score is √2 times as large as the standard deviation
in each measurement, and indeed, 15×√2 = 21.21, which is rounded to 21. This situation
where the correlation between measurements is zero equals the situation in an independent
t-test, where the correlation between measurements is not taken into account.
60
80
100 120 140
IQ
Count
Mean X = 100 (SD = 15 )
Mean Y = 106 (SD = 15 )
−80−60−40−20 0 20 40 60 80
IQ dif
Count
Mean = −6 
SD = 21
40
60
80
100
120
140
160
40 60 80 100 120 140 160
IQ twin 1
IQ twin 2
Correlation = 0
Figure 8.11: Distributions of two dependent groups with means 100 and 106 and a standard
deviation of 15, distribution of the differences, and correlation of 0.
In Figure 8.12 we can see what happens when the two variables are correlated, for example
with r = 0.7. Nothing has changed when we plot the means. The correlation between
measurements is now strongly positive, and the important difference is in the standard
deviation of the difference scores, which is 11 instead of 21 in the uncorrelated example.
Because the standardized effect size is the difference divided by the standard deviation, the
effect size (Cohen’s 𝑑𝑧in within designs) is larger in this test than in the uncorrelated test.
230

<!-- p.241 -->
8.24. Increasing Power Without Increasing the Sample Size
60 80 100120140
IQ
Count
Mean X = 100 (SD = 15 )
Mean Y = 106 (SD = 15 )
−80−60−40−20 0 20 40 60 80
IQ dif
Count
Mean = −6 
SD = 11
40
60
80
100
120
140
160
IQ twin 2
40 60 80 100 120 140 160
IQ twin 1
Correlation = 0.7
Figure 8.12: Distributions of two independent groups with means 100 and 106 and a stan-
dard deviation of 15, distribution of the differences, and correlation of 0.7.
The correlation between dependent variables is an important aspect of within designs. I
recommend explicitly reporting the correlation between dependent variables in within
designs (e.g., participants responded significantly slower (M = 390, SD = 44) when they
used their feet than when they used their hands (M = 371, SD = 44, r = .953), t(17) = 5.98, p
< 0.001, Hedges’ g = 0.43, 𝑀𝑑𝑖𝑓𝑓= 19, 95% CI [12; 26]). Since most dependent variables in
within designs in psychology are positively correlated, within designs will increase the power
you can achieve given the sample size you have available. Use within-designs when possible,
but weigh the benefits of higher power against the downsides of order effects or carryover
effects that might be problematic in a within-subject design (Maxwell et al., 2017).
You can use this Shiny app to play around with different means, standard deviations, and
correlations, and see the effect of the distribution of the difference scores.
In general, the smaller the variation, the larger the standardized effect size (because we are
dividing the raw effect by a smaller standard deviation) and thus the higher the power given
the same number of observations. Some additional recommendations are provided in the
literature (Allison et al., 1997; Bausell & Li, 2002; Hallahan & Rosenthal, 1996), such as:
1. Use better ways to screen participants for studies where participants need to be
screened before participation.
2. Assign participants unequally to conditions (if data in the control condition is much
cheaper to collect than data in the experimental condition, for example).
3. Use reliable measures that have low error variance (Williams et al., 1995).
4. Smart use of preregistered covariates (Meyvis & Van Osselaer, 2018).
It is important to consider if these ways to reduce the variation in the data do not come at
too large a cost for external validity. For example, in an intention-to-treat analysis in ran-
231

<!-- p.242 -->
Chapter 8. Sample Size Justification
domized controlled trials participants who do not comply with the protocol are maintained
in the analysis such that the effect size from the study accurately represents the effect of
implementing the intervention in the population, and not the effect of the intervention
only on those people who perfectly follow the protocol (Gupta, 2011). Similar trade-offs
between reducing the variance and external validity exist in other research areas.
8.25 Know Your Measure
Although it is convenient to talk about standardized effect sizes, it is generally preferable
if researchers can interpret effects in the raw (unstandardized) scores, and have knowledge
about the standard deviation of their measures (Baguley, 2009; Lenth, 2001). To make it
possible for a research community to have realistic expectations about the standard deviation
of measures they collect, it is beneficial if researchers within a research area use the same
validated measures. This provides a reliable knowledge base that makes it easier to plan for a
desired accuracy, and to use a smallest effect size of interest on the unstandardized scale in
an a-priori power analysis.
In addition to knowledge about the standard deviation it is important to have knowledge
about the correlations between dependent variables (for example because Cohen’s dz for a
dependent t test relies on the correlation between means). The more complex the model,
the more aspects of the data-generating process need to be known to make predictions. For
example, in hierarchical models researchers need knowledge about variance components to
be able to perform a power analysis (DeBruine & Barr, 2021; Westfall et al., 2014). Finally, it
is important to know the reliability of your measure (Parsons et al., 2019), especially when
relying on an effect size from a published study that used a measure with different reliability,
or when the same measure is used in different populations, in which case it is possible that
measurement reliability differs between populations. With the increasing availability of
open data, it will hopefully become easier to estimate these parameters using data from
earlier studies.
If we calculate a standard deviation from a sample, this value is an estimate of the true value
in the population. In small samples, our estimate can be quite far off, while due to the law
of large numbers, as our sample size increases, we will be measuring the standard deviation
more accurately. Since the sample standard deviation is an estimate with uncertainty, we can
calculateaconfidenceintervalaroundtheestimate(Smithson, 2003), anddesignpilotstudies
that will yield a sufficiently reliable estimate of the standard deviation. The confidence
interval for the variance 𝜎2 is provided in the following formula, and the confidence for the
standard deviation is the square root of these limits:
(𝑁−1)𝑠2/𝜒2
𝑁−1∶𝛼/2, (𝑁−1)𝑠2/𝜒2
𝑁−1∶1−𝛼/2
232
