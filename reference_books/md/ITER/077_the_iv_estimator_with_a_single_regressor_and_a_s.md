# Instrumental Variables Regression > The IV Estimator with a Single Regressor and a Single Instrument

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 268-273. Cite as [ITER/077_the_iv_estimator_with_a_single_regressor_and_a_s.md p.N].

<!-- p.268 -->
Chapter 12
Instrumental Variables Regression
As discussed in Chapter 9, regression models may suffer from problems like omitted variables, measure-
ment errors and simultaneous causality. If so, the error term is correlated with the regressor of interest
and so that the corresponding coefficient is estimated inconsistently. So far we have assumed that we
can add the omitted variables to the regression to mitigate the risk of biased estimation of the causal
effect of interest. However, if omitted factors cannot be measured or are not available for other reasons,
multiple regression cannot solve the problem. The same issue arises if there is simultaneous causality.
When causality runs from X to Y and vice versa, there will be an estimation bias that cannot be
corrected for by multiple regression.
A general technique for obtaining a consistent estimator of the coefficient of interest is instrumental
variables (IV) regression. In this chapter we focus on the IV regression tool called two-stage least
squares (TSLS). The first sections briefly recap the general mechanics and assumptions of IV regression
and show how to perform TSLS estimation using R. Next, IV regression is used for estimating the
elasticity of the demand for cigarettes — a classical example where multiple regression fails to do the
job because of simultaneous causality.
Just like for the previous chapter, the packages AER (Kleiber and Zeileis, 2008b) and stargazer (Hlavac,
2022) are required for reproducing the code presented in this chapter. Check whether the code chunk
below executes without any error messages.
library(AER)
library(stargazer)
12.1
The IV Estimator with a Single Regressor and a Single
Instrument
Consider the simple regression model
Yi = β0 + β1Xi + ui ,
i = 1, . . . , n
(12.1)
where the error term ui is correlated with the regressor Xi (X is endogenous) such that OLS is
inconsistent for the true β1. In the most simple case, IV regression uses a single instrumental variable
Z to obtain a consistent estimator for β1.
Z must satisfy two conditions to be a valid instrument:
267

<!-- p.269 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
268
1. Instrument relevance condition:
X and its instrument Z must be correlated: ρZi,Xi̸ = 0.
2. Instrument exogeneity condition:
The instrument Z must not be correlated with the error term u: ρZi,ui = 0.
The Two-Stage Least Squares Estimator
As can be guessed from its name, TSLS proceeds in two stages. In the first stage, the variation in
the endogenous regressor X is decomposed into a problem-free component that is explained by the
instrument Z and a problematic component that is correlated with the error ui. The second stage uses
the problem-free component of the variation in X to estimate β1.
The first stage regression model is
Xi = π0 + π1Zi + νi,
where π0 + π1Zi is the component of Xi that is explained by Zi while νi is the component that cannot
be explained by Zi and exhibits correlation with ui.
Using the OLS estimates bπ0 and bπ1 we obtain predicted values b
Xi,
i = 1, . . . , n. If Z is a valid
instrument, the b
Xi are problem-free in the sense that b
X is exogenous in a regression of Y on b
X which is
done in the second stage regression. The second stage produces bβT SLS
0
and bβT SLS
1
, the TSLS estimates
of β0 and β1.
For the case of a single instrument one can show that the TSLS estimator of β1 is
bβT SLS
1
= sZY
sZX
=
1
n−1
Pn
i=1(Yi −Y )(Zi −Z)
1
n−1
Pn
i=1(Xi −X)(Zi −Z),
(12.2)
which is nothing but the ratio of the sample covariance between Z and Y to the sample covariance
between Z and X.
As shown in Appendix 12.3 of the book, (12.2) is a consistent estimator for β1 in (12.1) under the
assumption that Z is a valid instrument. Just as for every other OLS estimator we have considered
so far, the CLT implies that the distribution of bβT SLS
1
can be approximated by a normal distribution
if the sample size is large. This allows us to use t-statistics and confidence intervals which are also
computed by certain R functions. A more detailed argument on the large-sample distribution of the
TSLS estimator is sketched in Appendix 12.3 of the book.
Application to the Demand For Cigarettes
The relation between the demand for and the price of commodities is a simple yet widespread problem in
economics. Health economics is concerned with the study of how health-affecting behavior of individuals
is influenced by the health-care system and regulation policy. Probably the most prominent example in
public policy debates is smoking as it is related to many illnesses and negative externalities.
It is plausible that cigarette consumption can be reduced by taxing cigarettes more heavily. The
question is by how much taxes must be increased to reach a certain reduction in cigarette consumption.
Economists use elasticities to answer this kind of question. Since the price elasticity for the demand
of cigarettes is unknown, it must be estimated. As discussed in the box Who Invented Instrumental
Variables Regression presented in Chapter 12.1 of the book, an OLS regression of log quantity on log
price cannot be used to estimate the effect of interest since there is simultaneous causality between
demand and supply. Instead, IV regression can be used.

