# Front matter

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 1-11. Cite as [Lakens/000_front_matter.md p.N].

<!-- p.1 -->
A guide to designing better experiments, drawing sound
conclusions, and reporting research transparently.
Daniël Lakens

<!-- p.2 -->

<!-- p.3 -->
Table of contents
Preface
1
1
Using p-values to test a hypothesis
3
1.1
Philosophical approaches to p-values
. . . . . . . . . . . . . . . . . . . . .
4
1.2
Creating a null model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
1.3
Calculating a p-value . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
1.4
Which p-values can you expect? . . . . . . . . . . . . . . . . . . . . . . . .
9
1.5
Lindley’s paradox . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
1.6
Correctly reporting and interpreting p-values . . . . . . . . . . . . . . . . .
12
1.7
Preventing common misconceptions about p-values . . . . . . . . . . . . .
15
1.7.1
Misconception 1: A non-significant p-value means that the null
hypothesis is true. . . . . . . . . . . . . . . . . . . . . . . . . . . .
20
1.7.2
Misconception 2: A significant p-value means that the null hy-
pothesis is false. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23
1.7.3
Misconception 3: A significant p-value means that a practically
important effect has been discovered. . . . . . . . . . . . . . . . .
25
1.7.4
Misconception 4: If you have observed a significant finding, the
probability that you have made a Type 1 error (a false positive) is 5%. 26
1.7.5
Misconception 5: One minus the p-value is the probability that
the effect will replicate when repeated. . . . . . . . . . . . . . . . .
27
1.8
Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28
1.8.1
Questions about which p-values you can expect . . . . . . . . . .
28
1.8.2
Questions about p-value misconceptions . . . . . . . . . . . . . .
34
1.8.3
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
2
Error control
43
2.1
Which outcome can you expect if you perform a study? . . . . . . . . . . .
44
2.2
Positive predictive value . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
46
2.3
Type 1 error inflation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49
2.4
Optional stopping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
51
2.5
Justifying Error Rates . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54
2.6
Why you don’t need to adjust your alpha level for all tests you’ll do in your
lifetime. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
58
2.7
Power Analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
60
2.8
Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
61
2.8.1
Questions about the positive predictive value . . . . . . . . . . . .
61
iii

<!-- p.4 -->
Table of contents
2.8.2
Questions about optional stopping . . . . . . . . . . . . . . . . .
63
2.8.3
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . .
69
3
Likelihoods
71
3.1
Likelihood ratios . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
76
3.2
Likelihood of mixed results in sets of studies . . . . . . . . . . . . . . . . .
79
3.3
Likelihoods for t-tests . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
81
3.4
Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
82
3.4.1
Questions about likelihoods . . . . . . . . . . . . . . . . . . . . .
82
3.4.2
Questions about mixed results . . . . . . . . . . . . . . . . . . . .
84
3.4.3
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . .
88
4
Bayesian statistics
89
4.1
Bayes factors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
90
4.2
Updating our belief . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
93
4.3
Preventing common misconceptions about Bayes Factors . . . . . . . . . .
95
4.3.1
Misunderstanding 1: Confusing Bayes Factors with Posterior Odds. 95
4.3.2
Misunderstanding 2: Failing to interpret Bayes Factors as relative
evidence.
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
96
4.3.3
Misunderstanding 3: Not specifying the null and/or alternative
model. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
97
4.3.4
Misunderstanding 4: Claims based on Bayes Factors do not re-
quire error control. . . . . . . . . . . . . . . . . . . . . . . . . . . .
97
4.3.5
Misunderstanding 5: Interpreting Bayes Factors as effect sizes. . .
99
4.4
Bayesian Estimation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
99
4.5
Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 101
4.5.1
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
5
Asking Statistical Questions
107
5.1
Description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107
5.2
Prediction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 108
5.3
Explanation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
5.4
Loosening and Tightening . . . . . . . . . . . . . . . . . . . . . . . . . . . 110
5.5
Three Statistical Philosophies . . . . . . . . . . . . . . . . . . . . . . . . . . 111
5.6
Falsification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113
5.7
Severe Tests . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 115
5.8
Risky Predictions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 116
5.9
Do You Really Want to Test a Hypothesis? . . . . . . . . . . . . . . . . . . 118
5.10 Directional (One-Sided) versus Non-Directional (Two-Sided) Tests . . . . 121
5.11 Systematic Noise, or the Crud Factor . . . . . . . . . . . . . . . . . . . . . 124
5.12 Dealing with Inconsistencies in Science . . . . . . . . . . . . . . . . . . . . 126
5.13 Verisimilitude and Progress in Science . . . . . . . . . . . . . . . . . . . . . 131
iv

