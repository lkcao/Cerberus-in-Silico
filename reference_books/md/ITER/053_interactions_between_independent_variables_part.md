# Nonlinear Regression Functions > Interactions between Independent Variables (part 2/2)

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 185-191. Cite as [ITER/053_interactions_between_independent_variables_part.md p.N].

<!-- p.185 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
184
summary(CASchools$english)
#>
Min. 1st Qu.
Median
Mean 3rd Qu.
Max.
#>
0.000
1.941
8.778
15.768
22.970
85.540
According to (8.2), if PctEL is at its median value of 8.78, the slope of the regression function relating
test scores and the student teacher ratio is predicted to be −1.12 + 0.0012 × 8.78 = −1.11. This means
that increasing the student-teacher ratio by one unit is expected to deteriorate test scores by 1.11
points. For the 75% quantile, the estimated change on TestScore of a one-unit increase in STR is
estimated by −1.12 + 0.0012 × 23.0 = −1.09 so the slope is somewhat lower. The interpretation is that
for a school district with a share of 23% English learners, a reduction of the student-teacher ratio by
one unit is expected to increase test scores by only 1.09 points.
However, the output of coeftest() indicates that the difference of the effect for the median and
the 75% quantile is not statistically significant. H0 : β3 = 0 cannot be rejected at the 5% level of
significance (the p-value is 0.95).
Example: The Demand for Economic Journals
In this section we replicate the empirical example The Demand for Economic Journals presented on
pages 336 - 337 of the book. The central question is: how elastic is the demand by libraries for economic
journals? The idea here is to analyze the relationship between the number of subscriptions to a journal
at U.S. libraries and the journal’s subscription price. The study uses the data set Journals which
is provided with the AER package and contains observations for 180 economic journals for the year
2000. You can use the help function (?Journals) to get more information on the data after loading
the package.
# load package and the data set
library(AER)
data("Journals")
We measure the price as “price per citation” and compute journal age and the number of characters
manually. For consistency with the book we also rename the variables.
# define and rename variables
Journals$PricePerCitation <- Journals$price/Journals$citations
Journals$Age <- 2000 - Journals$foundingyear
Journals$Characters <- Journals$charpp * Journals$pages/10ˆ6
Journals$Subscriptions <- Journals$subs
The range of “price per citation” is quite large:
# compute summary statistics for price per citation
summary(Journals$PricePerCitation)
#>
Min.
1st Qu.
Median
Mean
3rd Qu.
Max.
#>
0.005223
0.464495
1.320513
2.548455
3.440171 24.459459
The lowest price observed is a mere 0.5¢ per citation while the highest price is more than 20¢ per
citation.
We now estimate four different model specifications. All models are log-log models. This is useful
because it allows us to directly interpret the coefficients as elasticities, see Key Concept 8.2. (I) is a
linear model. To alleviate a possible omitted variable bias, (II) augments (I) by the covariates ln(Age)
and ln(Characters). The largest model (III) attempts to capture nonlinearities in the relationship of
ln(Subscriptions) and ln(PricePerCitation) using a cubic regression function of ln(PricePerCitation)
and also adds the interaction term (PricePerCitation × Age) while specification (IV ) does not include

<!-- p.186 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
185
the cubic term.
(I)
ln(Subscriptionsi) = β0 + β1 ln(PricePerCitationi) + ui.
(II)
ln(Subscriptionsi) = β0 + β1 ln(PricePerCitationi) + β4 ln(Agei) + β6 ln(Charactersi) + ui.
(III)
ln(Subscriptionsi) = β0 + β1 ln(PricePerCitationi) + β2 ln(PricePerCitationi)2
+ β3 ln(PricePerCitationi)3 + β4 ln(Agei)
+ β5[ln(Agei) × ln(PricePerCitationi)] + β6 ln(Charactersi) + ui.
(IV )
ln(Subscriptionsi) = β0 + β1 ln(PricePerCitationi) + β4 ln(Agei)
+ β5[ln(Agei) × ln(PricePerCitationi)] + β6 ln(Charactersi) + ui.
# Estimate models (I) - (IV)
J_mod1 <- lm(log(Subscriptions) ~ log(PricePerCitation),
data = Journals)
J_mod2 <- lm(log(Subscriptions) ~ log(PricePerCitation)
+ log(Age) + log(Characters),
data = Journals)
J_mod3 <- lm(log(Subscriptions) ~
log(PricePerCitation) + I(log(PricePerCitation)ˆ2)
+ I(log(PricePerCitation)ˆ3) + log(Age)
+ log(Age):log(PricePerCitation) + log(Characters),
data = Journals)
J_mod4 <- lm(log(Subscriptions) ~
log(PricePerCitation) + log(Age)
+ log(Age):log(PricePerCitation) +
log(Characters),
data = Journals)
Using summary(), we obtain the following estimated models:

<!-- p.187 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
186
(I)
\
ln(Subscriptionsi) = 4.77 −0.53 ln(PricePerCitationi)
(II)
\
ln(Subscriptionsi) = 3.21 −0.41 ln(PricePerCitationi) + 0.42 ln(Agei) + 0.21 ln(Charactersi)
(III)
\
ln(Subscriptionsi) = 3.41 −0.96 ln(PricePerCitationi) + 0.02 ln(PricePerCitationi)2
+ 0.004 ln(PricePerCitationi)3 + 0.37 ln(Agei)
+ 0.16 [ln(Agei) × ln(PricePerCitationi)]
+ 0.23 ln(Charactersi)
(IV )
\
ln(Subscriptionsi) = 3.43 −0.90 ln(PricePerCitationi) + 0.37 ln(Agei)
+ 0.14 [ln(Agei) × ln(PricePerCitationi)] + 0.23 ln(Charactersi)
We use an F-Test to test if the transformations of ln(PricePerCitation) in Model (III) are statistically
significant.
# F-Test for significance of cubic terms
linearHypothesis(J_mod3,
c("I(log(PricePerCitation)ˆ2)=0", "I(log(PricePerCitation)ˆ3)=0"),
vcov. = vcovHC, type = "HC1")
#> Linear hypothesis test
#>
#> Hypothesis:
#> I(log(PricePerCitation)ˆ2) = 0
#> I(log(PricePerCitation)ˆ3) = 0
#>
#> Model 1: restricted model
#> Model 2: log(Subscriptions) ~ log(PricePerCitation) + I(log(PricePerCitation)ˆ2) +
#>
I(log(PricePerCitation)ˆ3) + log(Age) + log(Age):log(PricePerCitation) +
#>
log(Characters)
#>
#> Note: Coefficient covariance matrix supplied.
#>
#>
Res.Df Df
F Pr(>F)
#> 1
175
#> 2
173
2 0.1943 0.8236
Clearly, we cannot reject the null hypothesis H0 : β3 = β4 = 0 in model (III).
We now demonstrate how the function stargazer() can be used to generate a tabular representation
of all four models.
# load the stargazer package
library(stargazer)
# gather robust standard errors in a list
rob_se <- list(sqrt(diag(vcovHC(J_mod1, type = "HC1"))),
sqrt(diag(vcovHC(J_mod2, type = "HC1"))),
sqrt(diag(vcovHC(J_mod3, type = "HC1"))),

<!-- p.188 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
187
sqrt(diag(vcovHC(J_mod4, type = "HC1"))))
# generate a Latex table using stargazer
stargazer(J_mod1, J_mod2, J_mod3, J_mod4,
se = rob_se,
digits = 3,
column.labels = c("(I)", "(II)", "(III)", "(IV)"))
The subsequent code chunk reproduces Figure 8.9 of the book.
# divide plotting area
m <- rbind(c(1, 2), c(3, 0))
graphics::layout(m)
# scatterplot
plot(Journals$PricePerCitation,
Journals$Subscriptions,
pch = 20,
col = "steelblue",
ylab = "Subscriptions",
xlab = "Price per citation",
main = "(a)")
# log-log scatterplot and estimated regression line (I)
plot(log(Journals$PricePerCitation),
log(Journals$Subscriptions),
pch = 20,
col = "steelblue",
ylab = "ln(Subscriptions)",
xlab = "ln(Price per citation)",
main = "(b)")
abline(J_mod1,
lwd = 1.5)
# log-log scatterplot and regression lines (IV) for Age = 5 and Age = 80
plot(log(Journals$PricePerCitation),
log(Journals$Subscriptions),
pch = 20,
col = "steelblue",
ylab = "ln(Subscriptions)",
xlab = "ln(Price per citation)",
main = "(c)")
JM4C <-J_mod4$coefficients
# Age = 80
abline(coef = c(JM4C[1] + JM4C[3] * log(80),
JM4C[2] + JM4C[5] * log(80)),
col = "darkred",
lwd = 1.5)

<!-- p.189 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
188
Table 8.1:
Nonlinear Regression Models of Journal Subscribtions
Dependent Variable: Logarithm of Subscriptions
log(Subscriptions)
(I)
(II)
(III)
(IV)
log(PricePerCitation)
−0.533∗∗∗
−0.408∗∗∗
−0.961∗∗∗
−0.899∗∗∗
(0.034)
(0.044)
(0.160)
(0.145)
I(log(PricePerCitation)ˆ2)
0.017
(0.025)
I(log(PricePerCitation)ˆ3)
0.004
(0.006)
log(Age)
0.424∗∗∗
0.373∗∗∗
0.374∗∗∗
(0.119)
(0.118)
(0.118)
log(Characters)
0.206∗∗
0.235∗∗
0.229∗∗
(0.098)
(0.098)
(0.096)
log(PricePerCitation):log(Age)
0.156∗∗∗
0.141∗∗∗
(0.052)
(0.040)
Constant
4.766∗∗∗
3.207∗∗∗
3.408∗∗∗
3.434∗∗∗
(0.055)
(0.380)
(0.374)
(0.367)
Observations
180
180
180
180
R2
0.557
0.613
0.635
0.634
Adjusted R2
0.555
0.607
0.622
0.626
Residual Std. Error
0.750 (df = 178)
0.705 (df = 176)
0.691 (df = 173)
0.688 (df = 175)
F Statistic
224.037∗∗∗(df = 1; 178)
93.009∗∗∗(df = 3; 176)
50.149∗∗∗(df = 6; 173)
75.749∗∗∗(df = 4; 175)
Note:
∗p<0.1; ∗∗p<0.05; ∗∗∗p<0.01

