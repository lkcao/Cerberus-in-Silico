# Regression Models with Multiple Regressors > Measures of Fit in Multiple Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 130-132. Cite as [ITER/037_measures_of_fit_in_multiple_regression.md p.N].

<!-- p.130 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
129
regression model, we call them the ordinary least squares estimators of β0, β1, . . . , βk. For the predicted
value of Yi given the regressors and the estimates ˆβ0, ˆβ1, . . . , ˆβk we have
ˆYi = ˆβ0 + ˆβ1X1i + · · · + ˆβkXki.
The difference between Yi and its predicted value ˆYi is called the OLS residual of observation i:
ˆu = Yi −ˆYi.
For further information regarding the theory behind multiple regression, see Chapter 18.1 of the book
which inter alia presents a derivation of the OLS estimator in the multiple regression model using
matrix notation.
Now let us jump back to the example of test scores and class sizes. The estimated model object is
mult.mod. As for simple regression models we can use summary() to obtain information on estimated
coefficients and model statistics.
summary(mult.mod)$coef
#>
Estimate Std. Error
t value
Pr(>|t|)
#> (Intercept) 686.0322445 7.41131160
92.565565 3.871327e-280
#> STR
-1.1012956 0.38027827
-2.896026
3.978059e-03
#> english
-0.6497768 0.03934254 -16.515882
1.657448e-47
So the estimated multiple regression model is
\
TestScore = 686.03 −1.10 × STR −0.65 × PctEL.
(6.6)
Unlike in the simple regression model where the data can be represented by points in the two-dimensional
coordinate system, we now have three dimensions. Hence observations can be represented by points
in three-dimensional space. Therefore (6.6) is now no longer a regression line but a regression plane.
This idea extends to higher dimensions when we further expand the number of regressors k. We then
say that the regression model can be represented by a hyperplane in the k + 1 dimensional space. It
is already hard to imagine such a space if k = 3 and we best stick with the general idea that, in the
multiple regression model, the dependent variable is explained by a linear combination of the regressors.
However, in the present case we are able to visualize the situation. The following figure is an interactive
3D visualization of the data and the estimated regression plane (6.6).
This interactive part of the book is only available in the HTML version.
We observe that the estimated regression plane fits the data reasonably well — at least with regard to
the shape and spatial position of the points. The color of the markers is an indicator for the absolute
deviation from the predicted regression plane. Observations that are colored more reddish lie close to
the regression plane while the color shifts to blue with growing distance. An anomaly that can be seen
from the plot is that there might be heteroskedasticity: we see that the dispersion of regression errors
made, i.e., the distance of observations to the regression plane tends to decrease as the share of English
learning students increases.
6.3
Measures of Fit in Multiple Regression
In multiple regression, common summary statistics are SER, R2 and the adjusted R2.
Taking the code from Section 6.2, simply use summary(mult.mod) to obtain the SER, R2 and adjusted-
R2. For multiple regression models the SER is computed as
SER = sˆu =
q
s2
ˆu,

<!-- p.131 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
130
where modify the denominator of the premultiplied factor in s2
ˆu in order to accommodate for additional
regressors. Thus,
s2
ˆu =
1
n −k −1 SSR
with k denoting the number of regressors excluding the intercept.
While summary() computes the R2 just as in the case of a single regressor, it is no reliable measure for
multiple regression models. This is due to R2 increasing whenever an additional regressor is added
to the model. Adding a regressor decreases the SSR — at least unless the respective estimated
coefficient is exactly zero, which practically never happens (see Chapter 6.4 of the book for a detailed
argument). The adjusted R2 takes this into consideration by “punishing” the addition of regressors
using a correction factor. So the adjusted R2, or simply ¯R2, is a modified version of R2. It is defined as
¯R2 = 1 −
n −1
n −k −1
SSR
TSS .
As you may have already suspected, summary() adjusts the formula for SER and it computes ¯R2 and
of course R2 by default, thereby leaving the decision of which measure to rely on to the user.
You can find both measures at the bottom of the output produced by calling summary(mult.mod).
summary(mult.mod)
#>
#> Call:
#> lm(formula = score ~ STR + english, data = CASchools)
#>
#> Residuals:
#>
Min
1Q
Median
3Q
Max
#> -48.845 -10.240
-0.308
9.815
43.461
#>
#> Coefficients:
#>
Estimate Std. Error t value Pr(>|t|)
#> (Intercept) 686.03224
7.41131
92.566
< 2e-16 ***
#> STR
-1.10130
0.38028
-2.896
0.00398 **
#> english
-0.64978
0.03934 -16.516
< 2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
#>
#> Residual standard error: 14.46 on 417 degrees of freedom
#> Multiple R-squared:
0.4264, Adjusted R-squared:
0.4237
#> F-statistic:
155 on 2 and 417 DF,
p-value: < 2.2e-16
We can also compute the measures by hand using the formulas above. Let us check that the results
coincide with the values provided by summary().
# define the components
n <- nrow(CASchools)
# number of observations (rows)
k <- 2
# number of regressors
y_mean <- mean(CASchools$score)
# mean of avg. test-scores
SSR <- sum(residuals(mult.mod)ˆ2)
# sum of squared residuals

<!-- p.132 -->
CHAPTER 6. REGRESSION MODELS WITH MULTIPLE REGRESSORS
131
TSS <- sum((CASchools$score - y_mean )ˆ2)
# total sum of squares
ESS <- sum((fitted(mult.mod) - y_mean)ˆ2)
# explained sum of squares
# compute the measures
SER <- sqrt(1/(n-k-1) * SSR)
# standard error of the regression
Rsq <- 1 - (SSR / TSS)
# Rˆ2
adj_Rsq <- 1 - (n-1)/(n-k-1) * SSR/TSS
# adj. Rˆ2
# print the measures to the console
c("SER" = SER, "R2" = Rsq, "Adj.R2" = adj_Rsq)
#>
SER
R2
Adj.R2
#> 14.4644831
0.4264315
0.4236805
Now, what can we say about the fit of our multiple regression model for test scores with the percentage
of English learners as an additional regressor? Does it improve on the simple model including only an
intercept and a measure of class size? The answer is yes: compare ¯R2 with that obtained for the simple
regression model mod.
Including PctEL as a regressor improves the ¯R2, which we deem to be more reliable in view of the
above discussion. Notice that the difference between R2 and ¯R2 is small since k = 2 and n is large. In
short, the fit of (6.6) improves vastly on the fit of the simple regression model with STR as the only
regressor. Comparing regression errors we find that the precision of the multiple regression model (6.6)
improves upon the simple model as adding PctEL lowers the SER from 18.6 to 14.5 units of test score.
As already mentioned, ¯R2 may be used to quantify how good a model fits the data. However, it is rarely
a good idea to maximize these measures by stuffing the model with regressors. You will not find any
serious study that does so. Instead, it is more useful to include regressors that improve the estimation
of the causal effect of interest which is not assessed well by R2. The issue of variable selection is covered
in Chapter 8.
6.4
OLS Assumptions in Multiple Regression
In the multiple regression model we extend the three least squares assumptions of the simple regression
model (see Chapter 4) and add a fourth assumption. These assumptions are presented in Key Concept
6.4. We will not go into the details of assumptions 1-3 since their ideas generalize easy to the case
of multiple regressors. We will focus on the fourth assumption. This assumption rules out perfect
correlation between regressors.
