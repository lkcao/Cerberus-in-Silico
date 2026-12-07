# Bias detection > Publication bias

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 367-370. Cite as [Lakens/165_publication_bias.md p.N].

<!-- p.367 -->
12.1. Publication bias
Some inconsistencies in data are less easy to automatically detect, but can be identified
manually. For example, N. J. L. Brown & Heathers (2017) show that many papers report
means that are not possible given the sample size (known as the GRIM test). For example,
Matti Heino noticed in a blog post that three of the reported means in the table in a classic
study by Festinger and Carlsmith are mathematically impossible. With 20 observations per
condition, and a scale from -5 to 5, all means should end in a multiple of 1/20, or 0.05. The
three means ending in X.X8 or X.X2 are not consistent with the reported sample size and
scale. Of course, such inconsistencies can be due to failing to report that there was missing
data for some of the questions, but the GRIM test has also been used to uncover scientific
misconduct.
Figure 12.2: Screenshot of the table reporting the main results from Festinger and Carlsmith,
1959.
12.1 Publication bias
Publication bias is one of the biggest challenges that science faces. Publication bias is the
practice of selectively submitting and publishing scientific research, often based on whether
or not the results are ‘statistically significant’ or not. The scientific literature is dominated by
these statistically significant results. In 1959 Sterling (1959) counted how many hypothesis
tests in 4 journals in psychology yielded significant results, and found that 286 out of 294
articles examined (i.e., 97%) rejected the null hypothesis with a statistically significant result.
A replication by Bozarth and Roberts (1972) yielded an estimate of 94%.
At the same time, we know that many studies researchers perform do not yield significant
results. When scientists only have access to significant results, but not to all results, they
357

<!-- p.368 -->
Chapter 12. Bias detection
are lacking a complete overview of the evidence for a hypothesis (Smart, 1964). In extreme
cases, selective reporting can lead to a situation where there are hundreds of statistically
significant results in the published literature, but no true effect because there are even more
non-significant studies that are not shared. This is known as the file-drawer problem,
when non-significant results are hidden away in file-drawers (or nowadays, folders on your
computer) and not available to the scientific community. Such bias is most likely to impact
the main hypothesis test a researcher reports, as whether or not they have an interesting
story to tell often depends on the result of this one test. Bias is less likely to impact papers
without a main hypothesis that needs to be significant to for the narrative in the manuscript,
for example when researchers just describe effect sizes across a large correlation table of tests
that have been performed. Every scientist should work towards solving publication bias,
because it is extremely difficult to learn what is likely to be true as long as scientists do not
share all their results. Greenwald (1975) even considers selectively reporting only significant
results an ethical violation.
Figure 12.3: Screenshot of the final sentences of Greenwald, A. G. (1975). Consequences
of prejudice against the null hypothesis. Psychological Bulletin, 82(1), 1–20.
Publication bias can only be fixed by making all your research results available to fellow
scientists, irrespective of the p-value of the main hypothesis test. Registered Reports are
one way to combat publication bias, as this type of scientific article is reviewed based on the
introduction, method, and statistical analysis plan, before the data is collected (Chambers
& Tzavella, 2022; Nosek & Lakens, 2014). After peer review by experts in the field, who
might suggest improvements to the design and analysis, the article can get an ‘in principle
acceptance’, which means that as long as the research plan is followed, the article will be
published, regardless of the results. This should facilitate the publication of null results, and
as shown in Figure 12.4, an analysis of the first published Registered Reports in psychology
revealed that 31 out of 71 (44%) articles observed positive results, compared to 146 out of
358

