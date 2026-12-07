# Sequential Analysis > Test Yourself

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 323-329. Cite as [Lakens/149_test_yourself.md p.N].

<!-- p.323 -->
10.9. Test Yourself
Stage
1
2
Test action
continue
accept
Conditional rejection
probability
0.0039
95% repeated confidence
interval
[-0.366; 0.546]
[-0.033; 0.619]
Repeated p-value
>0.5
0.0819
Final p-value
0.0666
Final confidence interval
[-0.020; 0.573]
Median unbiased estimate
0.281
Imagine we have performed a study planned to have at most 2 equally spaced looks at the
data, where we perform a two-sided test with an alpha of 0.05, and we use a Pocock type
alpha spending function, and we observe mean differences between the two conditions at
the last look. Based on a Pocock-like alpha spending function with two equally spaced looks
the alpha level for a two-sided t-test is 0.003051, and 0.0490. We can thus reject 𝐻0 after
look 2. But we would also like to report an effect size, and adjusted p values and confidence
intervals.
The results show that the action after look 1 was to continue data collection, and that we
could reject 𝐻0 at the second look. The unadjusted mean difference is provided in the row
“Overall effect size” and at the final look this was 0.293. The adjusted mean difference is
provided in the row “Median unbiased estimate” and is lower, and the adjusted confidence
interval is in the row “Final confidence interval”, giving the result 0.281, 95% CI [-0.02,
0.573].
The unadjusted p values for a one-sided test are reported in the row “Overall p-value”. The
actual p values for our two-sided test would be twice as large, so 0.6668, 0.0477. The adjusted
p-value at the final look is provided in the row “Final p-value” and it is 0.06662.
10.9 Test Yourself
Q1: Sequential analyses can increase the efficiency of the studies you perform. Which
statement is true for a sequential design in which researchers only stop if 𝐻0 can be rejected
(and did not specify a rule to stop for futility)?
• (A) Sequential analyses will reduce the sample size of every study you will perform.
•
(B) Sequential analyses will on average reduce the sample size of studies you will
perform.
313

<!-- p.324 -->
Chapter 10. Sequential Analysis
• (C) Sequential analyses will on average reduce the sample size of studies you will
perform, as long as there is a true effect (when a rule to stop for futility has not
been specified).
• (D) Sequential analyses will on average require the same sample size as fixed designs,
but offer more flexibility.
Q2: What is the difference between sequential analysis and optional stopping?
• (A) The only difference is that a sequential analysis is transparently reporting, while
optional stopping is typically not disclosed in a paper.
•
(B) In sequential analysis the Type 1 error rate is controlled, while in optional
stopping the Type 1 error rate is inflated.
• (C) In optional stopping data collection is only terminated when a significant result
has been observed, while in sequential analysis data collection can also stop
when the absence of a meaningful effect has been established.
• (D) In sequential analysis it is not possible to design a study where you analyze the
data after every participant, while you can do this in optional stopping.
Q3: What is the defining feature of the Pocock correction?
• (A) It uses a very conservative alpha level for early looks, and the alpha level at the
last look is close to the unadjusted alpha level in a fixed design.
•
(B) It uses the same alpha level at each look (or almost the same alpha level at each
look, when using an Pocock-like alpha spending function).
• (C) It uses a critical value of 3 at each interim analysis, and spends the remaining
Type 1 error rate at the last look.
• (D) It has a parameter that can be chosen such that the Type 1 error rate is spent
more conservatively or more liberally in early interim analyses.
Q4: A benefit of the O’Brien-Fleming correction is that the alpha level at the last look is
close to the alpha level. Why is this a benefit?
• (A) It means that the sample size based on an a-priori power analysis (which
depends on the alpha level) is close to the sample size in a fixed design, while
allowing additional looks at the data.
314

<!-- p.325 -->
10.9. Test Yourself
•
(B) It means the Type 1 error rate is inflated only a little bit, compared to a fixed
design.
• (C) It means the Type 1 error rate is only a bit more conservative, compared to a
fixed design.
• (D) It means that the sample size based on an a-priori power analysis (which
depends on the alpha level) is always identical to the sample size in a fixed design,
while allowing additional looks at the data.
Q5: A researcher uses a sequential design for a study with 5 looks at the data, with a desired
overall alpha level of 0.05 for a two-sided test, and chooses a Pocock correction. After
continuing data collect to the third look, the researcher observes a p-value of 0.011. Which
statement is true? Note: remember that rpact returns one-sided alpha levels. You can use
the following code by replacing 0 and specifying the typeOfDesign:
design <- rpact::getDesignGroupSequential(
kMax = 0,
typeOfDesign = "",
sided = 0,
alpha = 0.0
)
print(summary(design))
• (A) The researcher can reject the null hypothesis and can terminate data collection.
•
(B) The researcher fails to reject the null hypothesis and needs to continue the data
collection.
Q6: A researcher uses a sequential design for a study with 5 looks at the data, with a desired
overall alpha level of 0.05, and chooses an O’Brien-Fleming correction. After continuing
data collect to the third look, the researcher observes a p-value of 0.011. Which statement is
true (you can use the same code as for Q5)?
• (A) The researcher can reject the null hypothesis and can terminate data collection.
•
(B) The researcher fails to reject the null hypothesis and needs to continue the data
collection.
Q7: For the design in Q5 (using the Pocock correction), what is the sample size required
to achieve 80% power (the default – you can change the default by specifying a different
value than beta = 0.2 in the getDesignGroupSequential function) for an effect size of d =
315