<!-- p.5 -->
Table of contents
6
Effect Sizes
135
6.1
Effect sizes
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 136
6.2
The Facebook experiment . . . . . . . . . . . . . . . . . . . . . . . . . . . . 137
6.3
The Hungry Judges study . . . . . . . . . . . . . . . . . . . . . . . . . . . . 139
6.4
Standardised Mean Differences . . . . . . . . . . . . . . . . . . . . . . . . . 140
6.5
Interpreting effect sizes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 145
6.6
Correlations and Variance Explained
. . . . . . . . . . . . . . . . . . . . . 147
6.7
Correcting for Bias . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 150
6.8
Effect Sizes for Interactions . . . . . . . . . . . . . . . . . . . . . . . . . . . 151
6.9
Why Effect Sizes Selected for Significance are Inflated . . . . . . . . . . . . 154
6.10 The Minimal Statistically Detectable Effect . . . . . . . . . . . . . . . . . . 159
6.11 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 162
6.11.1
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 166
7
Confidence Intervals
167
7.1
Population vs. Sample . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 167
7.2
What is a Confidence Interval? . . . . . . . . . . . . . . . . . . . . . . . . . 168
7.3
Interpreting a single confidence interval . . . . . . . . . . . . . . . . . . . . 169
7.4
The relation between confidence intervals and p-values . . . . . . . . . . . 170
7.5
The Standard Error and 95% Confidence Intervals
. . . . . . . . . . . . . 173
7.6
Overlapping Confidence Intervals . . . . . . . . . . . . . . . . . . . . . . . 173
7.7
Prediction Intervals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 174
7.8
Capture Percentages . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 175
7.9
Calculating Confidence Intervals around Standard Deviations. . . . . . . 177
7.10 Computing Confidence Intervals around Effect Sizes . . . . . . . . . . . . 177
7.11 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 180
7.11.1
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 189
8
Sample Size Justification
191
8.1
Six Approaches to Justify Sample Sizes . . . . . . . . . . . . . . . . . . . . 192
8.2
Six Ways to Evaluate Which Effect Sizes are Interesting . . . . . . . . . . . 193
8.3
The Value of Information . . . . . . . . . . . . . . . . . . . . . . . . . . . . 194
8.4
Measuring (Almost) the Entire Population . . . . . . . . . . . . . . . . . . 195
8.5
Resource Constraints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 195
8.6
A-priori Power Analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 198
8.7
Planning for Precision . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 204
8.8
Heuristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 206
8.9
No Justification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 207
8.10 What is Your Inferential Goal? . . . . . . . . . . . . . . . . . . . . . . . . . 208
8.11 What is the Smallest Effect Size of Interest? . . . . . . . . . . . . . . . . . . 208
8.12 The Minimal Statistically Detectable Effect . . . . . . . . . . . . . . . . . . 209
8.13 What is the Expected Effect Size? . . . . . . . . . . . . . . . . . . . . . . . . 211
8.14 Using an Estimate from a Meta-Analysis . . . . . . . . . . . . . . . . . . . 211
8.15 Using an Estimate from a Previous Study . . . . . . . . . . . . . . . . . . . 213
v