<!-- p.369 -->
12.1. Publication bias
152 (96%) of comparable standard scientific articles published during the same time period
(Scheel, Schijen, et al., 2021).
Figure 12.4: Positive result rates for standard reports and Registered Reports. Error bars
indicate 95% confidence intervals around the observed positive result rate.
In the past, Registered Reports did not exist, and scientists did not share all results (Franco
et al., 2014; Greenwald, 1975; Sterling, 1959), and as a consequence, we have to try to detect
the extent to which publication bias impacts our ability to accurately evaluate the literature.
Meta-analyses should always carefully examine the impact of publication bias on the meta-
analytic effect size estimate - even though only an estimated 57% of meta-analyses published
in Psychological Bulletin between 1990 to 2017 report that they assessed publication bias
(Polanin et al., 2020). In more recent meta-analyses published in educational research, 82%
used bias detection tests, but the methods used were typically far from the state-of-the-art
(Ropovik et al., 2021). Several techniques to detect publication bias have been developed,
and this continues to be a very active field of research. All techniques are based on specific
assumptions, which you should consider before applying a test (Carter et al., 2019). There
is no silver bullet: None of these techniques can fix publication bias. None of them can tell
you with certainty what the true meta-analytic effect size is corrected for publication bias.
The best these methods can do is detect publication bias caused by specific mechanisms,
under specific conditions. Publication bias can be detected, but it cannot be corrected.
In the chapter on likelihoods we saw how mixed results are to be expected, and can be strong
evidence for the alternative hypothesis. It is not only the case that mixed results should
359

<!-- p.370 -->
Chapter 12. Bias detection
be expected, but exclusively observing statistically significant results, especially when the
statistical power is low, is very surprising. With the commonly used lower limit for statistical
power of 80%, we can expect a non-significant result in one out of five studies when there
is a true effect. Some researchers have pointed out that not finding mixed results can be
very unlikely (or ‘too good to be true’) in a set of studies (Francis, 2014; Schimmack, 2012).
We don’t have a very good feeling for what real patterns of studies look like, because we
are continuously exposed to a scientific literature that does not reflect reality. Almost all
multiple study papers in the scientific literature present only statistically significant results,
even though this is unlikely.
The online Shiny app we used to compute binomial likelihoods displays, if you scroll to
the bottom of the page, binomial probabilities to find multiple significant findings given
a specific assumption about the power of the tests. Francis (2014) used these binomial
likelihoods to calculate the test of excessive significance (Ioannidis & Trikalinos, 2007) for
44 articles published in the journal Psychological Science between 2009 and 2012 that
contained four studies or more. He found that for 36 of these articles, the likelihood of
observing four significant results, given the average power computed based on the observed
effect sizes, was less than 10%. Given his choice of an alpha level of 0.10, this binomial
probability is a hypothesis test, and allows the claims (at a 10% alpha level) that whenever
the binomial probability of the number of statistically significant results is lower than 10%,
the data is surprising, and we can reject the hypothesis that this is an unbiased set of studies.
In other words, it is unlikely that this many significant results would be observed, suggesting
that publication bias or other selection effects have played a role in these articles.
One of these 44 articles had been co-authored by myself (Jostmann et al., 2009). At this time,
I knew little about statistical power and publication bias, and being accused of improper
scientific conduct was stressful. And yet, the accusations were correct - we had selectively
reported results, and selectively reported analyses that worked. Having received virtually no
training on this topic, we educated ourselves, and uploaded an unpublished study to the
website psychfiledrawer.org (which no longer exists) to share our filedrawer. Some years
later, we assisted when Many Labs 3 included one of the studies we had published in the set
of studies they were replicating (Ebersole et al., 2016), and when a null result was observed,
we wrote “We have had to conclude that there is actually no reliable evidence for the effect”
(Jostmann et al., 2016). I hope this educational materials prevents others from making a
fool of themselves as we did.
12.2 Bias detection in meta-analysis
New methods to detect publication bias are continuously developed, and old methods
becomeoutdated(eventhoughyoucanstillseethemappearinmeta-analyses). Oneoutdated
method is known as fail-safe N. The idea was to calculate the number of non-significant
results one would need to have in file-drawers before an observed meta-analytic effect size
estimate would no longer be statistically different from 0. It is no longer recommended,
360
