# Using p-values to test a hypothesis > Test Yourself > Questions about p-value misconceptions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 44-51. Cite as [Lakens/017_questions_about_p_value_misconceptions.md p.N].

<!-- p.44 -->
Chapter 1. Using p-values to test a hypothesis
• (C) At best, p-values between 0.04 and 0.05 are ~10 times more likely under the
alternative hypothesis, than under the null hypothesis.
• (D) At best, p-values between 0.04 and 0.05 are ~30 times more likely under the
alternative hypothesis, than under the null hypothesis.
For this reason, statisticians warn that p-values just below 0.05 (e.g., between 0.04 and 0.05)
are at the very best weak support for the alternative hypothesis. If you find p-values in this
range, consider replicating the study, or if that’s not possible, interpret the result at least a
bit cautiously. Of course, you can make a claim in a Neyman-Pearson approach that has at
most a 5% Type 1 error rate. The Lindley’s paradox therefore nicely illustrates the difference
between different philosophical approaches to statistical inferences.
1.8.2 Questions about p-value misconceptions
Answer each question. Then click the ‘Show Answers’ button at the bottom of this set of
questions to check which questions you answered correctly.
Q1: When the sample size in each group of an independent t-test is 50 observations (see
Figure 1.3), which statement is correct?
• (A) The mean of the differences you will observe between the two groups is always 0.
•
(B) The mean of the differences you will observe between the two groups is always
different from 0.
• (C) Observing a mean difference of +0.5 or -0.5 is considered surprising, assuming
the null hypothesis is true.
• (D) Observing a mean difference of +0.1 or -0.1 is considered surprising, assuming
the null hypothesis is true.
Q2: In what sense are the null models in Figure 1.3 and Figure 1.4 similar, and in what
sense are they different? Note that these plots do not contain t-values, but you need to infer
what the t-values are for these distributions.
• (A) In both cases, the distributions are centered on zero, and the critical t-value
is between 1.96 and 2 (for a two-sided test, depending on the sample size).
But the larger the sample size, the closer to 0 the mean differences fall that are
considered ‘surprising’.
34

<!-- p.45 -->
1.8. Test Yourself
•
(B) In both cases, a t-value of 0 is the most likely outcome, but the critical t-value is
around 0.4 for n = 50, and around 0.05 for n = 5000.
• (C) In both cases, means will vary in exactly the same way around 0, but the Type 1
error rate is much smaller when n = 5000 than when n = 50.
• (D) Because the standard error is much larger for n = 50 than for n = 5000, it is
much more likely that the null hypothesis is true for n = 50.
Q3: You can play around with the alternative and null models in this online app: http:
//shiny.ieis.tue.nl/d_p_power/. The app allows you to specify the sample size in each group
of an independent t-test (from 2 to infinity), the mean difference (from 0 to 2), and the
alpha level. In the plot, the red areas visualize Type 1 errors. The blue area visualizes the
Type 2 error rate. The app also tells you the critical value: There is a vertical line (with n =
50 this line falls at a mean difference of 0.4) and a verbal label that says: “Effects larger than
0.4 will be statistically significant”. Note that the same is true for effects smaller than -0.4,
even though there is no second label there, but the app shows the situation for a two-sided
independent t-test.
You can see that on the left of the vertical line that indicates the critical mean difference
there is a blue area that is part of the alternative model. This is the Type 2 error rate (or 1
- the power of the study). If a study has 80% power, 80% of the mean differences we will
observe should fall on the right of the critical value indicated by the line. If the alternative
model is true, but we observe an effect smaller than the critical value, the observed p-value
will be larger than 0.05, even when there is a true effect. You can check in the app that the
larger the effect size, the further to the right the entire alternative distribution falls, and
thus the higher the power. You can also see that the larger the sample size, the narrower
the distribution, and the less of the distribution will fall below the critical value (as long
as the true population mean is larger than the critical value). Finally, the larger the alpha
level, the further to the left the critical mean difference moves, and the smaller the area of
the alternative distribution that falls below the critical value.
The app also plots three graphs that illustrate the power curves as a function of different
alpha levels, sample sizes, or true mean differences. Play around in the app by changing the
values. Get a feel for how each variable impacts the null and alternative models, the mean
difference that will be statistically significant, and the Type 1 and Type 2 error rates.
Open the app, and make sure it is set to the default settings of a sample size of 50 and an
alpha level of 0.05. Look at the distribution of the null model. Set the sample size to 2. Set
the sample size to 5000. The app will not allow you to plot data for a ‘group’ size of 1, but
with n = 2 you will get a pretty good idea of the range of values you can expect when the
true effect is 0, and when you collect single observations (n = 1). Given your experiences
with the app as you change different parameters, which statement is true?
35

