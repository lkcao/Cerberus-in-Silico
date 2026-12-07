# Regression with Panel Data > Panel Data with Two Time Periods: ``Before and After'' Comparisons

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 233-235. Cite as [ITER/064_panel_data_with_two_time_periods_before_and_afte.md p.N].

<!-- p.233 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
232
0.0
0.5
1.0
1.5
2.0
0
1
2
3
4
Traffic Fatality Rates and Beer Taxes in 1988
Beer tax (in 1988 dollars)
Fatality rate (fatalities per 10000)
Estimated Regression Line
In both plots, each point represents observations of beer tax and fatality rate for a given state in
the respective year. The regression results indicate a positive relationship between the beer tax and
the fatality rate for both years. The estimated coefficient on beer tax for the 1988 data is almost
three times as large as for the 1982 dataset. This is contrary to our expectations: alcohol taxes are
supposed to lower the rate of traffic fatalities. As we known from Chapter 6, this is possibly due
to omitted variable bias, since both models do not include any covariates, e.g., economic conditions.
This could be corrected by using a multiple regression approach. However, this cannot account for
omitted unobservable factors that differ from state to state but can be assumed to be constant over the
observation span, e.g., the populations’ attitude towards drunk driving. As shown in the next section,
panel data allow us to hold such factors constant.
10.2
Panel Data with Two Time Periods: “Before and After”
Comparisons
Suppose there are only T = 2 time periods t = 1982, 1988. This allows us to analyze differences in
changes of the fatality rate from year 1982 to 1988. We start by considering the population regression
model
FatalityRateit = β0 + β1BeerTaxit + β2Zi + uit
where the Zi are state specific characteristics that differ between states but are constant over time. For
t = 1982 and t = 1988 we have
FatalityRatei1982 = β0 + β1BeerTaxi1982 + β2Zi + ui1982,
FatalityRatei1988 = β0 + β1BeerTaxi1988 + β2Zi + ui1988.
We can eliminate the Zi by regressing the difference in the fatality rate between 1988 and 1982 on the
difference in beer tax between those years:
FatalityRatei1988 −FatalityRatei1982 = β1(BeerTaxi1988 −BeerTaxi1982) + ui1988 −ui1982.
This regression model, where the difference in fatality rate between 1988 and 1982 is regressed on the
difference in beer tax between those years, yields an estimate for β1 that is robust to a possible bias
due to omission of Zi, as these influences are eliminated from the model. Next we will use R to estimate
a regression based on the differenced data and to plot the estimated regression function.

<!-- p.234 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
233
# compute the differences
diff_fatal_rate <- Fatalities1988$fatal_rate - Fatalities1982$fatal_rate
diff_beertax <- Fatalities1988$beertax - Fatalities1982$beertax
# estimate a regression using differenced data
fatal_diff_mod <- lm(diff_fatal_rate ~ diff_beertax)
coeftest(fatal_diff_mod, vcov = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value Pr(>|t|)
#> (Intercept)
-0.072037
0.065355 -1.1022 0.276091
#> diff_beertax -1.040973
0.355006 -2.9323 0.005229 **
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
Including the intercept allows for a change in the mean fatality rate in the time between 1982 and 1988
in the absence of a change in the beer tax.
We obtain the OLS estimated regression function
\
FatalityRatei1988 −FatalityRatei1982 = −0.072
(0.065) −1.04
(0.36) × (BeerTaxi1988 −BeerTaxi1982).
# plot the differenced data
plot(x = as.double(diff_beertax),
y = as.double(diff_fatal_rate),
xlab = "Change in beer tax (in 1988 dollars)",
ylab = "Change in fatality rate (fatalities per 10000)",
main = "Changes in Traffic Fatality Rates and Beer Taxes in 1982-1988",
cex.main=1,
xlim = c(-0.6, 0.6),
ylim = c(-1.5, 1),
pch = 20,
col = "steelblue")
# add the regression line to plot
abline(fatal_diff_mod, lwd = 1.5,col="darkred")
#add legend
legend("topright",lty=1,col="darkred","Estimated Regression Line")

<!-- p.235 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
234
−0.6
−0.4
−0.2
0.0
0.2
0.4
0.6
−1.5
−0.5
0.5
Changes in Traffic Fatality Rates and Beer Taxes in 1982−1988
Change in beer tax (in 1988 dollars)
Change in fatality rate (fatalities per 10000)
Estimated Regression Line
The estimated coefficient on beer tax is now negative and significantly different from zero at 5%. Its
interpretation is that raising the beer tax by $1 causes traffic fatalities to decrease by 1.04 per 10000
people. This is rather large as the average fatality rate is approximately 2 persons per 10000 people.
# compute mean fatality rate over all states for all time periods
mean(Fatalities$fatal_rate)
#> [1] 2.040444
Once more this outcome is likely to be a consequence of omitting factors in the single-year regression
that influence the fatality rate and are correlated with the beer tax and change over time. The message
is that we need to be more careful and control for such factors before drawing conclusions about the
effect of a raise in beer taxes.
The approach presented in this section discards information for years 1983 to 1987. The fixed effects
method that allows us to use data for more than T = 2 time periods and enables us to add control
variables to the analysis.
10.3
Fixed Effects Regression
Consider the panel regression model
Yit = β0 + β1Xit + β2Zi + uit
where the Zi are unobserved time-invariant heterogeneities across the entities i = 1, . . . , n. We aim to
estimate β1, the effect on Yi of a change in Xi holding constant Zi. Letting αi = β0 + β2Zi we obtain
the model
Yit = αi + β1Xit + uit.
(10.1)
Having individual specific intercepts αi, i = 1, . . . , n, where each of these can be understood as the
fixed effect of entity i, this model is called the fixed effects model. The variation in the αi, i = 1, . . . , n
comes from the Zi. (10.1) can be rewritten as a regression model containing n −1 dummy regressors
and a constant:
Yit = β0 + β1Xit + γ2D2i + γ3D3i + · · · + γnDni + uit.
(10.2)
