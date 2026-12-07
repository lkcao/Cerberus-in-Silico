# Hypothesis Tests and Confidence Intervals in MR Models > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 160-161. Cite as [ITER/048_exercises.md p.N].

<!-- p.160 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
159
model.
7.7
Exercises
This interactive part of the book is only available in the HTML version.

<!-- p.161 -->
Chapter 8
Nonlinear Regression Functions
Until now we assumed the regression function to be linear, i.e., we have treated the slope parameter of
the regression function as a constant. This implies that the effect on Y of a one unit change in X does
not depend on the level of X. If, however, the effect of a change in X on Y does depend on the value
of X, we should use a nonlinear regression function.
Just like for the previous chapter, the packages AER (Kleiber and Zeileis, 2008b) and stargazer (Hlavac,
2022) are required for reproduction of the code presented in this chapter. Check whether the code
chunk below executes without any error messages.
library(AER)
library(stargazer)
8.1
A General Strategy for Modelling Nonlinear Regression
Functions
Let us have a look at an example where using a nonlinear regression function is better suited for
estimating the population relationship between the regressor, X, and the regressand, Y : the relationship
between the income of schooling districts and their test scores.
# prepare the data
library(AER)
data(CASchools)
CASchools$size <- CASchools$students/CASchools$teachers
CASchools$score <- (CASchools$read + CASchools$math) / 2
We start our analysis by computing the correlation between both variables.
cor(CASchools$income, CASchools$score)
#> [1] 0.7124308
Here, income and test scores are positively related: school districts with above average income tend to
achieve above average test scores. Does a linear regression function model the data adequately? Let us
plot the data and add a linear regression line.
# fit a simple linear model
linear_model<- lm(score ~ income, data = CASchools)
160