<!-- p.46 -->
Chapter 1. Using p-values to test a hypothesis
• (A) When the null hypothesis is true and the standard deviation is 1, if you
randomly take 1 observation from each group and calculate the difference score,
the differences will fall between -0.4 and 0.4 for 95% of the pairs of observations
you will draw.
•
(B) When the null hypothesis is true and the standard deviation is 1, with n = 50
per group, 95% of studies where data is collected will observe in the long run a
mean difference between -0.4 and 0.4.
• (C) In any study with n = 50 per group, even when the SD is unknown and it is
not known if the null hypothesis is true, you should rarely observe a mean
difference more extreme than -0.4 or 0.4.
• (D) As the sample size increases, the expected distribution of means become
narrower for the null model, but not for the alternative model.
Q4: Open the app once more with the default settings. Set the slider for the alpha level to
0.01 (while keeping the mean difference at 0.5 and the sample size at 50). Compared to the
critical value when alpha = 0.05, which statement is true?
• (A) Compared to an alpha of 0.05, only less extreme values are considered surprising
when an alpha of 0.01 is used, and only differences larger than 0.53 scale points
(or smaller than -0.53) will now be statistically significant.
•
(B) Compared to an alpha of 0.05, only less extreme values are considered surprising
when an alpha of 0.01 is used, and only differences larger than 0.33 scale points
(or smaller than -0.33) will now be statistically significant.
• (C) Compared to an alpha of 0.05, only more extreme values are considered
surprising when an alpha of 0.01 is used, and only differences larger than 0.53
scale points (or smaller than -0.53) will be statistically significant.
• (D) Compared to an alpha of 0.05, only more extreme values are considered
surprising when an alpha of 0.01 is used, and only differences larger than 0.33
scale points (or smaller than -0.33) will now be statistically significant.
Q5: Why can’t you conclude that the null hypothesis is true, when you observe a statistically
non-significant p-value (p > alpha)?
• (A) When calculating p-values you always need to take the prior probability into
account.
36

<!-- p.47 -->
1.8. Test Yourself
•
(B) You need to acknowledge the probability that you have observed a Type 1 error.
• (C) The alternative hypothesis is never true.
• (D) You need to acknowledge the probability that you have observed a Type 2 error.
Q6: Why can’t you conclude that the alternative hypothesis is true, when you observe a
statistically significant p-value (p < alpha)?
• (A) When calculating p-values you always need to take the prior probability into
account.
•
(B) You need to acknowledge the probability that you have observed a Type 1 error.
• (C) The alternative hypothesis is never true.
• (D) You need to acknowledge the probability that you have observed a Type 2 error.
Q7: A common concern when interpreting p-values is that ‘significant’ in normal language
implies ‘important’, and thus a ‘significant’ effect is interpreted as an ‘important’ effect.
However, the question whether an effect is important is completely orthogonal to
the question whether it is different from zero, or even how large the effect is. Not
all effects have practical impact. The smaller the effect, the less likely such effects will be
noticed by individuals, but such effects might still have a large impact on a societal level.
Therefore, the general take home message is that statistical significance does not answer
the question whether an effect matters in practice, or is ‘practically important’.
To answer the question whether an effect matters, you need to present a cost-benefit
analysis.
Go to the app: http://shiny.ieis.tue.nl/d_p_power/. Set the sample size to 50000, the
mean difference to 0.5, and the alpha level to 0.05. Which effects will, when observed, be
statistically different from 0?
• (A) Effects more extreme than -0.01 and 0.01
•
(B) Effects more extreme than -0.04 and 0.04
• (C) Effects more extreme than -0.05 and 0.05
• (D) Effects more extreme than -0.12 and 0.12
37

<!-- p.48 -->
Chapter 1. Using p-values to test a hypothesis
If we plot the null model for a very large sample size (e.g., n = 10000 per group) we see that
even very small mean differences (differences more extreme than a mean difference of 0.04)
will be considered ‘surprising’. This still means that if there really is no difference in the
population, you will observe differences larger than 0.04 less than 5% of the time, in the
long run, and 95% of the observed differences will be smaller than a mean difference of 0.04.
But it becomes more difficult to argue for the practical significance of such effects. Imagine
that a specific intervention is successful in changing people’s spending behavior, and when
implementing some intervention people save 12 cents per year. It is difficult to argue how
this effect will make any individual happier. However, if this money is combined, it will
yield over 2 million, which could be used to treat diseases in developing countries, where
it would have a real impact. The cost of the intervention might be considered too high if
the goal is to make individuals happier, but it might be consider worthwhile if the goal is to
raise 2 million for charity.
Not all effects in psychology are additive (we cannot combine or transfer an increase in
happiness of 0.04 scale points), so it is often more difficult to argue for the importance of
small effects in subjective feelings. A cost-benefit analysis might show small effects matter a
lot, but whether or not this is the case cannot be inferred from a p-value. Instead, you need
to report and interpret the effect size,
Q8: Let’s assume that the random number generator in R works, and we use rnorm(n
= 50, mean = 0, sd = 1) to generate 50 observations, and the mean of these observations
is 0.5, which in a one-sample t-test against an effect of 0 yields a p-value of 0.03, which is
smaller than the alpha level (which we have set to 0.05). What is the probability that we
have observed a significant difference (p < alpha) just by chance?
• (A) 3%
•
(B) 5%
• (C) 95%
• (D) 100%
Q9: Which statement is true?
• (A) The probability that a replication study will yield a significant result is 1-p.
•
(B) The probability that a replication study will yield a significant result is 1-p
multiplied by the probability that the null hypothesis is true.
• (C) The probability that a replication study will yield a significant result is equal
to the statistical power of the replication study (if there is a true effect), or the
38