<!-- p.326 -->
Chapter 10. Sequential Analysis
0.5 (which equals a mean difference of 0.5 with a standard deviation of 1). You can use the
code below.
design <- rpact::getDesignGroupSequential(
kMax = 5,
typeOfDesign = "P",
sided = 2,
alpha = 0.05
)
power_res <- rpact::getSampleSizeMeans(
design = design,
groups = 2,
alternative = 0.5,
stDev = 1,
allocationRatioPlanned = 1,
normalApproximation = FALSE)
print(power_res)
• (A) 64 (32 in each independent group)
•
(B) 128 (64 in each independent group)
• (C) 154 (77 in each independent group)
• (D) 158 (79 in each independent group)
Q8: For the design in the previous question, what is the sample size required to achieve 80%
power for an effect size of d = 0.5 for a fixed design with only one look instead of 5? First
update the design (by changing the kMax to 1) and then re-run the code provided with the
previous question.
• (A) 64 (32 in each independent group)
•
(B) 128 (64 in each independent group)
• (C) 154 (77 in each independent group)
• (D) 158 (79 in each independent group)
We see the sample size increases quite a bit because of the choice for the Pocock correction,
and the number of looks (5, which lead to a low alpha level at the final look). The ratio of the
316

<!-- p.327 -->
10.9. Test Yourself
maximum sample size for a sequential design and the sample size for a fixed design is known
as the inflation factor, which is independent of the effect size. Although a-priori power
analyses have not been programmed for all types of tests, the inflation factor can be used to
compute the increased number of observations that is required relative to a fixed design for
any test. Researchers can perform an a-priori power analysis for a fixed design with any tool
they would normally use, and multiply the total number of observations with the inflation
factor to determine the required sample size for a sequential design. The inflation factor can
be retrieved using the getDesignCharacteristics function.
Q9: First, re-run the code to create a sequential design with 5 looks and a Pocock correction
at the data used in Q7. Then, run the code below, and find the inflation factor. What is the
inflation factor, or the required increase in the sample size for a sequential design with 5
looks using the Pocock correction, compared to a fixed design? Note that rpact does not
round up the number of observations for per group to whole numbers when calculating
the inflation factor.
rpact::getDesignCharacteristics(design)
• (A) The inflation factor is 1
•
(B) The inflation factor is 1.0284
• (C) The inflation factor is 1.2286
• (D) The inflation factor is 1.2536
Q10: We see the inflation factor is quite large, and there is a certain probability that we will
have to collect more observations than using a fixed design. Re-run the code for Q7 (for the
Pocock design with 5 looks). We see that on average, if there is a true effect of 0.5, we will be
more efficient than in a fixed design. What is the expected number of subjects under 𝐻1, as
provided by rpact?
• (A) 101.9
•
(B) 104.3
• (C) 125.3
• (D) 152.8
We see the sequential design will on average be more efficient than a fixed design, but the
decision about the trade-off between the specific sequential design used, and whether the
317

<!-- p.328 -->
Chapter 10. Sequential Analysis
possible benefit is worth the risk of collecting additional data, must be made on a case-by-case
basis.
Q11: First, change the code to create a sequential design with 5 looks at the data used in Q7
from the Pocock correction to the OF (O’Brien-Fleming) correction. Then, run the code in
question 9 again, and find the inflation factor for this design. What is the inflation factor?
• (A) The inflation factor is 1
•
(B) The inflation factor is 1.0284
• (C) The inflation factor is 1.2286
• (D) The inflation factor is 1.2536
Q12: It is also possible to stop for futility (or to reject the presence of a specific effect
of interest). Researchers should decide between binding and non-binding beta-spending
functions, but they do not need to decide between binding and non-binding alpha spending
functions. If a researcher observed a statistically significant result at an interim analysis, but
decides not to stop the data collection, but continue the data collection (for example to get
a more precise effect size estimate) what are the consequences?
• (A) The Type 1 error rate will inflate, and the Type 2 error rate will inflate.
•
(B) The Type 1 error rate will inflate, and the Type 2 error rate will not inflate.
• (C) The Type 1 error rate will not inflate, and the Type 2 error rate will inflate.
• (D) The Type 1 error rate will not inflate, and the Type 2 error rate will not inflate.
Q13: In the plot below you see the t-score boundaries for a sequential design to stop to
reject 𝐻0 (the red line) and to reject 𝐻1 (the blue line). At the second interim look, you
perform a test, and observe a t-value of 2. Which decision would you make?
318

<!-- p.329 -->
10.9. Test Yourself
qnorm(1 −0.05) = 1.6449
qnorm(1 −0.05) = 1.6449
−1
0
1
2
3
60.9
121.8
182.8
60.9
121.8
182.8
Sample Size
Futility Bound (Non−Binding) and Critical Value
Critical value
Futility bound (non−binding)
Boundaries
Figure 10.10: Example of O’Brien-Fleming-type boundaries for 3 looks to stop when reject-
ing 𝐻0 (red line) or to stop for futility (blue line) with a 5% Type 1 and Type 2
error.
• (A) You can reject 𝐻0 and stop data collection.
•
(B) You can reject 𝐻1 and stop data collection.
• (C) You reject both 𝐻0 and 𝐻1 and stop data collection.
• (D) You fail to reject both 𝐻0 and 𝐻1 and continue data collection.
10.9.1 Open Questions
1. What is the difference between sequential analysis and optional stopping?
2. What is a possible benefit of using a sequential design over a fixed design?
3. What does it mean to stop data collection for futility?
4. What is the difference in the philosophy of how the alpha is spent across looks between
the Pocock and O’Brien-Fleming approaches?
5. What is the benefit of the fact that the alpha level at the final look when using an
O’Brien-Fleming correction is close to the uncorrected alpha level?
319
