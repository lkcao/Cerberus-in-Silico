# Sample Size Justification > Conventions as meta-heuristics

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 243-244. Cite as [Lakens/117_conventions_as_meta_heuristics.md p.N].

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