<!-- p.49 -->
1.8. Test Yourself
alpha level (if there is no true effect).
• (D) The probability that a replication study will yield a significant result is equal to
the statistical power of the replication study + the alpha level.
This question is conceptually very similar to that asked by Tversky and Kahneman (1971)
in article ‘Belief in the law of small numbers’:
Figure 1.10: Screenshot of first paragraph in Tversky and Kahneman, 1971.
Suppose you have run an experiment on 20 subjects, and have obtained
a significant result which confirms your theory (z = 2.23, p < .05, two-
tailed). You now have cause to run an additional group of 10 subjects.
What do you think the probability is that the results will be significant,
by a one-tailed test, separately for this group?
Tversky and Kahneman argue a reasonable answer is 48%, but the only correct response is
the same as the correct response to question 9, and the exact probability cannot be known
(Miller, 2009).
Q10: Does a non-significant p-value (i.e., p = 0.65) mean that the null hypothesis is true?
• (A) No - the result could be a Type 2 error, or a false negative.
•
(B) Yes, because it is a true negative.
• (C) Yes, if the p-value is larger than the alpha level then the null hypothesis is true.
39

<!-- p.50 -->
Chapter 1. Using p-values to test a hypothesis
• (D) No, because you need at least two non-significant p-values to conclude that the
null hypothesis is true.
Q11: What is a correct way to present a non-significant p-value (e.g., p = 0.34 assuming an
alpha level of 0.05 is used in an independent t-test)?
• (A) The null hypothesis was confirmed, p > 0.05.
•
(B) There was no difference between the two conditions, p > 0.05.
• (C) The observed difference was not statistically different from 0.
• (D) The null hypothesis is true.
Q12: Does observing a significant p-value (p < .05) mean that the null hypothesis is false?
• (A) No, because p < .05 only means that the alternative is true, not that the null
hypothesis is wrong.
•
(B) No, because p-values are never a statement about the probability of a hypothesis
or theory.
• (C) Yes, because an exceptionally rare event has occurred.
• (D) Yes, because the difference is statistically significant.
Q13: Is a statistically significant effect always a practically important effect?
• (A) No, because in extremely large samples, extremely small effects can be
statistically significant, and small effects are never practically important.
•
(B) No, because the alpha level could in theory be set to 0.20, and in that case a
significant effect is not practically important.
• (C) No, because how important an effect is depends on a cost-benefit analysis, not
on how surprising the data is under the null hypothesis.
• (D) All of the above are true.
Q14: What is the correct definition of a p-value?
40

<!-- p.51 -->
1.8. Test Yourself
• (A) A p-value is the probability that the null hypothesis is true, given data that is as
extreme or more extreme than the data you have observed.
•
(B) A p-value is the probability that the alternative hypothesis is true, given data
that is as extreme or more extreme than the data you have observed.
• (C) A p-value is the probability of observing data that is as extreme or more extreme
than the data you have observed, assuming the alternative hypothesis is true.
• (D) A p-value is the probability of observing data that is as extreme or more extreme
than the data you have observed, assuming the null hypothesis is true.
1.8.3 Open Questions
1. What determines the shape of the p-value distribution?
2. How does the shape of the p-value distribution change when there is a true effect and
the sample size increases?
3. What is Lindley’s paradox?
4. How are p-values of continuous test statistics (e.g., t-tests) distributed when there is
no true effect?
5. What is the correct definition of a p-value?
6. Why is it incorrect to think that a non-significant p-value means that the null hypoth-
esis is true?
7. Why is it incorrect to think that a significant p-value means that the null hypothesis is
false?
8. Why is it incorrect to think that a significant p-value means that a practically important
effect has been discovered?
9. Why is it incorrect to think that if you have observed a significant finding, the proba-
bility that you have made a Type 1 error (a false positive) is 5%?
10. Why is it incorrect to think that 1 – p (e.g., 1 – 0.05 = 0.95) is the probability that the
effect will replicate when repeated?
11. What are differences between the Fisherian and Neyman-Pearson approach to inter-
preting p-values?
12. What does the null model, or the null hypothesis, represent in a null-hypothesis
significance test?
41
