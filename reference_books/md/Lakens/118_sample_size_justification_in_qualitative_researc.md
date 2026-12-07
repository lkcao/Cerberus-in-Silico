# Sample Size Justification > Sample Size Justification in Qualitative Research

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 244-245. Cite as [Lakens/118_sample_size_justification_in_qualitative_researc.md p.N].

<!-- p.244 -->
Chapter 8. Sample Size Justification
In the past some fields have changed conventions, such as the 5 sigma threshold now used in
physics to declare a discovery instead of a 5% Type I error rate. In other fields such attempts
have been unsuccessful (e.g., Johnson (2013)). Improved conventions should be context
dependent, and it seems sensible to establish them through consensus meetings (Mullan &
Jacoby, 1985). Consensus meetings are common in medical research, and have been used to
decide upon a smallest effect size of interest (for an example, see Fried et al. (1993)). In many
research areas current conventions can be improved. For example, it seems peculiar to have a
default alpha level of 5% both for single studies and for meta-analyses, and one could imagine
a future where the default alpha level in meta-analyses is much lower than 5%. Hopefully,
making the lack of an adequate justification for certain input values in specific situations
more transparent will motivate fields to start a discussion about how to improve current
conventions. The online Shiny app links to good examples of justifications where possible,
and will continue to be updated as better justifications are developed in the future.
8.27 Sample Size Justification in Qualitative Research
A value of information perspective to sample size justification also applies to qualitative
research. A sample size justification in qualitative research should be based on the con-
sideration that the cost of collecting data from additional participants does not yield new
information that is valuable enough given the inferential goals. One widely used application
of this idea is known as saturation and is indicated by the observation that new data replicates
earlier observations, without adding new information (Morse, 1995). For example, let’s
imagine we ask people why they have a pet. Interviews might reveal reasons that are grouped
into categories, but after interviewing 20 people, no new categories emerge, at which point
saturation has been reached. Alternative philosophies to qualitative research exist, and not
all value planning for saturation. Regrettably, principled approaches to justify sample sizes
have not been developed for these alternative philosophies (Marshall et al., 2013).
When sampling, the goal is often not to pick a representative sample, but a sample that
contains a sufficiently diverse number of subjects such that saturation is reached efficiently.
Fugard and Potts (2015) show how to move towards a more informed justification for
the sample size in qualitative research based on 1) the number of codes that exist in the
population (e.g., the number of reasons people have pets), 2) the probability a code can be
observed in a single information source (e.g., the probability that someone you interview
will mention each possible reason for having a pet), and 3) the number of times you want to
observe each code. They provide an R formula based on binomial probabilities to compute
a required sample size to reach a desired probability of observing codes.
A more advanced approach is used in Rijnsoever (2017), which also explores the importance
of different sampling strategies. In general, purposefully sampling information from sources
you expect will yield novel information is much more efficient than random sampling, but
this also requires a good overview of the expected codes, and the sub-populations in which
each code can be observed. Sometimes, it is possible to identify information sources that,
234

<!-- p.245 -->
8.28. Discussion
when interviewed, would at least yield one new code (e.g., based on informal communication
before an interview). A good sample size justification in qualitative research is based on 1)
an identification of the populations, including any sub-populations, 2) an estimate of the
number of codes in the (sub-)population, 3) the probability a code is encountered in an
information source, and 4) the sampling strategy that is used.
8.28 Discussion
Providing a coherent sample size justification is an essential step in designing an informative
study. There are multiple approaches to justifying the sample size in a study, depending on
the goal of the data collection, the resources that are available, and the statistical approach
that is used to analyze the data. An overarching principle in all these approaches is that
researchers consider the value of the information they collect in relation to their inferential
goals.
The process of justifying a sample size when designing a study should sometimes lead to
the conclusion that it is not worthwhile to collect the data, because the study does not have
sufficient informational value to justify the costs. There will be cases where it is unlikely
there will ever be enough data to perform a meta-analysis (for example because of a lack of
general interest in the topic), the information will not be used to make a decision or claim,
and the statistical tests do not allow you to test a hypothesis with reasonable error rates or
to estimate an effect size with sufficient accuracy. If there is no good justification to collect
the maximum number of observations that one can feasibly collect, performing the study
anyway is a waste of time and/or money (G. W. Brown, 1983; Button et al., 2013; S. D.
Halpern et al., 2002).
The awareness that sample sizes in past studies were often too small to meet any realistic
inferential goals is growing among psychologists (Button et al., 2013; Fraley & Vazire, 2014;
Lindsay, 2015; Sedlmeier & Gigerenzer, 1989). As an increasing number of journals start
to require sample size justifications, some researchers will realize they need to collect larger
samples than they were used to. This means researchers will need to request more money
for participant payment in grant proposals, or that researchers will need to increasingly
collaborate (Moshontz et al., 2018). If you believe your research question is important
enough to be answered, but you are not able to answer the question with your current
resources, one approach to consider is to organize a research collaboration with peers, and
pursue an answer to this question collectively.
8.29 Test Yourself
Q1: A student has at most 2 months to collect data. They need to pay participants for
their participation, and their budget is limited to 250 euro. They decide to collect all the
235
