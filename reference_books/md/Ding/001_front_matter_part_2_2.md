# Front matter (part 2/2)

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 11-17. Cite as [Ding/001_front_matter_part_2_2.md p.N].

<!-- p.11 -->
Contents
xi
19 Rosenbaum-Style p-Values for Matched Observational Stud-
ies with Unmeasured Confounding
257
19.1 A model for sensitivity analysis with matched data
. . . . .
257
19.2 Worst-case p-values under Rosenbaum’s sensitivity analysis
model
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
258
19.3 Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
259
19.3.1 Revisiting the LaLonde data
. . . . . . . . . . . . . .
259
19.3.2 Two examples from Rosenbaum’s packages
. . . . . .
260
19.4 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
263
20 Overlap in Observational Studies: Difficulties and Opportu-
nities
267
20.1 Implications of overlap
. . . . . . . . . . . . . . . . . . . . .
267
20.1.1 Trimming in the presence of limited overlap . . . . . .
268
20.1.2 Outcome modeling in the presence of limited overlap .
268
20.2 Causal inference with no overlap: regression discontinuity
. .
269
20.2.1 Examples and graphical diagnostics
. . . . . . . . . .
269
20.2.2 A mathematical formulation of regression discontinuity
271
20.2.3 Regressions near the boundary . . . . . . . . . . . . .
272
20.2.4 An example . . . . . . . . . . . . . . . . . . . . . . . .
274
20.2.5 Problems of regression discontinuity . . . . . . . . . .
276
20.3 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
277
V
Instrumental variables
279
21 An Experimental Perspective of the Instrumental Variable
281
21.1 Encouragement Design and Noncompliance
. . . . . . . . . .
281
21.2 Latent Compliance Status and Effects . . . . . . . . . . . . .
282
21.2.1 Nonparametric identification
. . . . . . . . . . . . . .
282
21.2.2 Estimation
. . . . . . . . . . . . . . . . . . . . . . . .
285
21.3 Covariates
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
287
21.3.1 Covariate adjustment in the CRE . . . . . . . . . . . .
287
21.3.2 Covariates in conditional randomization or uncon-
founded observational studies . . . . . . . . . . . . . .
287
21.4 Weak IV
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
288
21.4.1 Some simulation
. . . . . . . . . . . . . . . . . . . . .
288
21.4.2 A procedure robust to weak IV . . . . . . . . . . . . .
288
21.4.3 Implementation and simulation . . . . . . . . . . . . .
291
21.5 Application . . . . . . . . . . . . . . . . . . . . . . . . . . . .
293
21.6 Interpreting the CACE
. . . . . . . . . . . . . . . . . . . . .
294
21.7 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
296

<!-- p.12 -->
xii
Contents
22 Disentangle Mixture Distributions and Instrumental Vari-
able Inequalities
301
22.1 Disentangle Mixture Distributions
. . . . . . . . . . . . . . .
301
22.2 Testable implications: Instrumental Variable Inequalities
. .
304
22.3 Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
304
22.4 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
308
23 An Econometric Perspective of the Instrumental Variable
315
23.1 Examples of studies with IVs . . . . . . . . . . . . . . . . . .
316
23.2 Brief Review of the Ordinary Least Squares . . . . . . . . . .
317
23.3 Linear Instrumental Variable Model
. . . . . . . . . . . . . .
319
23.4 The Just-Identified Case
. . . . . . . . . . . . . . . . . . . .
320
23.5 The Over-Identified Case
. . . . . . . . . . . . . . . . . . . .
321
23.6 A Special Case: A Single IV for a Single Endogenous Treatment 323
23.6.1 Two-stage least squares . . . . . . . . . . . . . . . . .
323
23.6.2 Indirect least squares . . . . . . . . . . . . . . . . . . .
323
23.6.3 Weak IV . . . . . . . . . . . . . . . . . . . . . . . . . .
324
23.7 Application . . . . . . . . . . . . . . . . . . . . . . . . . . . .
325
23.8 Homework
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
326
24 Application of the Instrumental Variable Method: Fuzzy Re-
gression Discontinuity
329
24.1 Motivating examples
. . . . . . . . . . . . . . . . . . . . . .
329
24.2 Mathematical formulation . . . . . . . . . . . . . . . . . . . .
330
24.3 Application . . . . . . . . . . . . . . . . . . . . . . . . . . . .
332
24.3.1 Re-analyzing Asher and Novosad (2020)’s data . . . .
332
24.3.2 Re-analyzing Li et al. (2015)’s data . . . . . . . . . . .
333
24.4 Discussion
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
335
24.5 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
337
25 Application of the Instrumental Variable Method: Mendelian
Randomization
339
25.1 Background and motivation . . . . . . . . . . . . . . . . . . .
339
25.2 MR based on summary statistics . . . . . . . . . . . . . . . .
342
25.2.1 Fixed-effect estimator
. . . . . . . . . . . . . . . . . .
342
25.2.2 Egger regression
. . . . . . . . . . . . . . . . . . . . .
343
25.3 An example
. . . . . . . . . . . . . . . . . . . . . . . . . . .
344
25.4 Critiques of the analysis based on MR . . . . . . . . . . . . .
346
25.5 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
346
VI
Causal Mechanisms with Post-Treatment Vari-
ables
347

