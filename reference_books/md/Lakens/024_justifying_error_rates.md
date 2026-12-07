# Error control > Justifying Error Rates

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 64-68. Cite as [Lakens/024_justifying_error_rates.md p.N].

<!-- p.64 -->
Chapter 2. Error control
where you look at the data twice, the Type 1 error rate is the probability of finding a p-value
lower than your alpha level at the first look, plus the probability of not finding a p-value
lower than your alpha level at the first look, but finding a p-value lower than your alpha
level at the second look. This is a conditional probability, which makes error control a little
bit more complex than when multiple looks are completely independent.
So how much does optional stopping inflate the Type 1 error rate? And which p-values can
we expect under optional stopping?
Start by running the simulation with the default values (N = 100, 5 looks, α = 0.05, 50,000
simulations). The per-look Type I error rates are shown below the histogram.
We see 100 bars, one for each percentile (so one for all p-values between 0.00 and 0.01, one
for p-values between 0.01 and 0.02, etc.). There is a horizontal line that indicates where all
p-values would fall, if they were uniformly distributed (as they should be when there is no
true effect, as explained in Chapter 1 on p-values).
The distribution of p-values is peculiar. We see that compared to a uniform distributions,
a bunch of results just above the alpha threshold of 0.05 are missing, and they seem to
have been pulled just below 0.05, where there is a much higher frequency of outcomes
compared to when data is not analyzed multiple times as it comes in. Notice how relatively
high p-values (e.g., p = 0.04) are more common than lower p-values (e.g., 0.01). We will see
in Chapter 12 on bias detection that statistical techniques such as p-curve analysis can pick
up on this pattern.
When using an alpha level of 5% with 5 looks at the data, the overall Type 1 error rate has
inflated to 14%. If we lower the alpha level at each interim analysis, the overall Type 1 error
rate can be controlled. The shape of the p-value distribution will still look peculiar, but
the total number of significant test results will be controlled at the desired alpha level. The
well-known Bonferroni correction (i.e., controlling the Type 1 error rate by setting the
alpha level to 𝛼divided by the number of looks), but the Pocock correction is slightly more
efficient. For more information on how to perform interim analyses while controlling error
rates, see Chapter 10 on sequential analysis.
2.5 Justifying Error Rates
If we reject 𝐻0 , we may reject it when it is true; if we accept 𝐻0 , we may
be accepting it when it is false, that is to say, when really some alternative
𝐻𝑡is true. These two sources of error can rarely be eliminated completely;
in some cases it will be more important to avoid the first, in others the
second. We are reminded of the old problem considered by Laplace of
54

<!-- p.65 -->
2.5. Justifying Error Rates
the number of votes in a court of judges that should be needed to convict
a prisoner. Is it more serious to convict an innocent man or to acquit a
guilty? That will depend upon the consequences of the error; whether the
punishment is death or a fine; what the danger is to the community of
released criminals; and what are the current ethical views on punishment.
From the point of view of mathematical theory, all that we can do is to
show how the risk of the errors may be controlled and minimised. The
use of these statistical tools in any given case, in determining just how the
balance should be struck, must be left to the investigator.
Even though in theory the Type 1 and Type 2 error rate should be justified by the researcher
(as Neyman and Pearson (1933) write above), in practice researchers tend to imitate others.
The default use of an alpha level of 0.05 can already be found in the work by Gosset on
the t-distribution (Cowles & Davis, 1982; Kennedy-Shaffer, 2019), who believed that a
difference of two standard errors (a z-score of 2) was sufficiently rare. The default use of
80% power (or a 20% Type 2 error rate) is similarly based on personal preferences by Cohen
(1988), who writes:
It is proposed here as a convention that, when the investigator has no
other basis for setting the desired power value, the value .80 be used. This
means that beta is set at .20. This value is offered for several reasons
(Cohen, 1965, pp. 98-99). The chief among them takes into consideration
the implicit convention for alpha of .05. The beta of .20 is chosen with the
idea that the general relative seriousness of these two kinds of errors is of
the order of .20/.05, i.e., that Type I errors are of the order of four times
as serious as Type II errors. This .80 desired power convention is offered
with the hope that it will be ignored whenever an investigator can find a
basis in his substantive concerns about his specific research investigation
to choose a value ad hoc.
We see that conventions are built on conventions: the norm to aim for 80% power is built
on the norm to set the alpha level at 5%. Although there is nothing special about an alpha
level of 5%, it is interesting to reflect on why it has become so widely established. Irwin
Bross (1971) argues the use of an alpha level is functional and efficient when seen as an
aspect of communication networks among scientists, and writes “Thus the specification
of the critical levels […] has proved in practice to be an effective method for controlling
the noise in communication networks.” Bross believes the 0.05 threshold is somewhat,
55

