# Front matter (part 1/2)

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 1-10. Cite as [Ding/000_front_matter_part_1_2.md p.N].

<!-- p.1 -->
Peng Ding
A First Course in Causal
Inference
arXiv:2305.18793v2  [stat.ME]  3 Oct 2023

<!-- p.2 -->

<!-- p.3 -->
To students and readers who are interested in causal
inference

<!-- p.4 -->

<!-- p.5 -->
Contents
Preface
xvii
Acronyms
xxiii
Notation
xxv
I
Introduction
1
1
Correlation, Association, and the Yule–Simpson Paradox
3
1.1
Traditional view of statistics
. . . . . . . . . . . . . . . . . .
3
1.2
Some commonly-used measures of association . . . . . . . . .
4
1.2.1
Correlation and regression . . . . . . . . . . . . . . . .
4
1.2.2
Contingency tables . . . . . . . . . . . . . . . . . . . .
5
1.3
An example of the Yule–Simpson Paradox
. . . . . . . . . .
7
1.3.1
Data . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
1.3.2
Explanation . . . . . . . . . . . . . . . . . . . . . . . .
8
1.3.3
Geometry of the Yule–Simpson Paradox . . . . . . . .
9
1.4
The Berkeley graduate school admission data . . . . . . . . .
10
1.5
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
13
2
Potential Outcomes
15
2.1
Experimentalists’ view of causal inference . . . . . . . . . . .
15
2.2
Formal notation of potential outcomes . . . . . . . . . . . . .
16
2.2.1
Causal effects, subgroups, and the non-existence of
Yule–Simpson Paradox . . . . . . . . . . . . . . . . . .
18
2.2.2
Subtlety of the definition of the experimental unit
. .
18
2.3
Treatment assignment mechanism
. . . . . . . . . . . . . . .
19
2.4
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
21
II
Randomized experiments
23
3
The Completely Randomized Experiment and the Fisher
Randomization Test
25
3.1
CRE
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
3.2
FRT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
3.3
Canonical choices of the test statistic
. . . . . . . . . . . . .
28
3.4
A case study of the LaLonde experimental data
. . . . . . .
33
v

<!-- p.6 -->
vi
Contents
3.5
Some history of randomized experiments and FRT . . . . . .
35
3.5.1
James Lind’s experiment
. . . . . . . . . . . . . . . .
35
3.5.2
Lady tasting tea
. . . . . . . . . . . . . . . . . . . . .
37
3.5.3
Two Fisherian principles for experiments
. . . . . . .
38
3.6
Discussion
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
38
3.6.1
Other sharp null hypotheses and confidence intervals .
38
3.6.2
Other test statistics
. . . . . . . . . . . . . . . . . . .
39
3.6.3
Final remarks . . . . . . . . . . . . . . . . . . . . . . .
39
3.7
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
40
4
Neymanian Repeated Sampling Inference in Completely
Randomized Experiments
43
4.1
Finite population quantities
. . . . . . . . . . . . . . . . . .
43
4.2
Neyman (1923)’s theorem . . . . . . . . . . . . . . . . . . . .
44
4.3
Proofs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
47
4.4
Regression analysis of the CRE . . . . . . . . . . . . . . . . .
49
4.5
Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
50
4.5.1
Simulation
. . . . . . . . . . . . . . . . . . . . . . . .
50
4.5.2
Heavy-tailed outcome and failure of Normal approxima-
tions . . . . . . . . . . . . . . . . . . . . . . . . . . . .
51
4.5.3
Application . . . . . . . . . . . . . . . . . . . . . . . .
51
4.6
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
55
5
Stratification and Post-Stratification in Randomized Experi-
ments
59
5.1
Stratification
. . . . . . . . . . . . . . . . . . . . . . . . . . .
59
5.2
FRT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
61
5.2.1
Theory
. . . . . . . . . . . . . . . . . . . . . . . . . .
61
5.2.2
An application . . . . . . . . . . . . . . . . . . . . . .
63
5.3
Neymanian inference
. . . . . . . . . . . . . . . . . . . . . .
66
5.3.1
Point and interval estimation . . . . . . . . . . . . . .
66
5.3.2
Numerical examples . . . . . . . . . . . . . . . . . . .
66
5.3.3
Comparing the SRE and the CRE
. . . . . . . . . . .
70
5.4
Post-stratification in a CRE
. . . . . . . . . . . . . . . . . .
72
5.4.1
Meinert et al. (1970)’s Example . . . . . . . . . . . . .
73
5.4.2
Chong et al. (2016)’s Example
. . . . . . . . . . . . .
73
5.5
Practical questions . . . . . . . . . . . . . . . . . . . . . . . .
75
5.6
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
76
6
Rerandomization and Regression Adjustment
81
6.1
Rerandomization . . . . . . . . . . . . . . . . . . . . . . . . .
81
6.1.1
Experimental design . . . . . . . . . . . . . . . . . . .
81
6.1.2
Statistical inference
. . . . . . . . . . . . . . . . . . .
82
6.2
Regression adjustment
. . . . . . . . . . . . . . . . . . . . .
85
6.2.1
Covariate-adjusted FRT . . . . . . . . . . . . . . . . .
85

