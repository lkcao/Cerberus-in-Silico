# Regression with a Binary Dependent Variable > Binary Dependent Variables and the Linear Probability Model

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 248-252. Cite as [ITER/071_binary_dependent_variables_and_the_linear_probab.md p.N].

<!-- p.248 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
247
11.1
Binary Dependent Variables and the Linear Probability
Model
Key Concept 11.1
The Linear Probability Model
The linear regression model
Yi = β0 + β1 + X1i + β2X2i + · · · + βkXki + ui
with a binary dependent variable Yi is called the linear probability model.
In the linear
probability model we have
E(Y |X1, X2, . . . , Xk) = P(Y = 1|X1, X2, . . . , X3)
where
P(Y = 1|X1, X2, . . . , Xk) = β0 + β1 + X1 + β2X2 + · · · + βkXk.
Thus, βj can be interpreted as the change in the probability that Yi = 1, holding constant
the other k −1 regressors. Just as in common multiple regression, the βj can be estimated
using OLS and the robust standard error formulas can be used for hypothesis testing and
computation of confidence intervals.
In most linear probability models, R2 has no meaningful interpretation since the regression
line can never fit the data perfectly if the dependent variable is binary and the regressors are
continuous. This can be seen in the application below.
It is essential to use robust standard errors since the ui in a linear probability model are always
heteroskedastic.
Linear probability models are easily estimated in R using the function lm().
Mortgage Data
Following the book, we start by loading the data set HMDA which provides data that relate to mortgage
applications filed in Boston in the year of 1990.
# load `AER` package and attach the HMDA data
library(AER)
data(HMDA)
We continue by inspecting the first few observations and compute summary statistics afterwards.
# inspect the data
head(HMDA)
#>
deny pirat hirat
lvrat chist mhist phist unemp selfemp insurance condomin
#> 1
no 0.221 0.221 0.8000000
5
2
no
3.9
no
no
no
#> 2
no 0.265 0.265 0.9218750
2
2
no
3.2
no
no
no
#> 3
no 0.372 0.248 0.9203980
1
2
no
3.2
no
no
no
#> 4
no 0.320 0.250 0.8604651
1
2
no
4.3
no
no
no
#> 5
no 0.360 0.350 0.6000000
1
1
no
3.2
no
no
no
#> 6
no 0.240 0.170 0.5105263
1
1
no
3.9
no
no
no
#>
afam single hschool
#> 1
no
no
yes

<!-- p.249 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
248
#> 2
no
yes
yes
#> 3
no
no
yes
#> 4
no
no
yes
#> 5
no
no
yes
#> 6
no
no
yes
summary(HMDA)
#>
deny
pirat
hirat
lvrat
chist
#>
no :2095
Min.
:0.0000
Min.
:0.0000
Min.
:0.0200
1:1353
#>
yes: 285
1st Qu.:0.2800
1st Qu.:0.2140
1st Qu.:0.6527
2: 441
#>
Median :0.3300
Median :0.2600
Median :0.7795
3: 126
#>
Mean
:0.3308
Mean
:0.2553
Mean
:0.7378
4:
77
#>
3rd Qu.:0.3700
3rd Qu.:0.2988
3rd Qu.:0.8685
5: 182
#>
Max.
:3.0000
Max.
:3.0000
Max.
:1.9500
6: 201
#>
mhist
phist
unemp
selfemp
insurance
condomin
#>
1: 747
no :2205
Min.
: 1.800
no :2103
no :2332
no :1694
#>
2:1571
yes: 175
1st Qu.: 3.100
yes: 277
yes:
48
yes: 686
#>
3:
41
Median : 3.200
#>
4:
21
Mean
: 3.774
#>
3rd Qu.: 3.900
#>
Max.
:10.600
#>
afam
single
hschool
#>
no :2041
no :1444
no :
39
#>
yes: 339
yes: 936
yes:2341
#>
#>
#>
#>
The variable we are interested in modelling is deny, an indicator for whether an applicant’s mortgage
application has been accepted (deny = no) or denied (deny = yes). A regressor that ought to have
power in explaining whether a mortgage application has been denied is pirat, the size of the anticipated
total monthly loan payments relative to the the applicant’s income. It is straightforward to translate
this into the simple regression model
deny = β0 + β1 × P/I ratio + u.
(11.1)
We estimate this model just as any other linear regression model using lm(). Before we do so, the
variable deny must be converted to a numeric variable using as.numeric() as lm() does not accept
the dependent variable to be of class factor. Note that as.numeric(HMDA$deny) will turn deny =
no into deny = 1 and deny = yes into deny = 2, so using as.numeric(HMDA$deny)-1 we obtain the
values 0 and 1.
# convert 'deny' to numeric
HMDA$deny <- as.numeric(HMDA$deny) - 1
# estimate a simple linear probabilty model
denymod1 <- lm(deny ~ pirat, data = HMDA)
denymod1
#>
#> Call:
#> lm(formula = deny ~ pirat, data = HMDA)