<!-- p.6 -->
Table of contents
8.16 Using an Estimate from a Theoretical Model . . . . . . . . . . . . . . . . . 216
8.17 Compute the Width of the Confidence Interval around the Effect Size . . 216
8.18 Plot a Sensitivity Power Analysis . . . . . . . . . . . . . . . . . . . . . . . . 218
8.19 The Distribution of Effect Sizes in a Research Area . . . . . . . . . . . . . 221
8.20 Additional Considerations When Designing an Informative Study . . . . 222
8.21 Compromise Power Analysis . . . . . . . . . . . . . . . . . . . . . . . . . . 222
8.22 What to do if Your Editor Asks for Post-hoc Power? . . . . . . . . . . . . . 226
8.23 Sequential Analyses . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 228
8.24 Increasing Power Without Increasing the Sample Size . . . . . . . . . . . . 229
8.25 Know Your Measure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 232
8.26 Conventions as meta-heuristics . . . . . . . . . . . . . . . . . . . . . . . . . 233
8.27 Sample Size Justification in Qualitative Research . . . . . . . . . . . . . . . 234
8.28 Discussion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 235
8.29 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 235
8.29.1
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 240
9
Equivalence Testing and Interval Hypotheses
241
9.1
Equivalence tests . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 245
9.2
Reporting Equivalence Tests . . . . . . . . . . . . . . . . . . . . . . . . . . 252
9.3
Minimum Effect Tests . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 254
9.4
Power Analysis for Interval Hypothesis Tests . . . . . . . . . . . . . . . . . 256
9.5
The Bayesian ROPE procedure
. . . . . . . . . . . . . . . . . . . . . . . . 258
9.6
Which interval width should be used? . . . . . . . . . . . . . . . . . . . . . 260
9.7
Setting the Smallest Effect Size of Interest . . . . . . . . . . . . . . . . . . . 261
9.8
Specifying a SESOI based on theory . . . . . . . . . . . . . . . . . . . . . . 263
9.9
Anchor based methods to set a SESOI . . . . . . . . . . . . . . . . . . . . . 263
9.10 Specifying a SESOI based on a cost-benefit analysis . . . . . . . . . . . . . 264
9.11 Specifying the SESOI using the small telescopes approach . . . . . . . . . 264
9.12 Setting the Smallest Effect Size of Interest to the Minimal Statistically
Detectable Effect . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
9.13 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 272
9.13.1
Questions about equivalence tests . . . . . . . . . . . . . . . . . . 273
9.13.2
Questions about the small telescopes approach . . . . . . . . . . . 279
9.13.3
Questions about specifying the SESOI as the Minimal Statistically
Detectable Effect . . . . . . . . . . . . . . . . . . . . . . . . . . . . 281
9.13.4
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 283
10 Sequential Analysis
285
10.1 Choosing alpha levels for sequential analyses. . . . . . . . . . . . . . . . . . 287
10.2 The Pocock correction
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 288
10.3 Comparing Spending Functions . . . . . . . . . . . . . . . . . . . . . . . . 291
10.4 Alpha spending functions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 293
10.5 Updating boundaries during a study
. . . . . . . . . . . . . . . . . . . . . 294
10.6 Sample Size for Sequential Designs
. . . . . . . . . . . . . . . . . . . . . . 297
vi

