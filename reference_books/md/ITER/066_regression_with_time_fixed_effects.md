# Regression with Panel Data > Regression with Time Fixed Effects

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 238-240. Cite as [ITER/066_regression_with_time_fixed_effects.md p.N].

<!-- p.238 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
237
As for lm() we have to specify the regression formula and the data to be used in our call of plm().
Additionally, it is required to pass a vector of names of entity and time ID variables to the argument
index. For Fatalities, the ID variable for entities is named state and the time id variable is year.
Since the fixed effects estimator is also called the within estimator, we set model = "within". Finally,
the function coeftest() allows to obtain inference based on robust standard errors.
# estimate the fixed effects regression with plm()
fatal_fe_mod <- plm(fatal_rate ~ beertax,
data = Fatalities,
index = c("state", "year"),
model = "within")
coeftest(fatal_fe_mod, vcov. = vcovHC, type = "HC1")
#>
#> t test of coefficients:
#>
#>
Estimate Std. Error t value Pr(>|t|)
#> beertax -0.65587
0.28880
-2.271
0.02388 *
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The estimated coefficient is again −0.6559. Note that plm() uses the entity-demeaned OLS algorithm
and thus does not report dummy coefficients. The estimated regression function is
\
FatalityRate = −0.66
(0.29) × BeerTax + StateFixedEffects.
(10.7)
The coefficient on BeerTax is negative and significant. The interpretation is that the estimated
reduction in traffic fatalities due to an increase in the real beer tax by $1 is 0.66 per 10000 people,
which is still pretty high. Although including state fixed effects eliminates the risk of a bias due to
omitted factors that vary across states but not over time, we suspect that there are other omitted
variables that vary over time and thus cause a bias.
10.4
Regression with Time Fixed Effects
Controlling for variables that are constant across entities but vary over time can be done by including
time fixed effects. If there are only time fixed effects, the fixed effects regression model becomes
Yit = β0 + β1Xit + δ2B2t + · · · + δT BTt + uit,
where only T −1 dummies are included (B1 is omitted) since the model includes an intercept. This
model eliminates omitted variable bias caused by excluding unobserved variables that evolve over time
but are constant across entities.
In some applications it is meaningful to include both entity and time fixed effects. The entity and time
fixed effects model is
Yit = β0 + β1Xit + γ2D2i + · · · + γnDTi + δ2B2t + · · · + δT BTt + uit.
The combined model allows to eliminate bias from unobservables that change over time but are constant
over entities and it controls for factors that differ across entities but are constant over time. Such
models can be estimated using the OLS algorithm that is implemented in R.

<!-- p.239 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
238
The following code chunk shows how to estimate the combined entity and time fixed effects model of
the relation between fatalities and beer tax:
FatalityRateit = β1BeerTaxit + StateEffects + TimeFixedEffects + uit,
using both lm() and plm(). It is straightforward to estimate this regression with lm() since it is just an
extension of (10.6) so we only have to adjust the formula argument by adding the additional regressor
year for time fixed effects. In our call of plm() we set another argument effect = "twoways" for
inclusion of entity and time dummies.
# estimate a combined time and entity fixed effects regression model
# via lm()
fatal_tefe_lm_mod <- lm(fatal_rate ~ beertax + state + year - 1, data = Fatalities)
fatal_tefe_lm_mod
#>
#> Call:
#> lm(formula = fatal_rate ~ beertax + state + year - 1, data = Fatalities)
#>
#> Coefficients:
#>
beertax
stateal
stateaz
statear
stateca
stateco
statect
statede
#> -0.63998
3.51137
2.96451
2.87284
2.02618
2.04984
1.67125
2.22711
#>
statefl
statega
stateid
stateil
statein
stateia
stateks
stateky
#>
3.25132
4.02300
2.86242
1.57287
2.07123
1.98709
2.30707
2.31659
#>
statela
stateme
statemd
statema
statemi
statemn
statems
statemo
#>
2.67772
2.41713
1.82731
1.42335
2.04488
1.63488
3.49146
2.23598
#>
statemt
statene
statenv
statenh
statenj
statenm
stateny
statenc
#>
3.17160
2.00846
2.93322
2.27245
1.43016
3.95748
1.34849
3.22630
#>
statend
stateoh
stateok
stateor
statepa
stateri
statesc
statesd
#>
1.90762
1.85664
2.97776
2.36597
1.76563
1.26964
4.06496
2.52317
#>
statetn
statetx
stateut
statevt
stateva
statewa
statewv
statewi
#>
2.65670
2.61282
2.36165
2.56100
2.23618
1.87424
2.63364
1.77545
#>
statewy
year1983
year1984
year1985
year1986
year1987
year1988
#>
3.30791
-0.07990
-0.07242
-0.12398
-0.03786
-0.05090
-0.05180
# via plm()
fatal_tefe_mod <- plm(fatal_rate ~ beertax,
data = Fatalities,
index = c("state", "year"),
model = "within",
effect = "twoways")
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
Before discussing the outcomes we convince ourselves that state and year are of the class factor .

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
