# Equivalence Testing and Interval Hypotheses > Test Yourself > Questions about the small telescopes approach

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 289-291. Cite as [Lakens/137_questions_about_the_small_telescopes_approach.md p.N].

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

<!-- p.290 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
Q14: Let’s assume you are trying to replicate a previous result based on a correlation in a
two-sided test. The study had 150 participants. Calculate the SESOI using a small telescopes
justification for a replication of this study that will use an alpha level of 0.05. Note that for
this answer, it happens to depend on whether you enter the power as 0.33 or 1/3 (or 0.333).
You can use the code below.
pwr::pwr.r.test(
n = 0,
sig.level = 0,
power = 0,
alternative = "two.sided")
• (A) r = 0.124 (setting power to 0.33) or 0.125 (setting power to 1/3)
•
(B) r = 0.224 (setting power to 0.33) or 0.225 (setting power to 1/3)
• (C) r = 0.226 (setting power to 0.33) or 0.227 (setting power to 1/3)
• (D) r = 0.402 (setting power to 0.33) or 0.403 (setting power to 1/3)
Q15: In the age of big data researchers often have access to large databases, and can run
correlations on samples of thousands of observations. Let’s assume the original study in
the previous question did not have 150 observations, but 15000 observations. We still use
an alpha level of 0.05. Note that for this answer, it happens to depend on whether you
enter the power as 0.33 or 1/3 (or 0.333). What is the SESOI based on the small telescopes
approach?
• (A) r = 0.0124 (setting power to 0.33) or 0.0125 (setting power to 1/3)
•
(B) r = 0.0224 (setting power to 0.33) or 0.0225 (setting power to 1/3)
• (C) r = 0.0226 (setting power to 0.33) or 0.0227 (setting power to 1/3)
• (D) r = 0.0402 (setting power to 0.33) or 0.0403 (setting power to 1/3)
Is this effect likely to be practically or theoretically significant? Probably not. This would be
a situation where the small telescopes approach is not a very useful procedure to determine
a smallest effect size of interest.
Q16: Using the small telescopes approach, you set the SESOI in a replication study to d =
0.35, and set the alpha level to 0.05. After collecting the data in a well-powered replication
study that was as close to the original study as practically possible, you find no signifi-
cant effect, and you can reject effects as large or larger than d = 0.35. What is the correct
interpretation of this result?
280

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
