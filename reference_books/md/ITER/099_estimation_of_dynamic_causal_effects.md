# Estimation of Dynamic Causal Effects

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 360-360. Cite as [ITER/099_estimation_of_dynamic_causal_effects.md p.N].

<!-- p.360 -->
Chapter 15
Estimation of Dynamic Causal
Effects
It sometimes is of interest to know the size of current and future reaction of Y to a change in X. This
is called the dynamic causal effect on Y of a change in X. In this Chapter we discuss how to estimate
dynamic causal effects in R applications, where we investigate the dynamic effect of cold weather in
Florida on the price of orange juice concentrate.
The discussion covers:
• estimation of distributed lag models,
• heteroskedasticity- and autocorrelation-consistent (HAC) standard errors,
• generalized least squares (GLS) estimation of ADL models.
To reproduce code examples, install the R packages listed below beforehand and make sure that the
subsequent code chunk executes without any errors.
• AER (Kleiber and Zeileis, 2008b),
• dynlm (Zeileis, 2019),
• nlme (Pinheiro et al., 2023),
• orcutt (Stefano et al., 2018),
• quantmod (Ryan and Ulrich, 2023),
• stargazer (Hlavac, 2022).
library(AER)
library(quantmod)
library(dynlm)
library(orcutt)
library(nlme)
library(stargazer)
15.1
The Orange Juice Data
The largest cultivation region for oranges in the U.S. is located in Florida which usually has ideal
climate for the fruit growth. It thus is the source of almost all frozen juice concentrate produced in
the country. However, from time to time and depending on their severeness, cold snaps cause a loss of
harvests such that the supply of oranges decreases and consequently the price of frozen juice concentrate
rises. The timing of the price increases is complicated: a cut in today’s supply of concentrate influences
359
