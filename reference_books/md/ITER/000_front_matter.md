# Front matter

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 1-5. Cite as [ITER/000_front_matter.md p.N].

<!-- p.1 -->
Introduction to Econometrics with R
Christoph Hanck, Martin Arnold, Alexander Gerber, and Martin Schmelzer
2024-02-13

<!-- p.2 -->
Contents
Preface
4
1
Introduction
6
1.1
Colophon
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
1.2
A Very Short Introduction to R and RStudio . . . . . . . . . . . . . . . . . . . . . . . . .
11
2
Probability Theory
14
2.1
Random Variables and Probability Distributions
. . . . . . . . . . . . . . . . . . . . . .
14
2.2
Random Sampling and the Distribution of Sample Averages . . . . . . . . . . . . . . . .
33
2.3
Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
3
A Review of Statistics using R
46
3.1
Estimation of the Population Mean . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
46
3.2
Properties of the Sample Mean . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
48
3.3
Hypothesis Tests concerning the Population Mean
. . . . . . . . . . . . . . . . . . . . .
54
3.4
Confidence Intervals for the Population Mean . . . . . . . . . . . . . . . . . . . . . . . .
65
3.5
Comparing Means from Different Populations . . . . . . . . . . . . . . . . . . . . . . . .
67
3.6
An Application to the Gender Gap of Earnings . . . . . . . . . . . . . . . . . . . . . . .
69
3.7
Scatterplots, Sample Covariance and Sample Correlation . . . . . . . . . . . . . . . . . .
71
3.8
Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
74
4
Linear Regression with One Regressor
75
4.1
Simple Linear Regression
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
75
4.2
Estimating the Coefficients of the Linear Regression Model
. . . . . . . . . . . . . . . .
77
4.3
Measures of Fit . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
83
4.4
The Least Squares Assumptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
85
4.5
The Sampling Distribution of the OLS Estimator . . . . . . . . . . . . . . . . . . . . . .
90
4.6
Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
98
5
Hypothesis Tests and Confidence Intervals in SLR Model
99
5.1
Testing Two-Sided Hypotheses concerning the Slope Coefficient . . . . . . . . . . . . . .
99
5.2
Confidence Intervals for Regression Coefficients . . . . . . . . . . . . . . . . . . . . . . . 103
5.3
Regression when X is a Binary Variable
. . . . . . . . . . . . . . . . . . . . . . . . . . . 108
5.4
Heteroskedasticity and Homoskedasticity . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
5.5
The Gauss-Markov Theorem . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 119
5.6
Using the t-Statistic in Regression when the Sample Size Is Small . . . . . . . . . . . . . 122
5.7
Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124
6
Regression Models with Multiple Regressors
125
6.1
Omitted Variable Bias . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 125
1

<!-- p.3 -->
CONTENTS
2
6.2
The Multiple Regression Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 128
6.3
Measures of Fit in Multiple Regression . . . . . . . . . . . . . . . . . . . . . . . . . . . . 129
6.4
OLS Assumptions in Multiple Regression
. . . . . . . . . . . . . . . . . . . . . . . . . . 131
6.5
The Distribution of the OLS Estimators in Multiple Regression . . . . . . . . . . . . . . 139
6.6
Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 142
7
Hypothesis Tests and Confidence Intervals in MR Models
143
7.1
Hypothesis Tests and Confidence Intervals for a Single Coefficient . . . . . . . . . . . . . 143
7.2
An Application to Test Scores and the Student-Teacher Ratio . . . . . . . . . . . . . . . 145
7.3
Joint Hypothesis Testing using the F-Statistic . . . . . . . . . . . . . . . . . . . . . . . . 147
7.4
Confidence Sets for Multiple Coefficients . . . . . . . . . . . . . . . . . . . . . . . . . . . 149
7.5
Model Specification for Multiple Regression . . . . . . . . . . . . . . . . . . . . . . . . . 151
7.6
Analysis of the Test Score Data Set . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 155
7.7
Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 159
8
Nonlinear Regression Functions
160
8.1
A General Strategy for Modelling Nonlinear Regression Functions . . . . . . . . . . . . . 160
8.2
Nonlinear Functions of a Single Independent Variable
. . . . . . . . . . . . . . . . . . . 163
8.3
Interactions between Independent Variables . . . . . . . . . . . . . . . . . . . . . . . . . 174
8.4
Nonlinear Effects on Test Scores of the Student-Teacher Ratio . . . . . . . . . . . . . . . 190
8.5
Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 197
9
Assessing Studies Based on Multiple Regression
198
9.1
Internal and External Validity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 199
9.2
Threats to Internal Validity of Multiple Regression Analysis . . . . . . . . . . . . . . . . 199
9.3
Internal and External Validity when the Regression is used for Forecasting . . . . . . . . 212
9.4
Example: Test Scores and Class Size . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 213
9.5
Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 223
10 Regression with Panel Data
224
10.1 Panel Data
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 225
10.2 Panel Data with Two Time Periods: “Before and After” Comparisons
. . . . . . . . . . 232
10.3 Fixed Effects Regression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 234
10.4 Regression with Time Fixed Effects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 237
10.5 The Fixed Effects Regression Assumptions and Standard Errors for Fixed Effects Regression239
10.6 Drunk Driving Laws and Traffic Deaths . . . . . . . . . . . . . . . . . . . . . . . . . . . 241
10.7 Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 245
11 Regression with a Binary Dependent Variable
246
11.1 Binary Dependent Variables and the Linear Probability Model
. . . . . . . . . . . . . . 247
11.2 Probit and Logit Regression . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 251
11.3 Estimation and Inference in the Logit and Probit Models
. . . . . . . . . . . . . . . . . 257
11.4 Application to the Boston HMDA Data
. . . . . . . . . . . . . . . . . . . . . . . . . . . 260
11.5 Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 266
12 Instrumental Variables Regression
267
12.1 The IV Estimator with a Single Regressor and a Single Instrument . . . . . . . . . . . . 267
12.2 The General IV Regression Model
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 272
12.3 Checking Instrument Validity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 275
12.4 Application to the Demand for Cigarettes . . . . . . . . . . . . . . . . . . . . . . . . . . 277
12.5 Where Do Valid Instruments Come From? . . . . . . . . . . . . . . . . . . . . . . . . . . 282
12.6 Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 283

