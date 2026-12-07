# Equivalence Testing and Interval Hypotheses > Test Yourself > Questions about equivalence tests

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 282-289. Cite as [Lakens/136_questions_about_equivalence_tests.md p.N].

<!-- p.282 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
relation between p = 0.05 and 50% power for the observed effect size, this justification for a
SESOI will mean that the SESOI is set to the effect size the original study had 50% power to
detect for an independent ttest. This approach is in some ways similar to the small telescopes
approach by Simonsohn (2015), except that it will lead to a somewhat larger SESOI.
Setting a smallest effect size of interest for a replication study is a bit like a tennis match.
Original authors serve and hit the ball across the net, saying ‘look, something is going on’.
The approach to set the SESOI to the effect size that could have been significant in the
original study is a return volley which allows you to say ‘there does not seem to be anything
large enough that could have been significant in your own original study’ after performing
a well-designed replication study with high statistical power to reject the SESOI. This is
never the end of the match – the original authors can attempt to return the ball with a more
specific statement about effects their theory predicts, and demonstrate such a smaller effect
size is present. But the ball is back in their court, and if they want to continue to claim there
is an effect, they will have to support their claim by new data.
Beyond replication studies, the minimal statistically detectable effect can also be computed
based on the sample sizes that are typically used in a research field. For example, imagine
a line of research in which a hypothesis has almost always been tested by performing a
one-sample t-test, and where the sample sizes that are collected are always smaller than 100
observations. A one-sample t-test on 100 observations, using an alpha of .05 (two sided),
has 80% power to detect an effect of d = 0.28 (as can be calculated in a sensitivity power
analysis). In a new study, concluding that one can reliably reject the presence of effects more
extreme than d = 0.28 suggests that sample sizes of 100 might not be enough to detect effects
in such research lines. Rejecting the presence of effects more extreme than d = 0.28 does
not test a theoretical prediction, but it contributes to the literature by answering a resource
question. It suggests that future studies in this research line will need to change the design
of their studies by substantially increasing the sample size. Setting the smallest effect size
of interest based on this approach does not answer any theoretical question (after all, the
SESOI is not based on any theoretical prediction). But this approach to specifying a smallest
effect size of interest can make a useful contribution to the literature by informing peers
that the effect is not large enough so that it can be reliably studied given the sample sizes
researchers are typically collecting. It does not mean that the effect is not interesting, but it
might be an indication that the field will need to coordinate data collection in the future,
because the effect is too small to reliable study with the sample sizes that have been collected
in the past.
9.13 Test Yourself
272

<!-- p.283 -->
9.13. Test Yourself
9.13.1 Questions about equivalence tests
Q1: When the 90% CI around a mean difference falls just within the equivalence range from
-0.4 to 0.4, we can reject the smallest effect size of interest. Based on your knowledge about
confidence intervals, when the equivalence range is changed to -0.3 – 0.3, what is needed
for the equivalence test to be significant (assuming the effect size estimate and standard
deviation remains the same)?
• (A) A larger effect size.
•
(B) A lower alpha level.
• (C) A larger sample size.
• (D) Lower statistical power.
Q2: Why is it incorrect to conclude that there is no effect, when an equivalence test is
statistically significant?
• (A) An equivalence test is a statement about the data, not about the presence or
absence of an effect.
•
(B) The result of an equivalence test could be a Type 1 error, and therefore, one
should conclude that there is no effect, or a Type 1 error has been observed.
• (C) An equivalence test rejects values as large or larger than the smallest effect size of
interest, so the possibility that there is a small non-zero effect cannot be rejected.
• (D) We conclude there is no effect when the equivalence test is non-significant, not
when the equivalence test is significant.
Q3: Researchers are interested in showing that students who use an online textbook perform
just as well as students who use a paper textbook. If so, they can recommend teachers to allow
students to choose their preferred medium, but if there is a benefit, they would recommend
the medium that leads to better student performance. They randomly assign students to
use an online textbook or a paper textbook, and compare their grades on the exam for the
course (from the worst possible grade, 1, to the best possible grade, 10). They find that
the both groups of students perform similarly, with for the paper textbook condition m =
7.35, sd = 1.15, n = 50, and the online textbook m = 7.13, sd = 1.21, n = 50). Let’s assume
we consider any effect as large or larger than half a grade point (0.5) worthwhile, but any
difference smaller than 0.5 too small to matter, and the alpha level is set at 0.05. What would
the authors conclude? Copy the code below into R, replacing all zeroes with the correct
numbers. Type ?tsum_TOST for help with the function.
273

