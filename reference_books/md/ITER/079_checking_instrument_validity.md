# Instrumental Variables Regression > Checking Instrument Validity

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 276-278. Cite as [ITER/079_checking_instrument_validity.md p.N].

<!-- p.276 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
275
\
log(Qcigarettes
i
) = 9.42
(1.26) −1.14
(0.37) log(P cigarettes
i
) + 0.21
(0.31) log(incomei).
(12.7)
Following the book we add the cigarette-specific taxes (cigtaxi) as a further instrumental variable and
estimate again using TSLS.
# add cigtax to the data set
CigarettesSW$cigtax <- with(CigarettesSW, tax/cpi)
c1995 <- subset(CigarettesSW, year == "1995")
# estimate the model
cig_ivreg3 <- ivreg(log(packs) ~ log(rprice) + log(rincome) |
log(rincome) + salestax + cigtax, data = c1995)
coeftest(cig_ivreg3, vcov = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value
Pr(>|t|)
#> (Intercept)
9.89496
0.95922 10.3157 1.947e-13 ***
#> log(rprice)
-1.27742
0.24961 -5.1177 6.211e-06 ***
#> log(rincome)
0.28040
0.25389
1.1044
0.2753
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
Using the two instruments salestaxi and cigtaxi we have m = 2 and k = 1 so the coefficient on the
endogenous regressor log(P cigarettes
i
) is overidentified. The TSLS estimate of (12.6) is
\
log(Qcigarettes
i
) = 9.89
(0.96) −1.28
(0.25) log(P cigarettes
i
) + 0.28
(0.25) log(incomei).
(12.8)
Should we trust the estimates presented in (12.7) or rather rely on (12.8)? The estimates obtained
using both instruments are more precise since in (12.8) all standard errors reported are smaller than in
(12.7). In fact, the standard error for the estimate of the demand elasticity is only two thirds of the
standard error when the sales tax is the only instrument used. This is due to more information being
used in estimation (12.8). If the instruments are valid, (12.8) can be considered more reliable.
However, without insights regarding the validity of the instruments it is not sensible to make such a
statement. This stresses why checking instrument validity is essential. Chapter 12.3 briefly discusses
guidelines in checking instrument validity and presents approaches that allow to test for instrument
relevance and exogeneity under certain conditions. These are then used in an application to the demand
for cigarettes in Chapter 12.4.
12.3
Checking Instrument Validity
Instrument Relevance
Instruments that explain little variation in the endogenous regressor X are called weak instruments.
Weak instruments provide little information about the variation in X that is exploited by IV regression

<!-- p.277 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
276
to estimate the effect of interest: the estimate of the coefficient on the endogenous regressor is estimated
inaccurately. Moreover, weak instruments cause the distribution of the estimator to deviate considerably
from a normal distribution even in large samples such that the usual methods for obtaining inference
about the true coefficient on X may produce wrong results. See Chapter 12.3 and Appendix 12.4 of
the book for a more detailed argument on the undesirable consequences of using weak instruments in
IV regression.
Key Concept 12.5
A Rule of Thumb for Checking for Weak Instruments
Consider the case of a single endogenous regressor X and m instruments Z1, . . . , Zm. If the
coefficients on all instruments in the population first-stage regression of a TSLS estimation are
zero, the instruments do not explain any of the variation in the X which clearly violates assump-
tion 1 of Key Concept 12.2. Although the latter case is unlikely to be encountered in practice,
we should ask ourselves to what extent the assumption of instrument relevance should be fulfilled.
While this is hard to answer for general IV regression, in the case of a single endogenous
regressor X one may use the following rule of thumb:
Compute the F-statistic which corresponds to the hypothesis that the coefficients on Z1, . . . , Zm
are all zero in the first-stage regression. If the F-statistic is less than 10, the instruments are
weak such that the TSLS estimate of the coefficient on X is biased and no valid statistical
inference about its true value can be made. See also Appendix 12.5 of the book.
The thumb rule of Key Concept 12.5 is easily implemented in R. Run the first-stage regression using lm()
and subsequently compute the heteroskedasticity-robust F-statistic by means of linearHypothesis().
This is part of the application to the demand for cigarettes discussed in Chapter 12.4.
If Instruments are Weak
There are two ways to proceed if instruments are weak:
1. Discard the weak instruments and/or find stronger instruments. While the former is only an
option if the unknown coefficients remain identified when the weak instruments are discarded,
the latter can be very difficult and even may require a redesign of the whole study.
2. Stick with the weak instruments but use methods that improve upon TSLS in this scenario, for
example limited information maximum likelihood estimation, see Appendix 12.5 of the book.
When the Assumption of Instrument Exogeneity is Violated
If there is correlation between an instrument and the error term, IV regression is not consistent (this is
shown in Appendix 12.4 of the book). The overidentifying restrictions test (also called the J-test) is
an approach to test the hypothesis that additional instruments are exogenous. For the J-test to be
applicable there need to be more instruments than endogenous regressors. The J-test is summarized in
Key Concept 12.5.

<!-- p.278 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
277
Key Concept 12.6
J-Statistic / Overidentifying Restrictions Test
Take buT SLS
i
, i = 1, . . . , n, the residuals of the TSLS estimation of the general IV regression
model 12.5. Run the OLS regression
buT SLS
i
= δ0 + δ1Z1i + · · · + δmZmi + δm+1W1i + · · · + δm+rWri + ei
(12.9)
and test the joint hypothesis
H0 : δ1 = 0, . . . , δm = 0,
which states that all instruments are exogenous. This can be done using the corresponding
F-statistic by computing
J = mF.
This test is the overidentifying restrictions test and the statistic is called the J-statistic with
J ∼χ2
m−k
in large samples under the null and the assumption of homoskedasticity. The degrees of freedom
m −k state the degree of overidentification since this is the number of instruments m minus the
number of endogenous regressors k.
It is important to note that the J-statistic discussed in Key Concept 12.6 is only χ2
m−k distributed when
the error term ei in the regression (12.9) is homoskedastic. A discussion of the heteroskedasticity-robust
J-statistic is beyond the scope of this chapter. We refer to Section 18.7 of the book for a theoretical
argument.
As for the procedure shown in Key Concept 12.6, the application in the next section shows how to
apply the J-test using linearHypothesis().
12.4
Application to the Demand for Cigarettes
Are the general sales tax and the cigarette-specific tax valid instruments? If not, TSLS is not helpful
to estimate the demand elasticity for cigarettes discussed in Chapter 12.2. As discussed in Chapter
12.1, both variables are likely to be relevant but whether they are exogenous is a different question.
The book argues that cigarette-specific taxes could be endogenous because there might be state specific
historical factors like economic importance of the tobacco farming and cigarette production industry
that lobby for low cigarette specific taxes. Since it is plausible that tobacco growing states have higher
rates of smoking than others, this would lead to endogeneity of cigarette specific taxes. If we had data
on the size of the tobacco and cigarette industry, we could solve this potential issue by including the
information in the regression. Unfortunately, this is not the case.
However, since the role of the tobacco and cigarette industry is a factor that can be assumed to differ
across states but not over time we may exploit the panel structure of CigarettesSW instead: as shown
in Chapter 10.2, regression using data on changes between two time periods eliminates such state
specific and time invariant effects. Following the book we consider changes in variables between 1985
and 1995. That is, we are interested in estimating the long-run elasticity of the demand for cigarettes.
The model to be estimated by TSLS using the general sales tax and the cigarette-specific sales tax as
instruments hence is