<!-- p.7 -->
Contents
vii
6.2.2
Analysis of covariance and extensions
. . . . . . . . .
86
6.2.2.1
Some heuristics for Lin (2013)’s results
. . .
86
6.2.2.2
Understanding Lin (2013)’s estimator via pre-
dicting the potential outcomes . . . . . . . .
89
6.2.2.3
Understanding Lin (2013)’s estimator via ad-
justing for covariate imbalance . . . . . . . .
90
6.2.3
Some additional remarks on regression adjustment . .
90
6.2.3.1
Duality between ReM and regression adjust-
ment
. . . . . . . . . . . . . . . . . . . . . .
90
6.2.3.2
Equivalence
of
regression
adjustment
and
post-stratification
. . . . . . . . . . . . . . .
91
6.2.3.3
Difference-in-difference as a special case of co-
variate adjustment ˆτ(β1, β0)
. . . . . . . . .
91
6.2.4
Extension to the SRE . . . . . . . . . . . . . . . . . .
92
6.3
Unification, combination, and comparison . . . . . . . . . . .
92
6.4
Simulation
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
93
6.5
Final remarks
. . . . . . . . . . . . . . . . . . . . . . . . . .
95
6.6
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
96
7
Matched-Pairs Experiment
99
7.1
Design of the experiment and potential outcomes
. . . . . .
99
7.2
FRT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
100
7.3
Neymanian inference
. . . . . . . . . . . . . . . . . . . . . .
103
7.4
Covariate adjustment
. . . . . . . . . . . . . . . . . . . . . .
105
7.4.1
FRT . . . . . . . . . . . . . . . . . . . . . . . . . . . .
106
7.4.2
Regression adjustment . . . . . . . . . . . . . . . . . .
106
7.5
Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
108
7.5.1
Darwin’s data comparing cross-fertilizing and self-
fertilizing on the height of corns
. . . . . . . . . . . .
108
7.5.2
Children’s television workshop experiment data . . . .
110
7.6
Comparing the MPE and CRE . . . . . . . . . . . . . . . . .
112
7.7
Extension to the general matched experiment . . . . . . . . .
113
7.7.1
FRT . . . . . . . . . . . . . . . . . . . . . . . . . . . .
113
7.7.2
Estimating the average of the within-strata effects . .
114
7.7.3
A more general causal estimand . . . . . . . . . . . . .
114
7.8
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
115
8
Unification of the Fisherian and Neymanian Inferences in
Randomized Experiments
119
8.1
Testing strong and weak null hypotheses in the CRE
. . . .
119
8.2
Covariate-adjusted FRTs in the CRE
. . . . . . . . . . . . .
121
8.3
A simulation study
. . . . . . . . . . . . . . . . . . . . . . .
122
8.4
General recommendations . . . . . . . . . . . . . . . . . . . .
122
8.5
A case study
. . . . . . . . . . . . . . . . . . . . . . . . . . .
124
8.6
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
125