<!-- p.284 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
result <- TOSTER::tsum_TOST(
m1 = 0.00,
sd1 = 0.00,
n1 = 0,
m2 = 0.00,
sd2 = 0.00,
n2 = 0,
low_eqbound = -0.0,
high_eqbound = 0.0,
eqbound_type = "raw",
alpha = 0.05
)
# print the result
result
# plot the result
plot(result, type = "tnull", estimates = "raw")
• (A) We can reject an effect size of zero, and we can reject the presence of effects as
large or larger than the smallest effect size of interest.
•
(B) We can not reject an effect size of zero, and we can reject the presence of effects
as large or larger than the smallest effect size of interest.
• (C) We can reject an effect size of zero, and we can not reject the presence of effects
as large or larger than the smallest effect size of interest.
• (D) We can not reject an effect size of zero, and we can not reject the presence of
effects as large or larger than the smallest effect size of interest.
Q4: If we increase the sample size in question Q3 to 150 participants in each condition, and
assuming the observed means and standard deviations would be exactly the same, which
conclusion would we draw?
• (A) We can reject an effect size of zero, and we can reject the presence of effects as
large or larger than the smallest effect size of interest.
•
(B) We can not reject an effect size of zero, and we can reject the presence of effects
as large or larger than the smallest effect size of interest.
• (C) We can reject an effect size of zero, and we can not reject the presence of effects
as large or larger than the smallest effect size of interest.
274