<!-- p.13 -->
Contents
xiii
26 Principal Stratification
349
26.1 Motivating Examples
. . . . . . . . . . . . . . . . . . . . . .
349
26.2 The Problem of Conditioning on the Post-Treatment Variable
350
26.3 Conditioning on the Potential Values of the Post-Treatment
Variable . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
352
26.4 Statistical Inference and Its Difficulty
. . . . . . . . . . . . .
353
26.4.1 Special case: truncation by death with binary outcome
354
26.4.2 An application . . . . . . . . . . . . . . . . . . . . . .
356
26.4.3 Extensions
. . . . . . . . . . . . . . . . . . . . . . . .
356
26.5 Principal score method
. . . . . . . . . . . . . . . . . . . . .
357
26.5.1 Principal score method under strong monotonicity . .
357
26.5.2 An example . . . . . . . . . . . . . . . . . . . . . . . .
359
26.5.3 Extensions
. . . . . . . . . . . . . . . . . . . . . . . .
360
26.6 Other methods . . . . . . . . . . . . . . . . . . . . . . . . . .
360
26.7 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
361
27 Mediation Analysis: Natural Direct and Indirect Effects
365
27.1 Motivating Examples
. . . . . . . . . . . . . . . . . . . . . .
365
27.2 Nested Potential Outcomes
. . . . . . . . . . . . . . . . . . .
366
27.2.1 Natural Direct and Indirect Effects . . . . . . . . . . .
366
27.2.2 Metaphysics or Science . . . . . . . . . . . . . . . . . .
368
27.3 The Mediation Formula
. . . . . . . . . . . . . . . . . . . . .
370
27.4 The Mediation Formula Under Linear Models
. . . . . . . .
374
27.4.1 The Baron–Kenny Method
. . . . . . . . . . . . . . .
374
27.4.2 An Example
. . . . . . . . . . . . . . . . . . . . . . .
375
27.5 Sensitivity analysis
. . . . . . . . . . . . . . . . . . . . . . .
377
27.6 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
377
28 Controlled Direct Effect
381
28.1 Definition of the controlled direct effect
. . . . . . . . . . . .
381
28.2 Identification and estimation of the controlled direct effect
.
381
28.3 Discussion
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
383
28.4 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
384
29 Time-Varying Treatment and Confounding
387
29.1 Basic setup and sequential ignorability
. . . . . . . . . . . .
387
29.2 g-formula and outcome modeling . . . . . . . . . . . . . . . .
389
29.2.1 Plug-in estimation based on outcome modeling . . . .
390
29.2.2 Recursive estimation based on outcome modeling . . .
392
29.3 Inverse propensity score weighting
. . . . . . . . . . . . . . .
393
29.4 Multiple time points . . . . . . . . . . . . . . . . . . . . . . .
394
29.4.1 Marginal structural model . . . . . . . . . . . . . . . .
394
29.4.2 Structural nested model . . . . . . . . . . . . . . . . .
395
29.5 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
398
VII
Appendices
405