<!-- p.8 -->
viii
Contents
9
Bridging Finite and Super Population Causal Inference
129
9.1
CRE
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
130
9.2
Simulation under the CRE: the super population perspective
132
9.3
Extension to the SRE
. . . . . . . . . . . . . . . . . . . . . .
133
9.4
Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
134
III
Observational studies
137
10 Observational Studies, Selection Bias, and Nonparametric
Identification of Causal Effects
139
10.1 Motivating Examples
. . . . . . . . . . . . . . . . . . . . . .
139
10.2 Causal effects and selection bias under the potential outcomes
framework
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
141
10.3 Sufficient conditions for nonparametric identification of causal
effects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
142
10.3.1 Identification . . . . . . . . . . . . . . . . . . . . . . .
142
10.3.2 Plausibility of the ignorability assumption . . . . . . .
145
10.4 Two simple estimation strategies and their limitations . . . .
146
10.4.1 Stratification or standardization based on discrete co-
variates . . . . . . . . . . . . . . . . . . . . . . . . . .
146
10.4.2 Outcome regression
. . . . . . . . . . . . . . . . . . .
147
10.5 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
149
11 The Central Role of the Propensity Score in Observational
Studies for Causal Effects
153
11.1 The propensity score as a dimension reduction tool
. . . . .
154
11.1.1 Theory
. . . . . . . . . . . . . . . . . . . . . . . . . .
154
11.1.2 Propensity score stratification . . . . . . . . . . . . . .
155
11.1.3 Application . . . . . . . . . . . . . . . . . . . . . . . .
157
11.2 Propensity score weighting
. . . . . . . . . . . . . . . . . . .
158
11.2.1 Theory
. . . . . . . . . . . . . . . . . . . . . . . . . .
158
11.2.2 Inverse propensity score weighting estimators . . . . .
160
11.2.3 A problem of IPW and a fundamental problem of causal
inference . . . . . . . . . . . . . . . . . . . . . . . . . .
160
11.2.4 Application . . . . . . . . . . . . . . . . . . . . . . . .
161
11.3 The balancing property of the propensity score . . . . . . . .
163
11.3.1 Theory
. . . . . . . . . . . . . . . . . . . . . . . . . .
163
11.3.2 Covariate balance check . . . . . . . . . . . . . . . . .
164
11.4 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
164
12 The Doubly Robust or the Augmented Inverse Propensity
Score Weighting Estimator for the Average Causal Effect
169
12.1 The doubly robust estimator
. . . . . . . . . . . . . . . . . .
170
12.1.1 Population version . . . . . . . . . . . . . . . . . . . .
170
12.1.2 Sample version . . . . . . . . . . . . . . . . . . . . . .
171
12.2 More intuition and theory for the doubly robust estimator
.
172

