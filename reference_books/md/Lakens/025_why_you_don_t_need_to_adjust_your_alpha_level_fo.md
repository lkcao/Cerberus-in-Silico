# Error control > Why you don't need to adjust your alpha level for all tests you'll do in your lifetime.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 68-70. Cite as [Lakens/025_why_you_don_t_need_to_adjust_your_alpha_level_fo.md p.N].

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

<!-- p.69 -->
2.6. Why you don’t need to adjust your alpha level for all tests you’ll do in your
lifetime.
2013). In a union-intersection approach, a claim is made when at-least-one test is significant.
In these cases, a correction for multiple comparisons is required to control the error rate.
In an intersection-union approach, a claim is made when all performed tests are statisti-
cally significant, and no correction for multiple comparisons is required (indeed, under
some assumptions researchers could even increase the alpha level in a intersection-union
approach).
Let’s assume we collect data from 100 participants in a control and treatment condition. We
collect 3 dependent variables (dv1, dv2, and dv3). In the population there is no difference
between groups on any of these three variables (the true effect size is 0). We will analyze
the three dv’s in independent t-tests. This requires specifying our alpha level, and thus
deciding whether we need to correct for multiple comparisons. For some reason I do not
fully understand, several researchers believe it is difficult to decide when you need to correct
for multiple comparisons. As Bretz, Hothorn, & Westfall (2011) write in their excellent
book “Multiple Comparisons Using R”: “The appropriate choice of null hypotheses being
of primary interest is a controversial question. That is, it is not always clear which set of
hypotheses should constitute the family H1,…,Hm. This topic has often been in dispute
and there is no general consensus.” In one of the best papers on controlling for multiple
comparisons out there, Bender & Lange (2001) write: “Unfortunately, there is no simple
and unique answer to when it is appropriate to control which error rate. Different persons
may have different but nevertheless reasonable opinions. In addition to the problem of
deciding which error rate should be under control, it has to be defined first which tests of a
study belong to one experiment.”
I have never understood this confusion, at least not when working within a Neyman-
Pearson approach to hypothesis testing, where the goal is to control error rates at the level of
a statistical claim. How we control error rates depends on the claim(s) we want to make. We
might want to act as if (or claim that) our treatment works if there is a difference between
the treatment and control conditions on any of the three variables. This means we consider
the prediction corroborated when the p-value of the first t-test is smaller than alpha level,
the p-value of the second t-test is smaller than the alpha level, or the p-value of the third
t-test is smaller than the alpha level. This falls under the union-intersection approach, and a
researcher should correct the alpha level for multiple comparisons.
We could also want to make three different predictions. Instead of one hypothesis (“some-
thing will happen”) we have three different hypotheses, and predict there will be an effect
on dv1, dv2, and dv3. Each of these claims can be corroborated, or not. As these are three
tests, that inform three claims, there are no multiple comparisons, and no correction for the
alpha level is required.
It might seem that researchers can get out of Performing corrections for multiple compar-
isons by formulating a hypothesis for every possible test they will perform. Indeed, they
can. For a 10 ×10 correlation matrix, a researcher might state they are testing 45 unique
predictions, each at an uncorrected alpha level. However, readers might reasonably question
whether these 45 tests were all predicted by a sensible theory, or if the author is just making
59

<!-- p.70 -->
Chapter 2. Error control
up predictions in order to not have to correct the alpha level. Distinguishing between these
two scenarios is not a statistical question, but a theoretical question. If only a few of the 45
tests corroborate the prediction, the meager track record of the predictions should make
readers doubt whether the body of work that was used to derive the predictions has anything
going for it.
There are different ways to control for error rates, the easiest being the Bonferroni correction
and the ever-so-slightly less conservative Holm-Bonferroni sequential procedure. When the
number of statistical tests becomes substantial, it is sometimes preferable to control what is
known as the false discovery rate (or the expected proportion of false discoveries), instead
of the false positive error rate (Benjamini & Hochberg, 1995).
2.7 Power Analysis
So far we have largely focused on Type 1 error control. As was clear from Figure 2.7, when
there is a true effect p-values will eventually become smaller than any given alpha level as the
sample size becomes large enough. When designing an experiment, one goal might be to
choose a sample size that provides a desired Type 2 error rate for an effect size of interest.
This can be achieved by performing an a-priori power analysis. The statistical power of a
test (and, hence, the Type 2 error rate) depends on the standardized effect size (or the raw
effect size and the standard deviation), the sample size, and the alpha level. All else equal,
the larger the effect size, the sample size, and alpha level, the higher the statistical power, and
the smaller the effect size, sample size, and alpha level, the lower the statistical power.
It is important to highlight that the goal of an a-priori power analysis is not to achieve suffi-
cient power for the true effect size. The true effect size is always unknown when designing a
study. The goal of an a-priori power analysis is to achieve sufficient power, given a specific
assumption of the effect size a researcher wants to detect. Just as a Type I error rate is the
maximum probability of making a Type I error conditional on the assumption that the
null hypothesis is true, an a-priori power analysis is computed under the assumption of a
specific effect size. It is unknown if this assumption is correct. All a researcher can do is to
make sure their assumptions are well justified. Statistical inferences based on a test where
the Type II error is controlled are conditional on the assumption of a specific effect size.
They allow the inference that, assuming the true effect size is at least as large as that used in
the a-priori power analysis, the maximum Type II error rate in a study is not larger than a
desired value.
In the interactive calculator below we see the expected distribution of observed standardized
effect sizes (Cohen’s d) for an independent t-test with 50 observations in each condition.
The bell-shaped curve on the left represents the expectations if the null is true, and the red
areas in the tail represent Type 1 errors. The bell-shaped curve on the right represents the
expectations if the alternative hypothesis is true, and an effect size of d = 0.5. The vertical
line at d = 0.4 represents the critical effect size. With this sample size and an alpha level of
60
