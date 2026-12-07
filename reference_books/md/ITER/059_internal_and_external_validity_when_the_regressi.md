# Assessing Studies Based on Multiple Regression > Internal and External Validity when the Regression is used for Forecasting

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 213-214. Cite as [ITER/059_internal_and_external_validity_when_the_regressi.md p.N].

<!-- p.213 -->
CHAPTER 9. ASSESSING STUDIES BASED ON MULTIPLE REGRESSION
212
Sources of Inconsistency of OLS Standard Errors
There are two central threats to computation of consistent OLS standard errors:
1. Heteroskedasticity:
implications of heteroskedasticiy have been discussed in Chapter 5.
Heteroskedasticity-robust standard errors as computed by the function vcovHC() from the
package sandwich produce valid standard errors under heteroskedasticity.
2. Serial correlation: if the population regression error is correlated across observations, we have
serial correlation. This often happens in applications where repeated observations are used, e.g.,
in panel data studies. As for heteroskedasticity, vcovHC() can be used to obtain valid standard
errors when there is serial correlation.
Inconsistent standard errors will produce invalid hypothesis tests and wrong confidence intervals. For
example, when testing the null that some model coefficient is zero, we cannot trust the outcome anymore
because the test may fail to have a size of 5% due to the wrongly computed standard error.
Key Concept 9.7 summarizes all threats to internal validity discussed above.
Key Concept 9.7
Threats to Internal Validity of a Regression Study
The five primary threats to internal validity of a multiple regression study are:
1. Omitted variables.
2. Misspecification of functional form.
3. Errors in variables (measurement errors in the regressors).
4. Sample selection.
5. Simultaneous causality.
All these threats lead to failure of the first least squares assumption
E(ui|X1i, . . . , Xki)̸ = 0,
so that the OLS estimator is biased and inconsistent.
Furthermore, if one does not adjust for heteroskedasticity and/or serial correlation, incorrect
standard errors may be a threat to internal validity of the study.
9.3
Internal and External Validity when the Regression is used
for Forecasting
Recall the regression of test scores on the student-teacher ratio (STR) performed in Chapter 4:
linear_model <- lm(score ~ STR, data = CASchools)
linear_model
#>
#> Call:
#> lm(formula = score ~ STR, data = CASchools)
#>
#> Coefficients:
#> (Intercept)
STR
#>
698.93
-2.28

<!-- p.214 -->
CHAPTER 9. ASSESSING STUDIES BASED ON MULTIPLE REGRESSION
213
The estimated regression function was
\
TestScore = 698.9 −2.28 × STR.
The book discusses the example of a parent moving to a metropolitan area who plans to choose where
to live based on the quality of local schools: a school district’s average test score is an adequate measure
for the quality. However, the parent has information on the student-teacher ratio only such that test
scores need to be predicted. Although we have established that there is omitted variable bias in this
model due to omission of variables like student learning opportunities outside school, the share of
English learners and so on, linear_model may in fact be useful for the parent:
The parent need not care if the coefficient on STR has causal interpretation, she wants STR to explain
as much variation in test scores as possible. Therefore, despite the fact that linear_model cannot be
used to estimate the causal effect of a change in STR on test scores, it can be considered a reliable
predictor of test scores in general.
Thus, the threats to internal validity as summarized in Key Concept 9.7 are negligible for the parent.
This is, as instanced in the book, different for a superintendent who has been tasked to take measures
that increase test scores: she requires a more reliable model that does not suffer from the threats listed
in Key Concept 9.7.
Consult Chapter 9.3 of the book (Stock and Watson) for the corresponding discussion.
9.4
Example: Test Scores and Class Size
This section discusses internal and external validity of the results gained from analyzing the California
test score data using multiple regression models.
External Validity of the Study
External validity of the California test score analysis means that its results can be generalized. Whether
this is possible depends on the population and the setting. Following the book we conduct the same
analysis using data for fourth graders in 220 public school districts in Massachusetts in 1998. Like
CASchools, the data set MASchools is part of the AER package (Kleiber and Zeileis, 2008b). Use the
help function (?MASchools) to get information on the definitions of all the variables contained.
We start by loading the data set and proceed by computing some summary statistics.
# attach the 'MASchools' dataset
data("MASchools")
summary(MASchools)
#>
district
municipality
expreg
expspecial
#>
Length:220
Length:220
Min.
:2905
Min.
: 3832
#>
Class :character
Class :character
1st Qu.:4065
1st Qu.: 7442
#>
Mode
:character
Mode
:character
Median :4488
Median : 8354
#>
Mean
:4605
Mean
: 8901
#>
3rd Qu.:4972
3rd Qu.: 9722
#>
Max.
:8759
Max.
:53569
#>
#>
expbil
expocc
exptot
scratio
#>
Min.
:
0
Min.
:
0
Min.
:3465
Min.
: 2.300
#>
1st Qu.:
0
1st Qu.:
0
1st Qu.:4730
1st Qu.: 6.100
#>
Median :
0
Median :
0
Median :5155
Median : 7.800
#>
Mean
:
3037
Mean
: 1104
Mean
:5370
Mean
: 8.107
