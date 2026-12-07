# Sample Size Justification > Know Your Measure

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 242-243. Cite as [Lakens/116_know_your_measure.md p.N].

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

<!-- p.243 -->
8.26. Conventions as meta-heuristics
Whenever there is uncertainty about parameters, researchers can use sequential designs
to perform an internal pilot study (Wittes & Brittain, 1990). The idea behind an internal
pilot study is that researchers specify a tentative sample size for the study, perform an
interim analysis, use the data from the internal pilot study to update parameters such as the
variance of the measure, and finally update the final sample size that will be collected. As
long as interim looks at the data are blinded (e.g., information about the conditions is not
taken into account) the sample size can be adjusted based on an updated estimate of the
variance without any practical consequences for the Type I error rate (Friede & Kieser, 2006;
Proschan, 2005). Therefore, if researchers are interested in designing an informative study
where the Type I and Type II error rates are controlled, but they lack information about the
standard deviation, an internal pilot study might be an attractive approach to consider (M.
Chang, 2016).
8.26 Conventions as meta-heuristics
Even when a researcher might not use a heuristic to directly determine the sample size in a
study, there is an indirect way in which heuristics play a role in sample size justifications.
Sample size justifications based on inferential goals such as a power analysis, accuracy, or a
decision all require researchers to choose values for a desired Type I and Type II error rate,
a desired accuracy, or a smallest effect size of interest. Although it is sometimes possible
to justify these values as described above (e.g., based on a cost-benefit analysis), a solid
justification of these values might require dedicated research lines. Performing such research
lines will not always be possible, and these studies might themselves not be worth the costs
(e.g., it might require less resources to perform a study with an alpha level that most peers
would consider conservatively low, than to collect all the data that would be required to
determine the alpha level based on a cost-benefit analysis). In these situations, researchers
might use values based on a convention.
When it comes to a desired width of a confidence interval, a desired power, or any other
input values required to perform a sample size computation, it is important to transparently
report the use of a heuristic or convention (for example by using the accompanying online
Shiny app). A convention such as the use of a 5% Type 1 error rate and 80% power practically
functions as a lower threshold of the minimum informational value peers are expected to
accept without any justification (whereas with a justification, higher error rates can also
be deemed acceptable by peers). It is important to realize that none of these values are
set in stone. Journals are free to specify that they desire a higher informational value in
their author guidelines (e.g., Nature Human Behavior requires Registered Reports to be
designed to achieve 95% statistical power, and my own department has required staff to
submit ERB proposals where, whenever possible, the study was designed to achieve 90%
power). Researchers who choose to design studies with a higher informational value than a
conventional minimum should receive credit for doing so.
233