<!-- p.66 -->
Chapter 2. Error control
but not completely arbitrary, and asks us to imagine what would have happened had an
alpha level of 0.001 been proposed, or an alpha level of 0.20. In both cases, he believes the
convention would not have spread – in the first case because in many fields there are not
sufficient resources to make claims at such a low error rate, and in the second case because
few researchers would have found that alpha level a satisfactory quantification of ‘rare’
events. Uygun Tunç et al. (2023) argue that one possible reason is that, as far as conventions
go, an alpha level of 5% might be low enough that peers take any claims made with this
error rate seriously, while at the same time being high enough that peers will be motivated
to perform an independent replication study to increase or decrease our confidence in the
claim. Although lower error rates would establish claims more convincingly, this would
also require more resources. One might speculate that in research areas where not every
claim is important enough to warrant a careful justification of costs and benefits, 5% has a
pragmatic function in facilitating conjectures and refutations in fields that otherwise lack a
coordinated approach to knowledge generation, but are faced with limited resources.
Nevertheless, some researchers have proposed to move away from the default use of a 5%
alpha level. For example, Johnson (2013) proposes a default significance level of 0.005 or
0.001. Others have cautioned against such blanket recommendation because the additional
resources required to reduce the Type 1 error rate might not be worth the costs (Lakens,
Adolfi, et al., 2018). A lower alpha level requires a larger sample size to achieve the same
statistical power. If the sample size cannot be increased, a lower alpha level reduces the
statistical power, and increases the Type 2 error rate. Whether that is desirable should be
evaluated on a case by case basis.
There are two main reasons to abandon the universal use of a 5% alpha level. The first is
that decision-making becomes more efficient (Gannon et al., 2019; Mudge et al., 2012).
If researchers use hypothesis tests to make dichotomous decisions from a methodological
falsificationist approach to statistical inferences, and have a certain maximum sample size
they are willing or able to collect, it is typically possible to make decisions more efficiently by
choosing error rates such that the combined cost of Type 1 and Type 2 errors is minimized.
If we aim to either minimize or balance Type 1 and Type 2 error rates for a given sample size
and effect size, the alpha level should be set not based on convention, but by weighting the
relative cost of both types of errors (Maier & Lakens, 2022).
For example, imagine a researcher plans to collect 64 participants per condition to detect a d
= 0.5 effect, and weighs the cost of Type 1 errors 4 times as much as Type 2 errors. This is
exactly the scenario Cohen (1988) described, and with 64 participants per condition the
relative weight of Type 1 and Type 2 errors yields a 5% Type 1 error rate and a 20% Type
2 error rate. Now imagine that this researcher realizes they have the resources to collect
80 observations instead of just 64. With an interest in an effect size of d = 0.5, the relative
weight of Type 1 and Type 2 errors of 4 (a as suggested by Cohen) would be satisfied if they
were to set the alpha level to 0.037, as the Type 2 error rate would be 0.147. Alternatively, the
researcher might have decided to collect 64 observations, but rather than balance the error
rates, instead set the alpha level such that the weighted combined error rate is minimized,
56