<!-- p.7 -->
Table of contents
10.7 Stopping for futility . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 304
10.8 Reporting the results of a sequential analysis . . . . . . . . . . . . . . . . . 309
10.9 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 313
10.9.1
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 319
11 Meta-analysis
321
11.1 Random Variation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 322
11.2 A single study meta-analysis
. . . . . . . . . . . . . . . . . . . . . . . . . . 326
11.3 Simulating meta-analyses of mean standardized differences . . . . . . . . . 330
11.4 Fixed Effect vs Random Effects . . . . . . . . . . . . . . . . . . . . . . . . . 333
11.5 Simulating meta-analyses for dichotomous outcomes . . . . . . . . . . . . 334
11.6 Heterogeneity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 337
11.7 Exploring heterogeneity through subgroup analyses . . . . . . . . . . . . . 342
11.8 Strengths and weaknesses of meta-analysis . . . . . . . . . . . . . . . . . . 345
11.9 Which results should you report to be included in a future meta-analysis?
346
11.10 Improving the reproducibility of meta-analyses . . . . . . . . . . . . . . . 347
11.11 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 349
11.11.1 Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 353
12 Bias detection
355
12.1 Publication bias . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 357
12.2 Bias detection in meta-analysis . . . . . . . . . . . . . . . . . . . . . . . . . 360
12.3 Trim and Fill . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 369
12.4 PET-PEESE
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 370
12.5 P-value meta-analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 372
12.6 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
12.7 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 380
12.7.1
Open Questions . . . . . . . . . . . . . . . . . . . . . . . . . . . . 386
13 Preregistration and Transparency
387
13.1 Preregistration of the Statistical Analysis Plan . . . . . . . . . . . . . . . . 388
13.2 The value of preregistration
. . . . . . . . . . . . . . . . . . . . . . . . . . 391
13.3 How to preregister . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 393
13.4 Journal Article Reporting Standards
. . . . . . . . . . . . . . . . . . . . . 395
13.5 Deviating from a Preregistration . . . . . . . . . . . . . . . . . . . . . . . . 398
13.6 What Does a Formalized Analytic Strategy Look Like? . . . . . . . . . . . 399
13.7 Are you ready to preregister a hypothesis test? . . . . . . . . . . . . . . . . 402
13.8 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 402
13.8.1
Practical Aspects of an Online Preregistration . . . . . . . . . . . 407
13.8.2
Pre-registering on PsychArchives by ZPID . . . . . . . . . . . . . 407
13.8.3
Pre-registering on the Open Science Framework . . . . . . . . . . 410
13.8.4
Pre-registering on AsPredicted . . . . . . . . . . . . . . . . . . . . 412
vii

<!-- p.8 -->
Table of contents
14 Computational Reproducibility
415
14.1 Step 1: Setting up a GitHub repository . . . . . . . . . . . . . . . . . . . . 416
14.2 Step 2: Cloning your GitHub repository into RStudio . . . . . . . . . . . 419
14.3 Step 3: Creating an R Markdown file . . . . . . . . . . . . . . . . . . . . . 425
14.4 Step 4: Reproducible Data Analysis in R Studio . . . . . . . . . . . . . . . 429
14.5 Step 5: Committing and Pushing to GitHub . . . . . . . . . . . . . . . . . 434
14.6 Step 6: Reproducible Data Analysis . . . . . . . . . . . . . . . . . . . . . . 437
14.6.1
Extra: APA formatted manuscripts in papaja . . . . . . . . . . . . 442
14.7 Step 7: Organizing Your Data and Code . . . . . . . . . . . . . . . . . . . 444
14.8 Step 8: Archiving Your Data and Code . . . . . . . . . . . . . . . . . . . . 444
14.8.1
EXTRA: Sharing Reproducible Code on Code Ocean . . . . . . 449
14.9 Some points for improvement in computational reproducibility . . . . . . 455
14.10 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 455
15 Research Integrity
457
15.1 Questionable Research Practices . . . . . . . . . . . . . . . . . . . . . . . . 459
15.2 Fabrication, Falsification, and Plagiarism . . . . . . . . . . . . . . . . . . . 462
15.3 Informed consent and data privacy
. . . . . . . . . . . . . . . . . . . . . . 463
15.4 Conflicts of Interest . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 464
15.5 Research ethics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 465
15.6 Test Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 465
15.7 Grade Yourself . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 468
16 Confirmation Bias and Organized Skepticism
471
16.1 Confirmation bias in science . . . . . . . . . . . . . . . . . . . . . . . . . . 476
16.2 Organized Skepticism . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 479
16.2.1
Error control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 480
16.2.2
Preregistration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 480
16.2.3
Independent Replication Studies . . . . . . . . . . . . . . . . . . . 481
16.2.4
Peer Review . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 481
16.2.5
Double-Checking Errors . . . . . . . . . . . . . . . . . . . . . . . 483
16.2.6
The Devil’s Advocate . . . . . . . . . . . . . . . . . . . . . . . . . 484
16.2.7
Adversarial Collaborations . . . . . . . . . . . . . . . . . . . . . . 485
16.2.8
Red Team Science . . . . . . . . . . . . . . . . . . . . . . . . . . . 485
16.2.9
Blinding . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 486
16.2.10 Separating Theorists from Experimentalists . . . . . . . . . . . . . 487
16.2.11 Method of multiple working hypotheses . . . . . . . . . . . . . . 487
16.3 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 489
17 Replication Studies
491
17.1 Why replication studies are important . . . . . . . . . . . . . . . . . . . . . 495
17.2 Direct versus conceptual replications . . . . . . . . . . . . . . . . . . . . . 497
17.3 Analyzing Replication Studies. . . . . . . . . . . . . . . . . . . . . . . . . . 499
17.4 Replication studies or lower alpha levels? . . . . . . . . . . . . . . . . . . . 508
viii

