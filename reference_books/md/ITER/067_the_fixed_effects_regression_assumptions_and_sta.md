# Regression with Panel Data > The Fixed Effects Regression Assumptions and Standard Errors for Fixed Effects Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 240-242. Cite as [ITER/067_the_fixed_effects_regression_assumptions_and_sta.md p.N].

<!-- p.240 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
239
# check the class of 'state' and 'year'
class(Fatalities$state)
#> [1] "pseries" "factor"
class(Fatalities$year)
#> [1] "pseries" "factor"
The lm() functions converts factors into dummies automatically. Since we exclude the intercept by
adding -1 to the right-hand side of the regression formula, lm() estimates coefficients for n + (T −1) =
48 + 6 = 54 binary variables (6 year dummies and 48 state dummies). Again, plm() only reports the
estimated coefficient on BeerTax.
The estimated regression function is
\
FatalityRate = −0.64
(0.35) × BeerTax + StateEffects + TimeFixedEffects.
(10.8)
The result −0.66 is close to the estimated coefficient for the regression model including only entity
fixed effects. Unsurprisingly, the coefficient is less precisely estimated but significantly different from
zero at 10%.
In view of (10.7) and (10.8) we conclude that the estimated relationship between traffic fatalities and
the real beer tax is not affected by omitted variable bias due to factors that are constant either over
time or across states..
10.5
The Fixed Effects Regression Assumptions and Standard
Errors for Fixed Effects Regression
This section focuses on the entity fixed effects model and presents model assumptions that need to
hold in order for OLS to produce unbiased estimates that are normally distributed in large samples.
These assumptions are an extension of the assumptions made for the multiple regression model (see Key
Concept 6.4) and are given in Key Concept 10.3. We also briefly discuss standard errors in fixed effects
models which differ from standard errors in multiple regression as the regression error can exhibit serial
correlation in panel models.
Key Concept 10.3
The Fixed Effects Regression Assumptions
In the fixed effects regression model
Yit = β1Xit + αi + uit ,
i = 1, . . . , n, t = 1, . . . , T,
we assume the following:
1. The error term uit has conditional mean zero, that is, E(uit|Xi1, Xi2, . . . , XiT ).
2. (Xi1, Xi2, . . . , Xi3, ui1, . . . , uiT ), i = 1, . . . , n are i.i.d. draws from their joint distribution.
3. Large outliers are unlikely, i.e., (Xit, uit) have nonzero finite fourth moments.
4. There is no perfect multicollinearity.
When there are multiple regressors, Xit is replaced by X1,it, X2,it, . . . , Xk,it.
The first assumption is that the error is uncorrelated with all observations of the variable X for the
entity i over time. If this assumption is violated, we face omitted variables bias. The second assumption