<!-- p.270 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
269
We use the data set CigarettesSW which comes with the package AER. It is a panel data set that
contains observations on cigarette consumption and several economic indicators for all 48 continental
federal states of the U.S. from 1985 to 1995. Following the book, we consider data for the cross section
of states in 1995 only.
We start by loading the package, attaching the data set and getting an overview.
# load the data set and get an overview
library(AER)
data("CigarettesSW")
summary(CigarettesSW)
#>
state
year
cpi
population
packs
#>
AL
: 2
1985:48
Min.
:1.076
Min.
:
478447
Min.
: 49.27
#>
AR
: 2
1995:48
1st Qu.:1.076
1st Qu.: 1622606
1st Qu.: 92.45
#>
AZ
: 2
Median :1.300
Median : 3697472
Median :110.16
#>
CA
: 2
Mean
:1.300
Mean
: 5168866
Mean
:109.18
#>
CO
: 2
3rd Qu.:1.524
3rd Qu.: 5901500
3rd Qu.:123.52
#>
CT
: 2
Max.
:1.524
Max.
:31493524
Max.
:197.99
#>
(Other):84
#>
income
tax
price
taxs
#>
Min.
:
6887097
Min.
:18.00
Min.
: 84.97
Min.
: 21.27
#>
1st Qu.: 25520384
1st Qu.:31.00
1st Qu.:102.71
1st Qu.: 34.77
#>
Median : 61661644
Median :37.00
Median :137.72
Median : 41.05
#>
Mean
: 99878736
Mean
:42.68
Mean
:143.45
Mean
: 48.33
#>
3rd Qu.:127313964
3rd Qu.:50.88
3rd Qu.:176.15
3rd Qu.: 59.48
#>
Max.
:771470144
Max.
:99.00
Max.
:240.85
Max.
:112.63
#>
Use ?CigarettesSW for a detailed description of the variables.
We are interested in estimating β1 in
log(Qcigarettes
i
) = β0 + β1 log(P cigarettes
i
) + ui,
(12.3)
where Qcigarettes
i
is the number of cigarette packs per capita sold and P cigarettes
i
is the after-tax average
real price per pack of cigarettes in state i.
The instrumental variable we are going to use for instrumenting the endogenous regressor log(P cigarettes
i
)
is SalesTax, the portion of taxes on cigarettes arising from the general sales tax. SalesTax is measured
in dollars per pack. The idea is that SalesTax is a relevant instrument as it is included in the after-tax
average price per pack. Also, it is plausible that SalesTax is exogenous since the sales tax does not
influence quantity sold directly but indirectly through the price.
We perform some transformations in order to obtain deflated cross section data for the year 1995.
We also compute the sample correlation between the sales tax and price per pack. The sample correlation
is a consistent estimator of the population correlation. The estimate of approximately 0.614 indicates
that SalesTax and P cigarettes
i
exhibit positive correlation which meets our expectations: higher sales
taxes lead to higher prices. However, a correlation analysis like this is not sufficient for checking whether
the instrument is relevant. We will later come back to the issue of checking whether an instrument is
relevant and exogenous.
# compute real per capita prices
CigarettesSW$rprice <- with(CigarettesSW, price / cpi)