<!-- p.250 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
249
#>
#> Coefficients:
#> (Intercept)
pirat
#>
-0.07991
0.60353
Next, we plot the data and the regression line to reproduce Figure 11.1 of the book.
# plot the data
plot(x = HMDA$pirat,
y = HMDA$deny,
main = "Scatterplot Mortgage Application Denial and
the Payment-to-Income Ratio",
xlab = "P/I ratio",
ylab = "Deny",
pch = 20,
ylim = c(-0.4, 1.4),
cex.main = 0.8)
# add horizontal dashed lines and text
abline(h = 1, lty = 2, col = "darkred")
abline(h = 0, lty = 2, col = "darkred")
text(2.5, 0.9, cex = 0.8, "Mortgage denied")
text(2.5, -0.1, cex= 0.8, "Mortgage approved")
# add the estimated regression line
abline(denymod1,
lwd = 1.8,
col = "steelblue")
0.0
0.5
1.0
1.5
2.0
2.5
3.0
0.0
0.5
1.0
Scatterplot Mortgage Application Denial and 
                                    the Payment−to−Income Ratio
P/I ratio
Deny
Mortgage denied
Mortgage approved
According to the estimated model, a payment-to-income ratio of 1 is associated with an expected
probability of mortgage application denial of roughly 50%. The model indicates that there is a positive
relation between the payment-to-income ratio and the probability of a denied mortgage application so
individuals with a high ratio of loan payments to income are more likely to be rejected.

<!-- p.251 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
250
We may use coeftest() to obtain robust standard errors for both coefficient estimates.
# print robust coefficient summary
coeftest(denymod1, vcov. = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept) -0.079910
0.031967 -2.4998
0.01249 *
#> pirat
0.603535
0.098483
6.1283 1.036e-09 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The estimated regression line is
[
deny = −0.080
(0.032) + 0.604
(0.098)P/I ratio.
(11.2)
The true coefficient on P/I ratio is statistically different from 0 at the 1% level. Its estimate can be
interpreted as follows: a 1 percentage point increase in P/I ratio leads to an increase in the probability
of a loan denial by 0.604 · 0.01 = 0.00604 ≈0.6%.
Following the book we augment the simple model (11.1) by an additional regressor black which equals
1 if the applicant is an African American and equals 0 otherwise. Such a specification is the baseline for
investigating if there is racial discrimination in the mortgage market: if being black has a significant
(positive) influence on the probability of a loan denial when we control for factors that allow for an
objective assessment of an applicant’s creditworthiness, this is an indicator for discrimination.
# rename the variable 'afam' for consistency
colnames(HMDA)[colnames(HMDA) == "afam"] <- "black"
# estimate the model
denymod2 <- lm(deny ~ pirat + black, data = HMDA)
coeftest(denymod2, vcov. = vcovHC)
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept) -0.090514
0.033430 -2.7076
0.006826 **
#> pirat
0.559195
0.103671
5.3939 7.575e-08 ***
#> blackyes
0.177428
0.025055
7.0815 1.871e-12 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The estimated regression function is
[
deny = −0.091
(0.029) + 0.559
(0.089)P/I ratio + 0.177
(0.025)black.
(11.3)
The coefficient on black is positive and significantly different from zero at the 0.01% level.
The
interpretation is that, holding the P/I ratio constant, being black increases the probability of a
mortgage application denial by about 17.7%. This finding is compatible with racial discrimination.
However, it might be distorted by omitted variable bias so discrimination could be a premature
conclusion.

<!-- p.252 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
251
11.2
Probit and Logit Regression
The linear probability model has a major flaw: it assumes the conditional probability function to be
linear. This does not restrict P(Y = 1|X1, . . . , Xk) to lie between 0 and 1. We can easily see this in
our reproduction of Figure 11.1 of the book: for P/I ratio ≥1.75, (11.2) predicts the probability of
a mortgage application denial to be bigger than 1. For applications with P/I ratio close to 0, the
predicted probability of denial is even negative so that the model has no meaningful interpretation here.
This circumstance calls for an approach that uses a nonlinear function to model the conditional
probability function of a binary dependent variable. Commonly used methods are Probit and Logit
regression.
Probit Regression
In Probit regression, the cumulative standard normal distribution function Φ(·) is used to model the
regression function when the dependent variable is binary, that is, we assume
E(Y |X) = P(Y = 1|X) = Φ(β0 + β1X).
(11.4)
β0 + β1X in (11.4) plays the role of a quantile z. Remember that
Φ(z) = P(Z ≤z) , Z ∼N(0, 1),
such that the Probit coefficient β1 in (11.4) is the change in z associated with a one unit change in X.
Although the effect on z of a change in X is linear, the link between z and the dependent variable Y is
nonlinear since Φ is a nonlinear function of X.
Since the dependent variable is a nonlinear function of the regressors, the coefficient on X has no simple
interpretation. According to Key Concept 8.1, the expected change in the probability that Y = 1 due
to a change in P/I ratio can be computed as follows:
1. Compute the predicted probability that Y = 1 for the original value of X.
2. Compute the predicted probability that Y = 1 for X + ∆X.
3. Compute the difference between both the predicted probabilities.
Of course, we can generalize (11.4) to Probit regression with multiple regressors to mitigate the risk of
facing omitted variable bias. Probit regression essentials are summarized in Key Concept 11.2.
