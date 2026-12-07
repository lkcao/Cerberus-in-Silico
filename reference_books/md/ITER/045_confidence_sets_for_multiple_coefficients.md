# Hypothesis Tests and Confidence Intervals in MR Models > Confidence Sets for Multiple Coefficients

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 150-152. Cite as [ITER/045_confidence_sets_for_multiple_coefficients.md p.N].

<!-- p.150 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
149
linearHypothesis(model, c("STR=0", "english=0", "expenditure=0"))
#> Linear hypothesis test
#>
#> Hypothesis:
#> STR = 0
#> english = 0
#> expenditure = 0
#>
#> Model 1: restricted model
#> Model 2: score ~ STR + english + expenditure
#>
#>
Res.Df
RSS Df Sum of Sq
F
Pr(>F)
#> 1
419 152110
#> 2
416
85700
3
66410 107.45 < 2.2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
# Access the overall F-statistic from the model's summary
summary(model)$fstatistic
#>
value
numdf
dendf
#> 107.4547
3.0000 416.0000
The entry value is the overall F-statistics and it equals the result of linearHypothesis(). The F-test
rejects the null hypothesis that the model has no power in explaining test scores. It is important to
know that the F-statistic reported by summary is not robust to heteroskedasticity.
7.4
Confidence Sets for Multiple Coefficients
Based on the F-statistic that we have previously encountered, we can specify confidence sets. Confidence
sets are analogous to confidence intervals for single coefficients. As such, confidence sets consist of
combinations of coefficients that contain the true combination of coefficients in, say, 95% of all cases if
we could repeatedly draw random samples, just like in the univariate case. Put differently, a confidence
set is the set of all coefficient combinations for which we cannot reject the corresponding joint null
hypothesis tested using an F-test.
The confidence set for two coefficients is an ellipse which is centered around the point defined by both
coefficient estimates. Again, there is a very convenient way to plot the confidence set for two coefficients
of model objects, namely the function confidenceEllipse() from the car package.
We now plot the 95% confidence ellipse for the coefficients on STR and expenditure from the regression
conducted above. By specifying the additional argument fill, the confidence set is colored.
# draw the 95% confidence set for coefficients on STR and expenditure
confidenceEllipse(model,
fill = T,
lwd = 0,
which.coef = c("STR", "expenditure"),
main = "95% Confidence Set",
ylab="Coefficients of Expenditure",
xlab="Coefficients of STR")

<!-- p.151 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
150
−1.5
−1.0
−0.5
0.0
0.5
1
2
3
4
5
6
7
95% Confidence Set
Coefficients of STR
Coefficients of Expenditure
We see that the ellipse is centered around (−0.29, 3.87), the pair of coefficients estimates on STR
and expenditure. What is more, (0, 0) is not element of the 95% confidence set so that we can reject
H0 : β1 = 0, β3 = 0.
By default, confidenceEllipse() uses homoskedasticity-only standard errors. The following code
chunk shows how to compute a robust confidence ellipse and how to overlay it with the previous plot.
# draw the robust 95% confidence set for coefficients on STR and expenditure
confidenceEllipse(model,
fill = T,
lwd = 0,
which.coef = c("STR", "expenditure"),
main = "95% Confidence Sets",
vcov. = vcovHC(model, type = "HC1"),
col = "red",
ylab="Coefficients of Expenditure",
xlab="Coefficients of STR")
# draw the 95% confidence set for coefficients on STR and expenditure
confidenceEllipse(model,
fill = T,
lwd = 0,
which.coef = c("STR", "expenditure"),
add = T)

<!-- p.152 -->
CHAPTER 7. HYPOTHESIS TESTS AND CONFIDENCE INTERVALS IN MR MODELS
151
−1.5
−1.0
−0.5
0.0
0.5
0
2
4
6
8
95% Confidence Sets
Coefficients of STR
Coefficients of Expenditure
As the robust standard errors are slightly larger than those valid under homoskedasticity only in this
case, the robust confidence set is slightly larger. This is analogous to the confidence intervals for the
individual coefficients.
7.5
Model Specification for Multiple Regression
Choosing a regression specification, i.e., selecting the variables to be included in a regression model, is
a difficult task. However, there are some guidelines on how to proceed. The goal is clear: obtaining an
unbiased and precise estimate of the causal effect of interest. As a starting point, think about omitted
variables, that is, to avoid possible bias by using suitable control variables. Omitted variables bias in
the context of multiple regression is explained in Key Concept 7.3. A second step could be to compare
different specifications by measures of fit. However, as we shall see one should not rely solely on ¯R2.
Key Concept 7.3
Omitted Variable Bias in Multiple Regression
Omitted variable bias is the bias in the OLS estimator that arises when regressors correlate
with an omitted variable. For omitted variable bias to arise, two things must be true:
1. At least one of the included regressors must be correlated with the omitted variable.
2. The omitted variable must be a determinant of the dependent variable, Y .
We will now discuss an example where we may encounter potential omitted variable bias in a multiple
regression model:
Consider again the estimated regression equation
\
TestScore = 686.0
(8.7) −1.10
(0.43) × STR −0.650
(0.031) × english.
We are interested in estimating the causal effect of class size on test score. There might be a bias
due to omitting “outside learning opportunities” from our regression since such a measure could be