<!-- p.271 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
270
#
compute the sales tax
CigarettesSW$salestax <- with(CigarettesSW, (taxs - tax) / cpi)
# check the correlation between sales tax and price
cor(CigarettesSW$salestax, CigarettesSW$price)
#> [1] 0.6141228
# generate a subset for the year 1995
c1995 <- subset(CigarettesSW, year == "1995")
The first stage regression is
log(P cigarettes
i
) = π0 + π1SalesTaxi + νi.
We estimate this model in R using lm(). In the second stage we run a regression of log(Qcigarettes
i
) on
\
log(P cigarettes
i
) to obtain bβT SLS
0
and bβT SLS
1
.
# perform the first stage regression
cig_s1 <- lm(log(rprice) ~ salestax, data = c1995)
coeftest(cig_s1, vcov = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error
t value
Pr(>|t|)
#> (Intercept) 4.6165463
0.0289177 159.6444 < 2.2e-16 ***
#> salestax
0.0307289
0.0048354
6.3549 8.489e-08 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The first stage regression is
\
log(P cigarettes
i
) = 4.62
(0.03) + 0.031
(0.005)SalesTaxi,
which predicts the relation between sales tax price per cigarettes to be positive. How much of the
observed variation in log(P cigarettes) is explained by the instrument SalesTax? This can be answered
by looking at the regression’s R2 which states that about 47% of the variation in after tax prices is
explained by the variation of the sales tax across states.
# inspect the Rˆ2 of the first stage regression
summary(cig_s1)$r.squared
#> [1] 0.4709961
We next store
\
log(P cigarettes
i
), the fitted values obtained by the first stage regression cig_s1, in the
variable lcigp_pred.
# store the predicted values
lcigp_pred <- cig_s1$fitted.values
Next, we run the second stage regression which gives us the TSLS estimates we seek.
# run the stage 2 regression
cig_s2 <- lm(log(c1995$packs) ~ lcigp_pred)
coeftest(cig_s2, vcov = vcovHC)

<!-- p.272 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
271
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept)
9.71988
1.70304
5.7074 7.932e-07 ***
#> lcigp_pred
-1.08359
0.35563 -3.0469
0.003822 **
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
Thus estimating the model (12.3) using TSLS yields
\
log(Qcigarettes
i
) = 9.72
(1.70) −1.08
(0.36) log(P cigarettes
i
),
(12.4)
where we write log(P cigarettes
i
) instead of
\
log(P cigarettes
i
) for consistency with the book.
The function ivreg() from the package AER carries out TSLS procedure automatically. It is used
similarly as lm(). Instruments can be added to the usual specification of the regression formula using a
vertical bar separating the model equation from the instruments. Thus, for the regression at hand the
correct formula is log(packs) ~ log(rprice) | salestax.
# perform TSLS using 'ivreg()'
cig_ivreg <- ivreg(log(packs) ~ log(rprice) | salestax, data = c1995)
coeftest(cig_ivreg, vcov = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept)
9.71988
1.52832
6.3598 8.346e-08 ***
#> log(rprice) -1.08359
0.31892 -3.3977
0.001411 **
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
We find that the coefficient estimates coincide for both approaches.
Two notes on the computation of TSLS standard errors
1. We have demonstrated that running the individual regressions for each stage of TSLS using lm()
leads to the same coefficient estimates as when using ivreg(). However, the standard errors
reported for the second-stage regression (e.g.,coeftest() or summary()) are invalid because
they do not account for the use of predictions from the first-stage regression as regressors in the
second-stage regression. Fortunately, ivreg() performs the necessary adjustment automatically.
This is another advantage over manual step-by-step estimation which we have done above for
demonstrating the mechanics of the procedure.
2. Just like in multiple regression it is important to compute heteroskedasticity-robust standard
errors as we have done above using vcovHC().
The TSLS estimate for β1 in (12.4) suggests that an increase in cigarette prices by one percent reduces
cigarette consumption by roughly 1.08 percentage points, which is fairly elastic. However, we should
keep in mind that this estimate might not be trustworthy even though we used IV estimation: there
still might be a bias due to omitted variables. Thus a multiple IV regression approach is needed.

<!-- p.273 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
272
12.2
The General IV Regression Model
The simple IV regression model is easily extended to a multiple regression model which we refer to
as the general IV regression model. In this model we distinguish between four types of variables: the
dependent variable, included exogenous variables, included endogenous variables and instrumental
variables. Key Concept 12.1 summarizes the model and the common terminology. See Chapter 12.2 of
the book for a more comprehensive discussion of the individual components of the general model.
Key Concept 12.1
The General Instrumental Variables Regression Model and Terminology
Yi = β0 + β1X1i + · · · + βkXki + βk+1W1i + · · · + βk+rWri + ui,
(12.5)
with i = 1, . . . , n is the general instrumental variables regression model where
• Yi is the dependent variable,
• β0, . . . , βk+r are 1 + k + r unknown regression coefficients,
• X1i, . . . , Xki are k endogenous regressors ,
• W1i, . . . , Wri are r exogenous regressors which are uncorrelated with ui,
• ui is the error term,
• Z1i, . . . , Zmi are m instrumental variables.
The coefficients are overidentified if m > k. If m < k, the coefficients are underidentified and
when m = k they are exactly identified. For estimation of the IV regression model we require
exact identification or overidentification.
While the computation of both stages of TSLS individually in the context of a simple regression
model with a single endogenous regressor (12.1) is not a big deal, Key Concept 12.2 clarifies why
employing TSLS functions such as ivreg() becomes more advantageous when dealing with a larger set
of potentially endogenous regressors and instruments.
Estimating regression models with TSLS using multiple instruments by means of ivreg() is straight-
forward. There are, however, some subtleties in correctly specifying the regression formula.
Assume that you want to estimate the model
Yi = β0 + β1X1i + β2X2i + W1i + ui,
where X1i and X2i are endogenous regressors that shall be instrumented by Z1i, Z2i and Z3i and W1i
is an exogenous regressor. The corresponding data is available in a data.frame with column names
y, x1, x2, w1, z1, z2 and z3. It might be tempting to specify the argument formula in your call of
ivreg() as y ~ x1 + x2 + w1 | z1 + z2 + z3 which is wrong. As explained in the documentation
of ivreg() (see ?ivreg), it is necessary to list all exogenous variables as instruments too, that is
joining them by +’s on the right of the vertical bar: y ~ x1 + x2 + w1 | w1 + z1 + z2 + z3 where
w1 is “instrumenting itself”.
If there is a large number of exogenous variables it may be convenient to provide an update formula with
a . (this includes all variables except for the dependent variable) right after the | and to exclude all
endogenous variables using a -. For example, if there is one exogenous regressor w1 and one endogenous
regressor x1 with instrument z1, the appropriate formula would be y ~ w1 + x1 | w1 + z1 which is
equivalent to y ~ w1 + x1 | .
- x1 + z1.