<!-- p.9 -->
Contents
ix
12.2.1 Reducing the variance of the IPW estimator . . . . . .
172
12.2.2 Reducing the bias of the outcome regression estimator
173
12.3 Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
173
12.3.1 Summary of some canonical estimators for τ
. . . . .
173
12.3.2 Simulation
. . . . . . . . . . . . . . . . . . . . . . . .
175
12.3.3 Applications
. . . . . . . . . . . . . . . . . . . . . . .
176
12.4 Some further discussion
. . . . . . . . . . . . . . . . . . . . .
177
12.5 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
178
13 The Average Causal Effect on the Treated Units and Other
Estimands
181
13.1 Nonparametric identification of τT
. . . . . . . . . . . . . .
181
13.2 Inverse propensity score weighting and doubly robust estima-
tion of τT
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
183
13.3 An example
. . . . . . . . . . . . . . . . . . . . . . . . . . .
186
13.4 Other estimands
. . . . . . . . . . . . . . . . . . . . . . . . .
187
13.5 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
189
14 Using the Propensity Score in Regressions for Causal Effects 193
14.1 Regressions with the propensity score as a covariate
. . . . .
193
14.2 Regressions weighted by the inverse of the propensity score
.
196
14.2.1 Average causal effect . . . . . . . . . . . . . . . . . . .
196
14.2.2 Average causal effect on the treated units . . . . . . .
199
14.3 Homework problems . . . . . . . . . . . . . . . . . . . . . . .
200
15 Matching in Observational Studies
203
15.1 A simple starting point: many more control units
. . . . . .
203
15.2 A more complicated but realistic scenario . . . . . . . . . . .
205
15.3 Matching estimator for the average causal effect
. . . . . . .
206
15.3.1 Point estimation and bias correction . . . . . . . . . .
206
15.3.2 Connection with the doubly robust estimators . . . . .
208
15.4 Matching estimator for the average causal effect on the treated 209
15.5 A case study
. . . . . . . . . . . . . . . . . . . . . . . . . . .
210
15.5.1 Experimental data . . . . . . . . . . . . . . . . . . . .
210
15.5.2 Observational data . . . . . . . . . . . . . . . . . . . .
212
15.5.3 Covariate balance checks . . . . . . . . . . . . . . . . .
213
15.6 Discussion
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
214
15.7 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
214
IV
Difficulties and challenges of observational stud-
ies
217

<!-- p.10 -->
x
Contents
16 Difficulties of Unconfoundedness in Observational Studies for
Causal Effects
219
16.1 Some basics of the causal diagram
. . . . . . . . . . . . . . .
219
16.2 Assessing the unconfoundedness assumption
. . . . . . . . .
220
16.2.1 Using negative outcomes . . . . . . . . . . . . . . . . .
221
16.2.2 Using negative exposures
. . . . . . . . . . . . . . . .
222
16.2.3 Summary . . . . . . . . . . . . . . . . . . . . . . . . .
222
16.3 Problems of over-adjustment
. . . . . . . . . . . . . . . . . .
223
16.3.1 M-bias . . . . . . . . . . . . . . . . . . . . . . . . . . .
223
16.3.2 Z-bias . . . . . . . . . . . . . . . . . . . . . . . . . . .
225
16.3.3 What covariates should we adjust for in observational
studies? . . . . . . . . . . . . . . . . . . . . . . . . . .
227
16.4 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
228
17 E-Value: Evidence for Causation in Observational Studies
with Unmeasured Confounding
231
17.1 Cornfield-type sensitivity analysis
. . . . . . . . . . . . . . .
231
17.2 E-value
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
235
17.3 A classic example
. . . . . . . . . . . . . . . . . . . . . . . .
236
17.4 Extensions
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
237
17.4.1 E-value and Bradford Hill’s criteria for causation . . .
237
17.4.2 E-value after logistic regression . . . . . . . . . . . . .
239
17.4.3 Non-zero true causal effect
. . . . . . . . . . . . . . .
241
17.5 Critiques and responses
. . . . . . . . . . . . . . . . . . . . .
241
17.5.1 E-value is just a monotone transformation of the risk
ratio . . . . . . . . . . . . . . . . . . . . . . . . . . . .
241
17.5.2 Calibration of the E-value . . . . . . . . . . . . . . . .
242
17.5.3 It works the best for a binary outcome and the risk ratio 242
17.6 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
243
18 Sensitivity Analysis for the Average Causal Effect with Un-
measured Confounding
247
18.1 Introduction
. . . . . . . . . . . . . . . . . . . . . . . . . . .
247
18.2 Manski-type worse-case bounds on the average causal effect
without assumptions . . . . . . . . . . . . . . . . . . . . . . .
248
18.3 Sensitivity analysis for the average causal effect
. . . . . . .
250
18.3.1 Identification formulas . . . . . . . . . . . . . . . . . .
250
18.3.2 Example . . . . . . . . . . . . . . . . . . . . . . . . . .
252
18.3.2.1 R functions for sensitivity analysis . . . . . .
252
18.3.2.2 Revisit Example 10.3
. . . . . . . . . . . . .
253
18.4 Homework Problems . . . . . . . . . . . . . . . . . . . . . . .
254