<!-- p.285 -->
9.13. Test Yourself
• (D) We can not reject an effect size of zero, and we can not reject the presence of
effects as large or larger than the smallest effect size of interest.
Q5: If we increase the sample size in question Q3 to 500 participants in each condition, and
assuming the observed means and standard deviations would be exactly the same, which
conclusion would we draw?
• (A) We can reject an effect size of zero, and we can reject the presence of effects as
large or larger than the smallest effect size of interest.
•
(B) We can not reject an effect size of zero, and we can reject the presence of effects
as large or larger than the smallest effect size of interest.
• (C) We can reject an effect size of zero, and we can not reject the presence of effects
as large or larger than the smallest effect size of interest.
• (D) We can not reject an effect size of zero, and we can not reject the presence of
effects as large or larger than the smallest effect size of interest.
Sometimes the result of a test is inconclusive, as both the null hypothesis test, and the
equivalence test, of not statistically significant. The only solution in such a case is to collect
additional data. Sometimes both the null hypothesis test and the equivalence test are
statistically significant, in which case the effect is statistically different from zero, but
practically insignificant (based on the justification for the SESOI).
Q6: We might wonder what the statistical power was for the test in Q3, assuming there
was no true difference between the two groups (so a true effect size of 0). Using the new
and improved power_t_TOST function in the TOSTER R package, we can compute the
power using a sensitivity power analysis (i.e., entering the sample size per group of 50, the
assumed true effect size of 0, the equivalence bounds, and the alpha level. Note that because
the equivalence bounds were specified on a raw scale in Q3, we will also need to specify an
estimate for the true standard deviation in the population. Let’s assume this true standard
deviation is 1.2. Round the answer to two digits after the decimal. Type ?power_t_TOST for
help with the function. What was the power in Q3?
TOSTER::power_t_TOST(
n = 00,
delta = 0.0,
sd = 0.0,
low_eqbound = -0.0,
high_eqbound = 0.0,
alpha = 0.05,
type = "two.sample"
275

<!-- p.286 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
)
• (A) 0.00
•
(B) 0.05
• (C) 0.33
• (D) 0.40
Q7: Assume we would only have had 15 participants in each group in Q3, instead of 50.
What would be the statistical power of the test with this smaller sample size (keeping all
other settings as in Q6)? Round the answer to 2 digits.
• (A) 0.00
•
(B) 0.05
• (C) 0.33
• (D) 0.40
Q8: You might remember from discussions on statistical power for a null hypothesis signifi-
cance test that the statistical power is never smaller than 5% (if the true effect size is 0, power
is formally undefined, but we will observe at least 5% Type 1 errors, and the power increases
when introducing a true effect). In a two-sided equivalence tests, power can be lower than
the alpha level. Why?
• (A) Because in an equivalence test the Type 1 error rate is not bounded at 5%.
•
(B) Because in an equivalence test the null hypothesis and alternative hypothesis are
reversed, and therefore the Type 2 error rate does not have a lower bound (just
as the Type 1 error rate in NHST has no lower bound).
• (C) Because the confidence interval needs to fall between the lower and upper
bound of the equivalence interval, and with small sample sizes, this probability
can be close to zero (because the confidence interval is very wide).
• (D) Because the equivalence test is based on a confidence interval, and not on a
p-value, and therefore power is not limited by the alpha level.
276

<!-- p.287 -->
9.13. Test Yourself
Q9: A well designed study has high power to detect an effect of interest, but also to reject the
smallest effect size of interest. Perform an a-priori power analysis for the situation described
in Q3. Which sample size in each group needs to be collected to achieved a desired statistical
power of 90% (or 0.9), assuming the true effect size is 0, and we still assume the true standard
deviation is 1.2? Use the code below, and round up the sample size (as we cannot collect a
partial observation).
TOSTER::power_t_TOST(
power = 0.00,
delta = 0.0,
sd = 0.0,
low_eqbound = -0.0,
high_eqbound = 0.0,
alpha = 0.05,
type = "two.sample"
)
• (A) 100
•
(B) 126
• (C) 200
• (D) 252
Q10: Assume that when performing the power analysis for Q9 we did not expect the true
effect size to be 0, but we actually expected a mean difference of 0.1 grade point. Which
sample size in each group would we need to collect for the equivalence test, now that we
expect a true effect size of 0.1? Change the variable delta in power_t_TOST to answer this
question.
• (A) 117
•
(B) 157
• (C) 314
• (D) 3118
Q11: Change the equivalence range to -0.1 and 0.1 for Q9 (and set the expected effect size
of delta to 0). To be able to reject effects outside such a very narrow equivalence range,
you’ll need a large sample size. With an alpha of 0.05, and a desired power of 0.9 (or 90%),
how many participants would you need in each group?
277

<!-- p.288 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
• (A) 117
•
(B) 157
• (C) 314
• (D) 3118
You can see it takes a very large sample size to have high power to reliably reject very small
effects. This should not be surprising. After all, it also requires a very large sample size to
detect small effects! This is why we typically leave it to a future meta-analysis to detect, or
reject, the presence of small effects.
Q12: You can do equivalence tests for all tests. The TOSTER package has functions for
t-tests, correlations, differences between proportions, and meta-analyses. If the test you
want to perform is not included in any software, remember that you can just use a 90%
confidence interval, and test whether you can reject the smallest effect size of interest. Let’s
perform an equivalence test for a meta-analysis. Hyde, Lindberg, Linn, Ellis, and Williams
(2008) report that effect sizes for gender differences in mathematics tests across the 7 million
students in the US represent trivial differences, where a trivial difference is specified as an
effect size smaller then d =0.1. The table with Cohen’s d and se is reproduced below:
Grades
d + se
Grade 2
0.06 +/- 0.003
Grade 3
0.04 +/- 0.002
Grade 4
-0.01 +/- 0.002
Grade 5
-0.01 +/- 0.002
Grade 6
-0.01 +/- 0.002
Grade 7
-0.02 +/- 0.002
Grade 8
-0.02 +/- 0.002
Grade 9
-0.01 +/- 0.003
Grade 10
0.04 +/- 0.003
Grade 11
0.06 +/- 0.003
For grade 2, when we perform an equivalence test with boundaries of d =-0.1 and d =0.1, us-
inganalphaof0.01, whichconclusioncanwedraw? UsetheTOSTERfunctionTOSTmeta,
and enter the alpha, effect size (ES), standard error (se), and equivalence bounds.
TOSTER::TOSTmeta(
ES = 0.00,
se = 0.000,
278

<!-- p.289 -->
9.13. Test Yourself
low_eqbound_d = -0.0,
high_eqbound_d = 0.0,
alpha = 0.05
)
• (A) We can reject an effect size of zero, and we can reject the presence of effects as
large or larger than the smallest effect size of interest.
•
(B) We can not reject an effect size of zero, and we can reject the presence of effects
as large or larger than the smallest effect size of interest.
• (C) We can reject an effect size of zero, and we can not reject the presence of effects
as large or larger than the smallest effect size of interest.
• (D) We can not reject an effect size of zero, and we can not reject the presence of
effects as large or larger than the smallest effect size of interest.
9.13.2 Questions about the small telescopes approach
Q13: What is the smallest effect size of interest based on the small telescopes approach,
when the original study collected 20 participants in each condition of an independent t-test,
with an alpha level of 0.05. Note that for this answer, it happens to depend on whether
you enter the power as 0.33 or 1/3 (or 0.333). You can use the code below, which relies on
the pwr package.
pwr::pwr.t.test(
n = 0,
sig.level = 0.00,
power = 0,
type = "two.sample",
alternative = "two.sided"
)
• (A) d =0.25 (setting power to 0.33) or 0.26 (setting power to 1/3)
•
(B) d =0.33 (setting power to 0.33) or 0.34 (setting power to 1/3)
• (C) d =0.49 (setting power to 0.33) or 0.50 (setting power to 1/3)
• (D) d =0.71 (setting power to 0.33) or 0.72 (setting power to 1/3)
279