<!-- p.4 -->
CONTENTS
3
13 Experiments and Quasi-Experiments
284
13.1 Potential Outcomes, Causal Effects and Idealized Experiments
. . . . . . . . . . . . . . 285
13.2 Threats to Validity of Experiments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 286
13.3 Experimental Estimates of the Effect of Class Size Reductions . . . . . . . . . . . . . . . 287
13.4 Quasi Experiments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 297
13.5 Exercises
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 308
14 Introduction to Time Series Regression and Forecasting
309
14.1 Using Regression Models for Forecasting . . . . . . . . . . . . . . . . . . . . . . . . . . . 310
14.2 Time Series Data and Serial Correlation . . . . . . . . . . . . . . . . . . . . . . . . . . . 310
14.3 Autoregressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 317
14.4 Can You Beat the Market? (Part I)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 321
14.5 Additional Predictors and The ADL Model
. . . . . . . . . . . . . . . . . . . . . . . . . 323
14.6 Lag Length Selection using Information Criteria
. . . . . . . . . . . . . . . . . . . . . . 332
14.7 Nonstationarity I: Trends
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 335
14.8 Nonstationarity II: Breaks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 347
14.9 Can You Beat the Market? (Part II) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 353
15 Estimation of Dynamic Causal Effects
359
15.1 The Orange Juice Data
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 359
15.2 Dynamic Causal Effects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 363
15.3 Dynamic Multipliers and Cumulative Dynamic Multipliers . . . . . . . . . . . . . . . . . 364
15.4 HAC Standard Errors
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 366
15.5 Estimation of Dynamic Causal Effects with Strictly Exogeneous Regressors
. . . . . . . 368
15.6 Orange Juice Prices and Cold Weather . . . . . . . . . . . . . . . . . . . . . . . . . . . . 374
16 Additional Topics in Time Series Regression
382
16.1 Vector Autoregressions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 383
16.2 Orders of Integration and the DF-GLS Unit Root Test . . . . . . . . . . . . . . . . . . . 391
16.3 Cointegration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 394
16.4 Volatility Clustering and Autoregressive Conditional Heteroskedasticity
. . . . . . . . . 401

<!-- p.5 -->
Preface
Chair of Econometrics, Department of Business Administration and Economics University of Duisburg-
Essen Essen, Germany info@econometrics-with-r.org.
Last updated on Tuesday, February 13,
2024.
Over the last few years, the statistical programming language R has become an integral part of the
curricula of econometrics classes we teach at the University of Duisburg-Essen. We regularly found that
a large share of the students, especially in our introductory undergraduate econometrics courses, had
not been exposed to any programming language before and thus had difficulty to engage with learning
R on their own. With little background in statistics and econometrics, beginners naturally have a
hard time understanding the benefits of having R skills for learning and applying econometrics. These
particularly include the ability to conduct, document and communicate empirical studies and having the
ability to program simulation studies which is helpful, e.g., for comprehending and validating theorems
which usually are not easily grasped by mere brooding over formulas. Being applied economists and
econometricians, we value and wish to share with our students all of these capabilities.
Instead of confronting students with pure coding exercises and complementary classic literature like
the book by Venables and Smith (2010), we figured it would be better to provide interactive learning
material that blends R code with the contents of the well-received textbook Introduction to Econometrics
by Stock and Watson (2015) which serves as a basis for the lecture. This material is gathered in the
present book Introduction to Econometrics with R, an empirical companion to Stock and Watson (2015).
It is an interactive script in the style of a reproducible research report that not only enables students
to learn how results of case studies can be replicated with R but also strengthens their ability in using
the newly acquired skills in other empirical applications.
Conventions Used in this Book
• Italic text indicates new terms, names, buttons and the like.
• Monospaced font is generally used in paragraphs to refer to R code. This includes commands,
variables, functions, data types, databases, and file names.
• Monospaced font on gray background indicates R code that can be typed literally by you. It
may appear in paragraphs for better distinguishability among executable and non-executable
code statements but it will mostly be encountered in shape of large blocks of R code. These
blocks are referred to as code chunks.
Acknowledgement
We thank the Stifterverband für die Deutsche Wissenschaft e.V. and the Ministry of Culture and Science
of North Rhine-Westphalia for their financial support. Also, we are grateful to Alexander Blasberg
for proofreading and his effort in helping with programming the exercises. A special thanks goes to
Achim Zeileis (University of Innsbruck) and Christian Kleiber (University of Basel) for their advice and
4
