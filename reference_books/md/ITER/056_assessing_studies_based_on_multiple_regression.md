# Assessing Studies Based on Multiple Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 199-200. Cite as [ITER/056_assessing_studies_based_on_multiple_regression.md p.N].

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

<!-- p.200 -->
CHAPTER 9. ASSESSING STUDIES BASED ON MULTIPLE REGRESSION
199
9.1
Internal and External Validity
Key Concept 9.1
Internal and External Validity
A statistical analysis has internal validity if the statistical inference made about causal effects
are valid for the considered population.
An analysis is said to have external validity if inferences and conclusion are valid for the studies’
population and can be generalized to other populations and settings.
Threats to Internal Validity
There are two conditions for internal validity to exist:
I. The estimator of the causal effect, which is measured by the coefficient(s) of interest, should be
unbiased and consistent.
II. Statistical inference is valid, that is, hypothesis tests should have the desired size and confidence
intervals should have the desired coverage probability.
In multiple regression, we estimate the model coefficients using OLS. Thus for condition I to be fulfilled
we need the OLS estimator to be unbiased and consistent. For the second condition to be valid, the
standard errors must be valid such that hypothesis testing and computation of confidence intervals
yield results that are trustworthy. Remember that a sufficient condition for conditions 1. and 2. to be
fulfilled is that the assumptions of Key Concept 6.4 hold.
Threats to External Validity
External validity might be invalid
• if there are differences between the population studied and the population of interest.
• if there are differences in the settings of the considered populations, e.g., the legal framework or
the time of the investigation.
9.2
Threats to Internal Validity of Multiple Regression Analy-
sis
This section treats five sources that cause the OLS estimator in (multiple) regression models to be
biased and inconsistent for the causal effect of interest and discusses possible remedies. All five sources
imply a violation of the first least squares assumption presented in Key Concept 6.4.
This sections treats:
• omitted variable bias,
• misspecification of the functional form,
• measurement errors,
• missing data and sample selection,
• simultaneous causality bias.
Beside these threats for consistency of the estimator, we also briefly discuss causes of inconsistent
estimation of OLS standard errors.