<!-- p.241 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
240
ensures that variables are i.i.d. across entities i = 1, . . . , n. This does not require the observations
to be uncorrelated within an entity. The Xit are allowed to be autocorrelated within entities. This
is a common property of time series data. The same is allowed for errors uit. Consult Chapter 10.5
(Stock and Watson) of the book for a detailed explanation for why autocorrelation is plausible in panel
applications. The second assumption is justified if the entities are selected by simple random sampling.
The third and fourth assumptions are analogous to the multiple regression assumptions made in Key
Concept 6.4.
Standard Errors for Fixed Effects Regression
Similar as for heteroskedasticity, autocorrelation invalidates the usual standard error formulas as
well as heteroskedasticity-robust standard errors since these are derived under the assumption that
there is no autocorrelation. When there is both heteroskedasticity and autocorrelation, the so-called
heteroskedasticity and autocorrelation-consistent (HAC) standard errors need to be used. Clustered
standard errors belong to these type of standard errors.
They allow for heteroskedasticity and
autocorrelated errors within an entity but not correlation across entities.
As shown in the examples throughout this chapter, it is fairly easy to specify usage of clustered standard
errors in regression summaries produced by functions like coeftest() in conjunction with vcovHC()
from the package sandwich. Conveniently, vcovHC() recognizes panel model objects (objects of class
plm) and computes clustered standard errors by default.
The regressions conducted in this chapter are good examples for why usage of clustered standard errors
is crucial in empirical applications of fixed effects models. For example, consider the entity and time
fixed effects model for fatalities. Since fatal_tefe_lm_mod is an object of class lm, coeftest() does
not compute clustered standard errors but uses robust standard errors that are only valid in the absence
of autocorrelated errors.
# check class of the model object
class(fatal_tefe_lm_mod)
#> [1] "lm"
# obtain a summary based on heteroskedasticity-robust standard errors
# (no adjustment for heteroskedasticity only)
coeftest(fatal_tefe_lm_mod, vcov = vcovHC, type = "HC1")[1, ]
#>
Estimate Std. Error
t value
Pr(>|t|)
#> -0.6399800
0.2547149 -2.5125346
0.0125470
# check class of the (plm) model object
class(fatal_tefe_mod)
#> [1] "plm"
"panelmodel"
# obtain a summary based on clustered standard errors
# (adjustment for autocorrelation + heteroskedasticity)
coeftest(fatal_tefe_mod, vcov = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value Pr(>|t|)
#> beertax -0.63998
0.35015 -1.8277
0.06865 .
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The outcomes differ rather strongly: imposing no autocorrelation we obtain a standard error of 0.25

<!-- p.242 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
241
which implies significance of ˆβ1, the coefficient on BeerTax at the level of 5%. On the contrary, using
the clustered standard error 0.35 results in a failure to reject the null hypothesis H0 : β1 = 0 at the
same level, see equation (10.8). Consult Appendix 10.2 of the book (Stock and Watson) for insights on
the computation of clustered standard errors.
10.6
Drunk Driving Laws and Traffic Deaths
There are two major sources of omitted variable bias that are not accounted for by all of the models of
the relation between traffic fatalities and beer taxes that we have considered so far: economic conditions
and driving laws. Fortunately, Fatalities has data on state-specific legal drinking age (drinkage),
punishment (jail, service) and various economic indicators like unemployment rate (unemp) and per
capita income (income). We may use these covariates to extend the preceding analysis.
These covariates are defined as follows:
• unemp: a numeric variable stating the state specific unemployment rate.
• log(income): the logarithm of real per capita income (in 1988 dollars).
• miles: the state average miles per driver.
• drinkage: the state specific minimum legal drinking age.
• drinkagec: a discretized version of drinkage that classifies states into four categories of minimal
drinking age; 18, 19, 20, 21 and older. R denotes this as [18,19), [19,20), [20,21) and [21,22].
These categories are included as dummy regressors where [21,22] is chosen as the reference
category.
• punish: a dummy variable with levels yes and no that measures if drunk driving is severely
punished by mandatory jail time or mandatory community service (first conviction).
At first, we define the variables according to the regression results presented in Table 10.1 of the book.
# discretize the minimum legal drinking age
Fatalities$drinkagec <- cut(Fatalities$drinkage,
breaks = 18:22,
include.lowest = TRUE,
right = FALSE)
# set minimum drinking age [21, 22] to be the baseline level
Fatalities$drinkagec <- relevel(Fatalities$drinkagec, "[21,22]")
# mandatory jail or community service?
Fatalities$punish <- with(Fatalities, factor(jail == "yes" | service == "yes",
labels = c("no", "yes")))
# the set of observations on all variables for 1982 and 1988
fatal_1982_1988 <- Fatalities[with(Fatalities, year == 1982 | year == 1988), ]
Next, we estimate all seven models using plm().
# estimate all seven models
fat_mod1 <- lm(fatal_rate ~ beertax, data = Fatalities)
fat_mod2 <- plm(fatal_rate ~ beertax + state, data = Fatalities)
fat_mod3 <- plm(fatal_rate ~ beertax + state + year,
index = c("state","year"),
model = "within",
