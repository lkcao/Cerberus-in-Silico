# Regression with Panel Data > Fixed Effects Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 235-238. Cite as [ITER/065_fixed_effects_regression.md p.N].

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

<!-- p.236 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
235
Model (10.2) has n different intercepts — one for every entity.
(10.1) and (10.2) are equivalent
representations of the fixed effects model (Note: β0 is intercept of the fixed effect model in equation
10.2).
The fixed effects model can be generalized to contain more than just one determinant of Y that is
correlated with X and changes over time. Key Concept 10.2 presents the generalized fixed effects
regression model.
Key Concept 10.2
The Fixed Effects Regression Model
The fixed effects regression model is
Yit = β1X1,it + · · · + βkXk,it + αi + uit
(10.3)
with i = 1, . . . , n and t = 1, . . . , T. The αi are entity-specific intercepts that capture hetero-
geneities across entities. An equivalent representation of this model is given by
Yit = β0 + β1X1,it + · · · + βkXk,it + γ2D2i + γ3D3i + · · · + γnDni + uit
(10.4)
where the D2i, D3i, . . . , Dni are dummy variables.
Estimation and Inference
Software packages use a so-called “entity-demeaned” OLS algorithm which is computationally more
efficient than estimating regression models with k + n regressors as needed for models (10.3) and (10.4).
Taking averages across time on both sides of (10.1) we obtain
1
T
T
X
t=1
Yit = β1
1
T
T
X
t=1
Xit + αi + 1
T
T
X
t=1
uit
Y i = β1Xi + αi + ui.
Subtraction from (10.1) yields
Yit −Y i = β1(Xit −Xi) + (uit −ui)
∼
Y it = β1
∼
Xit +
∼uit.
(10.5)
In this model, the OLS estimate of the parameter of interest β1 is equal to the estimate obtained using
(10.2) — without the need to estimate n −1 dummies and an intercept.
We conclude that there are two ways of estimating β1 in the fixed effects regression:
1. OLS of the dummy regression model as shown in (10.2).
2. OLS using the entity demeaned data as in (10.5).
Provided that the fixed effects regression assumptions stated in Key Concept 10.3 hold, the sampling
distribution of the OLS estimator in the fixed effects regression model is normal in large samples.
The variance of the estimates can be estimated and we can compute standard errors, t-statistics and
confidence intervals for coefficients. In the next section, we see how to estimate a fixed effects model
using R and how to obtain a model summary that reports heteroskedasticity-robust standard errors.
We leave aside complicated formulas of the estimators. See Chapter 10.5 and Appendix 10.2 of the
book for a discussion of theoretical aspects.

<!-- p.237 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
236
Application to Traffic Deaths
Following Key Concept 10.2, the simple fixed effects model for estimation of the relation between traffic
fatality rates and the beer taxes is
FatalityRateit = β1BeerTaxit + StateFixedEffects + uit,
(10.6)
a regression of the traffic fatality rate on beer tax and 48 binary regressors — one for each federal state.
We can simply use the function lm() to obtain an estimate of β1.
fatal_fe_lm_mod <- lm(fatal_rate ~ beertax + state - 1, data = Fatalities)
fatal_fe_lm_mod
#>
#> Call:
#> lm(formula = fatal_rate ~ beertax + state - 1, data = Fatalities)
#>
#> Coefficients:
#> beertax
stateal
stateaz
statear
stateca
stateco
statect
statede
#> -0.6559
3.4776
2.9099
2.8227
1.9682
1.9933
1.6154
2.1700
#> statefl
statega
stateid
stateil
statein
stateia
stateks
stateky
#>
3.2095
4.0022
2.8086
1.5160
2.0161
1.9337
2.2544
2.2601
#> statela
stateme
statemd
statema
statemi
statemn
statems
statemo
#>
2.6305
2.3697
1.7712
1.3679
1.9931
1.5804
3.4486
2.1814
#> statemt
statene
statenv
statenh
statenj
statenm
stateny
statenc
#>
3.1172
1.9555
2.8769
2.2232
1.3719
3.9040
1.2910
3.1872
#> statend
stateoh
stateok
stateor
statepa
stateri
statesc
statesd
#>
1.8542
1.8032
2.9326
2.3096
1.7102
1.2126
4.0348
2.4739
#> statetn
statetx
stateut
statevt
stateva
statewa
statewv
statewi
#>
2.6020
2.5602
2.3137
2.5116
2.1874
1.8181
2.5809
1.7184
#> statewy
#>
3.2491
As discussed in the previous section, it is also possible to estimate β1 by applying OLS to the demeaned
data, that is, to run the regression
∼
FatalityRate = β1
∼
BeerTaxit + uit.
# obtain demeaned data
fatal_demeaned <- with(Fatalities,
data.frame(fatal_rate = fatal_rate - ave(fatal_rate, state),
beertax = beertax - ave(beertax, state)))
# estimate the regression
summary(lm(fatal_rate ~ beertax - 1, data = fatal_demeaned))
The function ave is convenient for computing group averages. We use it to obtain state specific averages
of the fatality rate and the beer tax.
Alternatively one may use plm() from the package with the same name.
# install and load the 'plm' package
## install.packages("plm")
library(plm)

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