<!-- p.67 -->
2.5. Justifying Error Rates
which is achieved when the alpha level is set to 0.033, as visualized in Figure 2.8 (for further
information, see Maier & Lakens (2022)).
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
1.0
0.0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0
alpha
weighted combined error rat
Figure 2.8: Weighted combined error rate, minimized at alpha = 0.037.
Justifying error rates can lead to situations where the alpha level is increased above 0.05,
because this leads to better decision making. Winer (1962) writes:
The frequent use of the .05 and .01 levels of significance is a matter of
convention having little scientific or logical basis. When the power of
tests is likely to be low under these levels of significance, and when Type 1
and Type 2 errors are of approximately equal importance, the .30 and
.20 levels of significance may be more appropriate than the .05 and .01
levels.
The reasoning here is that a design that has 70% power for the smallest effect size of interest
would not balance the Type 1 and Type 2 error rates in a sensible manner. Of course, such
an increase of the alpha level should only be deemed acceptable when authors can justify
that the cost of the increase in the Type 1 error rate is sufficiently compensated by the
benefit of the decreased Type 2 error rate. This will encompass cases where (1) the study
will have practical implications that require decision making, (2) a cost-benefit analysis is
provided that gives a clear rationale for the relatively high costs of a Type 2 error, (3) the
57

<!-- p.68 -->
Chapter 2. Error control
probability that 𝐻1 is false is relatively low, and (4) it is not feasible to reduce overall error
rates by collecting more data.
One should also carefully reflect on the choice of the alpha level when an experiment achieves
very high statistical power for all effect sizes that are considered meaningful. If a study has
99% power for effect sizes of interest, and thus a 1% Type 2 error rate, but uses the default
5% alpha level, it also suffers from a lack of balance, and the use of a lower alpha level would
lead to a more balanced decision, and increase the severity of the test.
The second reason for making a study-specific choice of alpha level is most relevant for large
data sets, and is related to Lindley’s paradox. As the statistical power increases, some p-values
below 0.05 (e.g., p = 0.04) can be more likely when there is no effect than when there is an
effect. To prevent situations where a frequentist rejects the null hypothesis based on p <
0.05, when the evidence in the test favors the null hypothesis over the alternative hypothesis,
it is recommended to lower the alpha level as a function of the sample size. The need to do
so is discussed by Leamer (1978), who writes “The rule of thumb quite popular now, that
is, setting the significance level arbitrarily to .05, is shown to be deficient in the sense that
from every reasonable viewpoint the significance level should be a decreasing function of
sample size.” The idea of this approach is to reduce the alpha level such that a Bayes factor or
likelihood computed for a significant result would never be evidence for the null hypothesis
(for an online Shiny app to perform such calculations, see here.
2.6 Why you don't need to adjust your alpha level for all tests
you'll do in your lifetime.
Some researchers criticize corrections for multiple comparisons because one might as well
correct for all of the tests you will do in your lifetime (Perneger, 1998). If you choose to use
a Neyman-Pearson approach to statistics the only reason to correct for all tests you perform
in your lifetime is when all the work you have done in your life tests a single theory, and you
would use your last words to decide to accept or reject this theory, as long as only one of all
individual tests you have performed yielded a p < 𝛼. Researchers rarely work like this.
Instead, in a Neyman-Pearson approach to hypothesis testing, the goal is to use data to make
decisions about how to act. Neyman (1957) calls his approach inductive behavior. The
outcome of an experiment leads one to take different possible actions, which can be either
practical (e.g., implement a new procedure, abandon a research line) or scientific (e.g., claim
there is or is not an effect). From an error-statistical approach (Mayo, 2018), inflated Type
1 error rates mean that it has become very likely that you will be able to claim support for
your hypothesis, even when the hypothesis is wrong. This reduces the severity of the test.
To prevent this, we need to control our error rate at the level of our claim.
A useful distinction in the literature on multiple testing is a union-intersection testing
approach, and an intersection-union testing approach (Dmitrienko & D’Agostino Sr,
58