<!-- p.9 -->
Table of contents
17.5 When replication studies yield conflicting results
. . . . . . . . . . . . . . 511
17.6 Why are replication studies so rare? . . . . . . . . . . . . . . . . . . . . . . 516
References
517
Change Log
551
ix

<!-- p.10 -->

<!-- p.11 -->
Preface
“No book can ever be finished. While working on it we learn just enough
to find it immature the moment we turn away from it.” Karl Popper,
The Open Society and its Enemies
This open educational resource integrates information from my blog, my MOOCs Improv-
ing Your Statistical Inferences and Improving Your Statistical Questions, and my scientific
work. The goal is to make the information more accessible, and easier to update in the
future.
I have re-used and adapted (parts of) my own open access articles, without adding quotation
marks. Immense gratitude to my collaborators Casper Albers, Farid Anvari, Aaron Caldwell,
Harlan Cambell, Nicholas Coles, Lisa DeBruine, Marie Delacre, Zoltan Dienes, Noah van
Dongen, Alexander Etz, Ellen Evers, Jaroslav Gottfriend, Seth Green, Christopher Harms,
Arianne Herrera-Bennett, Joe Hilgard, Peder Isager, Maximilian Maier, Neil McLatchie,
Brian Nosek, Friedrich Pahlke, Pepijn Obels, Amy Orben, Anne Scheel, Janneke Staaks, Leo
Tiokhin, Mehmet Tunç, Duygu Uygun Tunç, and Gernot Wassmer, who have contributed
substantially to the ideas in this open educational resource. I would also like to thank Zeki
Akyol, Emrah Er, Max Ditroilo, Lewis Halsey, Kyle Hamilton, David Lane, Elen LeFoll,
Jeremiah Lewis, Mike Smith, and Leong Utek who gave comments on GitHub or Twitter
to improve this textbook. The first version of this textbook was created during a sabbatical
at Padova University, with thanks to the Advanced Data Analysis for Psychological Science
students, and Gianmarco Altoè and Ughetta Moscardino for their hospitality.
Thanks to Dale Barr and Lisa DeBruine for the webexercises package that is used to create
the interactive questions at the end of each chapter. Thanks to Nick Brown for his editing
service.
If you find any mistakes, or have suggestions for improvement, you can submit an issue on
the GitHub page of this open educational resource. You can also download a pdf or epub
version (click the download button in the menu on the top left). This work is shared under
a CC-BY-NC-SA License. You can cite this resource as:
Lakens, D. (2022). Improving Your Statistical Inferences. Retrieved from https://lak-
ens.github.io/statistical_inferences/. https://doi.org/10.5281/zenodo.6409077
1