<!-- p.190 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
189
# Age = 5
abline(coef = c(JM4C[1] + JM4C[3] * log(5),
JM4C[2] + JM4C[5] * log(5)),
col = "darkgreen",
lwd = 1.5)
0
5
10
15
20
25
0
200
400
600
800
1000
(a)
Price per citation
Subscriptions
−4
−2
0
2
1
2
3
4
5
6
7
(b)
ln(Price per citation)
ln(Subscriptions)
−4
−2
0
2
1
2
3
4
5
6
7
(c)
ln(Price per citation)
ln(Subscriptions)
As can be seen from plots (a) and (b), the relation between subscriptions and the citation price is
adverse and nonlinear. Log-transforming both variables makes it approximately linear. Plot (c) shows
that the price elasticity of journal subscriptions depends on the journal’s age: the red line shows the
estimated relationship for Age = 80 while the green line represents the prediction from model (IV ) for
Age = 5.
Which conclusion can be drawn?
1. We conclude that the demand for journals is more elastic for young journals than for old journals.
2. For model (III) we cannot reject the null hypothesis that the coefficients on ln(PricePerCitation)2
and ln(PricePerCitation)3 are both zero using an F-test. This is evidence compatible with a
linear relation between log-subscriptions and log-price.
3. Demand is greater for Journals with more characters, holding price and age constant.
Altogether our estimates suggest that the demand is very inelastic, i.e., the libraries’ demand for
economic journals is quite insensitive to the price: using model (IV ), even for a young journal (Age = 5)
we estimate the price elasticity to be −0.899 + 0.374 × ln(5) + 0.141 × [ln(1) × ln(5)] ≈−0.3 so a one
percent increase in price is predicted to reduce the demand by only 0.3 percent.
This finding comes at no surprise since providing the most recent publications is a necessity for libraries.

<!-- p.191 -->
CHAPTER 8. NONLINEAR REGRESSION FUNCTIONS
190
8.4
Nonlinear Effects on Test Scores of the Student-Teacher
Ratio
In this section we will discuss three specific questions about the relationship between test scores and
the student-teacher ratio:
1. Does the effect on test scores of decreasing the student-teacher ratio depend on the fraction of
English learners when we control for economic idiosyncrasies of the different districts?
2. Does this effect depend on the student-teacher ratio?
3. How strong is the effect of decreasing the student-teacher ratio (by two students per teacher) if
we take into account economic characteristics and nonlinearities?
To answer these questions we consider a total of seven models, some of which are nonlinear regression
specifications of the types that have been discussed before. As measures for the students’ economic
backgrounds, we additionally consider the regressors lunch and ln(income). We use the logarithm of
income because the analysis in Chapter 8.2 showed that the nonlinear relationship between income
and TestScores is approximately logarithmic. We do not include expenditure per pupil (expenditure)
because doing so would imply that expenditure varies with the student-teacher ratio (see Chapter 7.2
of the book for a detailed argument).
Nonlinear Regression Models of Test Scores
The considered model specifications are:
TestScorei =β0 + β1sizei + β4englishi + β9lunchi + ui.
(8.3)
(8.4)
TestScorei =β0 + β1sizei + β4englishi + β9lunchi + β10 ln(incomei) + ui.
(8.5)
(8.6)
TestScorei =β0 + β1sizei + β5HiELi + β6(HiELi × sizei) + ui.
(8.7)
(8.8)
TestScorei =β0 + β1sizei + β5HiELi + β6(HiELi × sizei) + β9lunchi + β10 ln(incomei) + ui. (8.9)
(8.10)
TestScorei =β0 + β1sizei + β2size2
i + β5HiELi + β9lunchi + β10 ln(incomei) + ui.
(8.11)
(8.12)
TestScorei =β0 + β1sizei + β2size2
i + β3size3
i + β5HiELi + β6(HiEL × size)
(8.13)
+ β7(HiELi × size2
i ) + β8(HiELi × size3
i ) + β9lunchi + β10 ln(incomei) + ui.
(8.14)
(8.15)
TestScorei =β0 + β1sizei + β2size2
i + β3size3
i + β4english + β9lunchi + β10 ln(incomei) + ui.
(8.16)
# estimate all models
TS_mod1 <- lm(score ~ size + english + lunch, data = CASchools)
TS_mod2 <- lm(score ~ size + english + lunch + log(income), data = CASchools)
TS_mod3 <- lm(score ~ size + HiEL + HiEL:size, data = CASchools)