<!-- p.14 -->
xiv
Contents
A Probability and Statistics
407
A.1 Probability
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
407
A.1.1
Pearson correlation coefficient and squared multiple cor-
relation coefficient
. . . . . . . . . . . . . . . . . . . .
407
A.1.2
Multivariate Normal random vector
. . . . . . . . . .
407
A.1.3
χ2 and t distributions
. . . . . . . . . . . . . . . . . .
408
A.1.4
Cauchy–Schwarz inequality . . . . . . . . . . . . . . .
408
A.1.5
Tower property and variance decomposition . . . . . .
409
A.1.6
Limiting theorems . . . . . . . . . . . . . . . . . . . .
409
A.1.7
Delta method . . . . . . . . . . . . . . . . . . . . . . .
410
A.2 Statistical inference
. . . . . . . . . . . . . . . . . . . . . . .
411
A.2.1
Point estimation . . . . . . . . . . . . . . . . . . . . .
411
A.2.2
Confidence interval . . . . . . . . . . . . . . . . . . . .
412
A.2.3
Hypothesis testing . . . . . . . . . . . . . . . . . . . .
412
A.2.4
Wald-type confidence interval and test . . . . . . . . .
413
A.2.5
Duality between constructing confidence sets and test-
ing null hypotheses . . . . . . . . . . . . . . . . . . . .
413
A.3 Inference with two-by-two tables
. . . . . . . . . . . . . . . .
414
A.3.1
Fisher’s exact test
. . . . . . . . . . . . . . . . . . . .
414
A.3.2
Estimation with two-by-two tables . . . . . . . . . . .
415
A.4 Two famous problems in statistics
. . . . . . . . . . . . . . .
415
A.4.1
Behrens–Fisher problem . . . . . . . . . . . . . . . . .
415
A.4.2
Fieller–Creasy problem
. . . . . . . . . . . . . . . . .
416
A.5 Monte Carlo method in statistics . . . . . . . . . . . . . . . .
417
A.6 Bootstrap . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
417
A.7 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
419
B Linear and Logistic Regressions
421
B.1
Population ordinary least squares
. . . . . . . . . . . . . . .
421
B.2
Sample ordinary least squares
. . . . . . . . . . . . . . . . .
422
B.3
Frisch–Waugh–Lovell Theorem
. . . . . . . . . . . . . . . . .
423
B.4
Linear model . . . . . . . . . . . . . . . . . . . . . . . . . . .
424
B.5
Weighted least squares
. . . . . . . . . . . . . . . . . . . . .
426
B.6
Logistic regression
. . . . . . . . . . . . . . . . . . . . . . . .
427
B.6.1
Model . . . . . . . . . . . . . . . . . . . . . . . . . . .
427
B.6.2
Maximum likelihood estimate . . . . . . . . . . . . . .
428
B.6.3
Extension to the case-control study . . . . . . . . . . .
429
B.6.4
Logistic regression with weights . . . . . . . . . . . . .
430
B.7
Homework problems . . . . . . . . . . . . . . . . . . . . . . .
430
C Some Useful Lemmas for Simple Random Sampling From a
Finite Population
433
C.1 Lemmas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
433
C.2 Proofs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
435
C.3 Comments on the literature . . . . . . . . . . . . . . . . . . .
437

<!-- p.15 -->
Contents
xv
C.4 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
438

<!-- p.16 -->

<!-- p.17 -->
Preface
Causal inference research and education in the past decade
The past decade has witnessed an explosion of interest in research and edu-
cation in causal inference, due to its wide applications in biomedical research,
social sciences, tech companies, etc. It was quite different even ten years ago
when I was a Ph.D. student in statistics. At that time, causal inference was
not a mainstream research topic in statistics and very few undergraduate and
graduate programs offered courses in causal inference. In the academic world
of statistics, many people were still very skeptical about the foundation of
causal inference. Many leading statisticians were reluctant to accept causal
inference because of the fundamental conceptual difficulties, which differ from
the traditional training of mathematical statistics.
The applications of causal inference in empirical research have changed
the field of statistics in both research and education. In the end, statistics is
not only about abstract theory but also about solving real-world problems.
Many talented researchers have joined the effort to advance our knowledge of
causal inference. Many students are eager to learn state-of-the-art theory and
methods in causal inference so that they are better equipped to solve problems
from various fields.
Due to the needs of the students, my colleagues encouraged me to develop
a course in causal inference. Initially, I taught a graduate-level course cross-
listed under Political Science and Statistics, which was taught by my former
colleague Jas Sekhon for many years at UC Berkeley. Later, I developed this
course for both undergraduate and graduate students. At UC Berkeley, the
course numbers for “Causal Inference” are Stat 156 and Stat 256, with un-
dergraduate students in Stat 156 and graduate students in Stat 256. Students
in both sessions used the same lecture notes and attended the same lectures
given by me and my teaching assistants, although they needed to finish dif-
ferent homework problems, reading assignments, and final projects.
Given the mixed levels of technical preparations of my students, the most
challenging part of my teaching was to balance the interests of both under-
graduate and graduate students. On the one hand, I wanted to present the
materials in an intuitive way and only required the undergraduate students
to have the basic knowledge of probability, statistics, linear regression, and
logistic regression. On the other hand, I also wanted to introduce recent re-
search topics and results to the graduate students. This book is a product of
my efforts in the past seven years.
xvii
