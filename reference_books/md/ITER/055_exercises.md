# Nonlinear Regression Functions > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 198-199. Cite as [ITER/055_exercises.md p.N].

<!-- p.198 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
197
only little information to be exploited when estimating the model. This means the estimated
function is less precise in the tails of the data set.
2. The above described behavior of the regression function, is a typical caveat when using cubic
functions since they generally show extreme behavior for extreme regressor values. Think of the
graph of f(x) = x3.
We thus find no clear evidence for a relation between class size and test scores on the percentage of
English learners in the district.
Summary
We are now able to answer the three questions posed at the beginning of this section.
1. In the linear models, the percentage of English learners has only little influence on the effect
on test scores from changing the student-teacher ratio. This result stays valid if we control for
economic background of the students. While the cubic specification (6) provides evidence that
the effect of the student-teacher ratio on test score depends on the share of English learners, the
strength of this effect is negligible.
2. When controlling for the students’ economic background we find evidence of nonlinearities in the
relationship between student-teacher ratio and test scores.
3. The linear specification (2) predicts that a reduction of the student-teacher ratio by two students
per teacher leads to an improvement in test scores of about −0.73 × (−2) = 1.46 points. Since the
model is linear, this effect is independent of the class size. Assume that the student-teacher ratio
is 20. For example, the nonlinear model (5) predicts that the reduction increases test scores by
64.33 · 18 + 182 · (−3.42) + 183 · (0.059) −(64.33 · 20 + 202 · (−3.42) + 203 · (0.059)) ≈3.3
points. If the ratio is 22, a reduction to 20 leads to a predicted improvement in test scores of
64.33 · 20 + 202 · (−3.42) + 203 · (0.059) −(64.33 · 22 + 222 · (−3.42) + 223 · (0.059)) ≈2.4
points. This suggests that the effect is stronger in smaller classes.
8.5
Exercises
This interactive part of the book is only available in the HTML version.

<!-- p.199 -->
Chapter 9
Assessing Studies Based on Multiple
Regression
The majority of Chapter 9 of the book is of a theoretical nature. Therefore this section briefly reviews
the concepts of internal and external validity in general and discusses examples of threats to internal
and external validity of multiple regression models. We discuss consequences of
• misspecification of the functional form of the regression function
• measurement errors
• missing data and sample selection
• simultaneous causality
as well as sources of inconsistency of OLS standard errors. We also review concerns regarding internal
validity and external validity in the context of forecasting using regression models.
The chapter closes with an application in R where we assess whether results found by multiple regression
using the CASchools data can be generalized to school districts of another federal state of the United
States.
For a more detailed treatment of these topics we encourage you to work through Chapter 9 of the book.
The following packages and their dependencies are needed for reproduction of the code chunks presented
throughout this chapter:
• AER
• mvtnorm
• stargazer
library(AER)
library(mvtnorm)
library(stargazer)
198
