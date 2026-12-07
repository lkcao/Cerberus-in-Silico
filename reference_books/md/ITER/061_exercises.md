# Assessing Studies Based on Multiple Regression > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 224-225. Cite as [ITER/061_exercises.md p.N].

<!-- p.224 -->
CHAPTER 9. ASSESSING STUDIES BASED ON MULTIPLE REGRESSION
223
Internal Validity of the Study
External validity of the study does not ensure their internal validity. Although the chosen model
specification improves upon a simple linear regression model, internal validity may still be violated due
to some of the threats listed in Key Concept 9.7. These threats are:
• omitted variable bias
• misspecification of functional form
• errors in variables
• sample selection issues
• simultaneous causality
• heteroskedasticity
• correlation of errors across observations
Consult the book for an in-depth discussion of these threats in view of both test score studies.
Summary
We have found that there is a small but statistically significant effect of the student-teacher ratio
on test scores. However, it remains unclear if we have indeed estimated the causal effect of interest
since — despite that our approach including control variables, taking into account nonlinearities in
the population regression function and statistical inference using robust standard errors — the results
might still be biased for example if there are omitted factors which we have not considered. Thus
internal validity of the study remains questionable. As we have concluded from comparison with the
analysis of the Massachusetts data set, this result may be externally valid.
The following chapters address techniques that can be remedies to all the threats to internal validity
listed in Key Concept 9.7 if multiple regression alone is insufficient. This includes regression using
panel data and approaches that employ instrumental variables.
9.5
Exercises
This interactive part of the book is only available in the HTML version.

<!-- p.225 -->
Chapter 10
Regression with Panel Data
Regression using panel data may mitigate omitted variable bias when there is no information on
variables that correlate with both the regressors of interest and the dependent variable and if these
variables are constant in the time dimension or across entities. When panel data is available, panel
regression methods can be used to improve upon multiple regression models. This is because multiple
regression models may produce results that lack internal validity in such a setting, as discussed in
Chapter 9.
This chapter covers the following topics:
• notation for panel data,
• fixed effects regression using time and/or entity fixed effects,
• computation of standard errors in fixed effects regression models.
Following the book, for applications we make use of the dataset Fatalities from the AER package
(Kleiber and Zeileis, 2008b) which is a panel dataset reporting annual state level observations on U.S.
traffic fatalities for the period 1982 through 1988. The applications analyze if there are effects of alcohol
taxes and drunk driving laws on road fatalities and, if present, how strong these effects are.
We introduce plm(), a convenient R function that enables us to estimate linear panel regression models
which comes with the package plm (Croissant et al., 2023). Usage of plm() is very similar as for
the function lm() which we have used throughout the previous chapters for estimation of simple and
multiple regression models.
The following packages and their dependencies are needed for reproduction of the code chunks presented
throughout this chapter on your computer:
• AER
• plm
• stargazer
Check whether the following code chunk runs without any errors.
library(AER)
library(plm)
library(stargazer)
224
