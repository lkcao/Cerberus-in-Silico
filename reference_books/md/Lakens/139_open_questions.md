# Equivalence Testing and Interval Hypotheses > Test Yourself > Open Questions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 293-295. Cite as [Lakens/139_open_questions.md p.N].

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

<!-- p.294 -->
Chapter 9. Equivalence Testing and Interval Hypotheses
4. What is a minimal effect test?
5. What conclusion can we draw if a null-hypothesis significance test and equivalence
test are performed for the same data, and neither test is statistically significant?
6. When designing equivalence tests to have a desired statistical power, why do you need
a larger sample size, the narrower the equivalence range is?
7. While for a null hypothesis significance test one always has some probability to observe
a statistically significant result, it is possible to perform an equivalence test with 0%
power. When would this happen?
8. Why is it incorrect to say there is ‘no effect’ when the equivalence test is statistically
significant?
9. Specify one way in which the Bayesian ROPE procedure and an equivalence test are
similar, and specify one way in which they are different.
10. What is the anchor based method to specify a smallest effect size of interest?
11. What is a cost-benefit approach to specify a smallest effect size of interest?
12. How can researchers use theoretical predictions to specify a smallest effect size of
interest?
13. What is the idea behind the ‘small telescopes’ approach to equivalence testing?
284

<!-- p.295 -->
10
Sequential Analysis
Repeatedly analyzing incoming data while data collection is in progress has many advantages.
Researchers can stop the data collection at an interim analysis when they can reject the null
hypothesis or the smallest effect size of interest, even if they would be willing to collect
more data if needed, or if the results show there is an unexpected problem with the study
(e.g., participants misunderstand the instructions or questions). One could easily argue that
psychological researchers have an ethical obligation to repeatedly analyze accumulating data,
given that continuing data collection whenever the desired level of confidence is reached,
or whenever it is sufficiently clear that the expected effects are not present, is a waste of
the time of participants and the money provided by taxpayers. In addition to this ethical
argument, designing studies that make use of sequential analyses can be more efficient than
when data is only analyzed a single time, when the maximum sample size a researcher is
willing to collect has been reached.
Sequential analyses should not be confused with optional stopping, which was discussed
in the chapter on error control. In optional stopping, researchers use an unadjusted alpha
level (e.g., 5%) to repeatedly analyze the data as it comes in, which can substantially inflate
the Type 1 error rate. The critical difference with sequential analysis is that the Type 1
error rate is controlled. By lowering the alpha level at each interim analysis, the overall Type
I error rate can be controlled, much like a Bonferroni correction is used to prevent inflation
of the Type 1 error rate for multiple comparisons. Indeed, the Bonferroni correction is a
valid (but conservative) approach to control the error rate in sequential analyses (Wassmer
& Brannath, 2016).
In sequential analysis a researcher designs a study such that they are able to perform interim
analyses, say when 25%, 50%, and 75% of the data is collected. At each interim analysis
a test is performed at a corrected alpha level, so that over all planned analyses the desired
Type 1 error rate is maintained. Sequential analyses are commonly used in medical trials,
where quickly discovering an effective treatment can be a matter of life and death. If at
an interim analysis, researchers decide that a new drug is effective, in turn they may well
want to terminate the trial and give the working drug to patients in the control condition
285
