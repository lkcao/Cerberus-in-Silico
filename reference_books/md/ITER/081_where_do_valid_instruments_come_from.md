# Instrumental Variables Regression > Where Do Valid Instruments Come From?

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 283-284. Cite as [ITER/081_where_do_valid_instruments_come_from.md p.N].

<!-- p.283 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
282
#> Model 1: restricted model
#> Model 2: residuals(cig_ivreg_diff3) ~ incomediff + salestaxdiff + cigtaxdiff
#>
#>
Res.Df
RSS Df Sum of Sq Chisq Pr(>Chisq)
#> 1
46 0.37472
#> 2
44 0.33695
2
0.037769 4.932
0.08492 .
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
Caution: In this case the p-Value reported by linearHypothesis() is wrong because the degrees
of freedom are set to 2.
This differs from the degree of overidentification (m −k = 2 −1 = 1)
so the J-statistic is χ2
1 distributed instead of following a χ2
2 distribution as assumed by default in
linearHypothesis(). We may compute the correct p-Value using pchisq().
# compute correct p-value for J-statistic
pchisq(cig_OR_test[2, 5], df = 1, lower.tail = FALSE)
#> [1] 0.02636406
Since this value is smaller than 0.05 we reject the hypothesis that both instruments are exogenous at
the level of 5%. This means one of the following:
1. The sales tax is an invalid instrument for the per-pack price.
2. The cigarettes-specific sales tax is an invalid instrument for the per-pack price.
3. Both instruments are invalid.
The book argues that the assumption of instrument exogeneity is more likely to hold for the general
sales tax (see Chapter 12.4 of the book) such that the IV estimate of the long-run elasticity of demand
for cigarettes we consider the most trustworthy is −0.94, the TSLS estimate obtained using the general
sales tax as the only instrument.
The interpretation of this estimate is that over a 10-year period, an increase in the average price per
package by one percent is expected to decrease consumption by about 0.94 percentage points. This
suggests that, in the long run, price increases can reduce cigarette consumption considerably.
12.5
Where Do Valid Instruments Come From?
Chapter 12.5 of the book presents a comprehensive discussion of approaches to find valid instruments
in practice by the example of three research questions:
• Does putting criminals in jail reduce crime?
• Does cutting class sizes increase test scores?
• Does aggressive treatment of heart attacks prolong lives?
This section is not directly related to applications in R which is why we do not discuss the contents
here. We encourage you to work through this on your own.
Summary
ivreg() from the package AER provides convenient functionalities to estimate IV regression models in
R. It is an implementation of the TSLS estimation approach.
Besides treating IV estimation, we have also discussed how to test for weak instruments and how to
conduct an overidentifying restrictions test when there are more instruments than endogenous regressors
using R.

<!-- p.284 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
283
An empirical application has shown how ivreg() can be used to estimate the long-run elasticity of
demand for cigarettes based on CigarettesSW, a panel data set on cigarette consumption and economic
indicators for all 48 continental U.S. states for 1985 and 1995. Different sets of instruments were used
and it has been argued why using the general sales tax as the only instrument is the preferred choice.
The estimate of the demand elasticity deemed the most trustworthy is −0.94. This estimate suggests
that there is a remarkable negative long-run effect on cigarette consumption of increasing prices.
12.6
Exercises
