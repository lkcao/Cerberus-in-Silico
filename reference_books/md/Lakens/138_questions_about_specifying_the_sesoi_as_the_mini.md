# Equivalence Testing and Interval Hypotheses > Test Yourself > Questions about specifying the SESOI as the Minimal Statistically Detectable Effect

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 291-293. Cite as [Lakens/138_questions_about_specifying_the_sesoi_as_the_mini.md p.N].

<!-- p.291 -->
9.13. Test Yourself
• (A) There is no effect.
•
(B) We can statistically reject (using an alpha of 0.05) effects anyone would find
theoretically meaningful.
• (C) We can not statistically reject (using an alpha of 0.05) effects anyone would find
practically relevant.
• (D) We can statistically reject (using an alpha of 0.05) effects the original study had
33% power to detect.
9.13.3 Questions about specifying the SESOI as the Minimal Statistically De-
tectable Effect
Q17: Open the online Shiny app that can be used to compute the minimal statistically
detectable effect for two independent groups: https://shiny.ieis.tue.nl/d_p_power/. Three
sliders influence what the figure looks like: The sample size per condition, the true effect
size, and the alpha level. Which statement is true?
• (A) The critical d-value is influenced by the sample size per group, the true effect
size, but not by the alpha level.
•
(B) The critical d-value is influenced by the sample size per group, the alpha level,
but not by the true effect size.
• (C) The critical d-value is influenced by the alpha level, the true effect size, but not
by the sample size per group.
• (D) The critical d-value is influenced by the sample size per group, the alpha level,
and by the true effect size.
Q18: Imagine researchers performed a study with 18 participants in each condition, and
performed a t-test using an alpha level of 0.01. Using the Shiny app, what is the smallest
effect size that could have been statistically significant in this study?
• (A) d = 0.47
•
(B) d = 0.56
• (C) d = 0.91
281

<!-- p.292 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
• (D) d = 1
Q19: You expect the true effect size in your next study to be d = 0.5, and you plan to use
an alpha level of 0.05. You collect 30 participants in each group for an independent t-test.
Which statement is true?
• (A) You have low power for all possible effect sizes.
•
(B) Observed effect sizes of d = 0.5 will be statistically significant 5% of the time.
• (C) Observed effect sizes of d = 0.5 will never be statistically significant.
• (D) Observed effect sizes of d = 0.5 will be statistically significant.
The example we have used so far was based on performing an independent t-test, but the
idea can be generalized. A shiny app for an F-test is available here: https://shiny.ieis.tue.nl/
f_p_power/. The effect size associated to the power of an F-test is partial eta squared (𝜂2
𝑝),
which for a One-Way ANOVA (visualized in the Shiny app) equals eta-squared.
The distribution for eta-squared looks slightly different from the distribution of Cohen’s d,
primarily because an F-test is a one-directional test (and because of this, eta-squared values
are all positive, while Cohen’s d can be positive or negative). The light grey line plots the
expected distribution of eta-squared when the null is true, with the red area under the curve
indicating Type 1 errors, and the black line plots the expected distribution of eta-squared
when the true effect size is η = 0.059. The blue area indicates the expected effect sizes smaller
that the critical η of 0.04, which will not be statistically significant, and thus will be Type 2
errors.
Figure 9.10: Illustration of the critical F-value for two groups, 50 observations per group,
and an alpha level of 0.05.
282

<!-- p.293 -->
9.13. Test Yourself
Q20: Set the number of participants (per condition) to 14, and the number of groups to 3.
Using the Shiny app at https://shiny.ieis.tue.nl/f_p_power/ which effect sizes (expressed in
partial eta-squared, as indicated on the vertical axis) can be statistically significant with n =
14 per group, and 3 groups?
• (A) Only effects larger than 0.11
•
(B) Only effects larger than 0.13
• (C) Only effects larger than 0.14
• (D) Only effects larger than 0.16
Every sample size and alpha level implies a minimal statistically detectable effect that can be
statistically significant in your study. Looking at which observed effects you can detect is a
useful way to make sure you could actually detect the smallest effect size you are interested
in.
Q21: Using the minimal statistically detectable effect, you set the SESOI in a replication
study to d = 0.35, and set the alpha level to 0.05. After collecting the data in a well-powered
replication study that was as close to the original study as practically possible, you find no
significant effect, and you can reject effects as large or larger than d = 0.35. What is the
correct interpretation of this result?
• (A) There is no effect.
•
(B) We can statistically reject (using an alpha of 0.05) effects anyone would find
theoretically meaningful.
• (C) We can statistically reject (using an alpha of 0.05) effects anyone would find
practically relevant.
• (D) We can statistically reject (using an alpha of 0.05) effects that could have been
statistically significant in the original study.
9.13.4 Open Questions
1. What is meant with the statement ‘Absence of evidence is not evidence of absence’?
2. What is the goal of an equivalence test?
3. What is the difference between a nil null hypothesis and a non-nil null hypothesis?
283
