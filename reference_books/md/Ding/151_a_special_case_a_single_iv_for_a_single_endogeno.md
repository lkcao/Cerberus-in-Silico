# V Instrumental variables > An Econometric Perspective of the Instrumental Variable > A Special Case: A Single IV for a Single Endogenous Treatment

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 349-351. Cite as [Ding/151_a_special_case_a_single_iv_for_a_single_endogeno.md p.N].

<!-- p.349 -->
23.6 A Special Case: A Single IV for a Single Endogenous Treatment
323
Importantly, the ˆεi’s are not the residual from the second stage OLS Yi −
ˆβT
tsls ˆDi, so ˆVtsls differs from the robust variance estimator from the second
stage OLS.
23.6
A Special Case: A Single IV for a Single Endoge-
nous Treatment
This section focuses on a simple case with a single IV and a single endoge-
nous treatment. It has wide applications. Consider the following structural
equations:
 Yi = β0 + β1Di + βT
2Xi + εi,
Di = γ0 + γ1Zi + γT
2Xi + ε2i,
(23.10)
where Di is a scalar endogenous regressor representing the treatment variable
of interest (i.e., E(εiDi) ̸= 0), Zi is a scalar IV for Di (i.e., E(εiZi) = 0), and
Xi contains other exogenous regressors (i.e., E(εiXi) = 0). This is a special
case with D replaced by (1, D, X) and Z replaced by (1, Z, X).
23.6.1
Two-stage least squares
The TSLS estimator in Definition 23.3 simplifies to the following form.
Definition 23.4 (TSLS with a single endogenous regressor) Based on
(23.10), the TSLS estimator has the following two steps.
1. Run OLS of D on (1, Z, X), obtain the fitted values ˆDi (i =
1, . . . , n), and vectorize them as ˆD;
2. Run OLS of Y on (1, ˆD, X), and obtain the coefficient ˆβtsls,
and in particular, ˆβ1,tsls, the coefficient of ˆD.
23.6.2
Indirect least squares
The structural equation (23.10) implies
Yi
=
β0 + β1(γ0 + γ1Zi + γT
2Xi + ε2i) + βT
2Xi + εi
=
(β0 + β1γ0) + β1γ1Zi + (β2 + β1γ2)TXi + (εi + β1ε2i).
Define Γ0 = β0 + β1γ0, Γ1 = β1γ1, Γ2 = β2 + β1γ2, and ε1i = εi + β1ε2i. We
have the following equations
 Yi = Γ0 + Γ1Zi + ΓT
2Xi + ε1i,
Di = γ0 + γ1Zi + γT
2Xi + ε2i,
(23.11)

<!-- p.350 -->
324
23 An Econometric Perspective of the Instrumental Variable
which is called the reduced form, in contrast to the structural form in (23.10).
The parameter of interest equals the ratio of two coefficients
β1 = Γ1/γ1.
In the reduced form, the left-hand side are dependent variables Y and D, and
the right-hand side are the exogenous variable Z and X satisfying
E(Zε1i) = E(Zε2i) = 0,
E(Xε1i) = E(Xε2i) = 0.
More importantly, OLS gives consistent estimators for the coefficients in the
reduced form (23.11).
The reduced form (23.11) suggests that the ratio of two OLS coefficients
ˆΓ1 and ˆγ1 is a reasonable estimator for β1. This is called the indirect least
squares (ILS) estimator:
ˆβ1,ils = ˆΓ1/ˆγ1.
Interestingly, it is numerically identical to the TSLS estimator under (23.10).
Theorem 23.1 With a single endogenous treatment and a single IV in
(23.10), we have
ˆβ1,ils = ˆβ1,tsls.
Theorem 23.1 is an algebraic fact. Imbens (2014, Section A.3) pointed it
out without giving a proof. I relegate its proof to Problem 23.2. The ratio for-
mula makes it clear that the TSLS estimator has poor finite sample properties
with a weak instrument variable, i.e., γ1 is close to zero.
23.6.3
Weak IV
The following inferential procedure is simpler, more transparent, and more
robust to weak IV. It is more computationally intensive though. The reduced
form (23.11) also implies that
Yi −bDi = (Γ0 −bγ0) + (Γ1 −bγ1)Zi + (Γ2 −bγ2)TXi + (ε1i −bε2i)(23.12)
for any b. At the true value b = β1, the coefficient of Zi must be 0. This simple
fact suggests a confidence interval for β1 by inverting tests for H0(b) : β1 = b:

b : |tZ(b)| ≤z1−α/2
	
,
where tZ(b) is the t-statistic for the coefficient of Z based on the OLS fit
of (23.12) with the EHW standard error, and z1−α/2 is the 1 −α/2 upper
quantile of the standard Normal random variable. This confidence interval
is more robust than the Wald-type confidence interval based on the TSLS
estimator. It is similar to the FAR confidence set discussed in Chapter 21.
This procedure makes the TSLS estimator unnecessary. What is more, we
only need to run the OLS fit of Y based on the reduced form if the goal is to
test β1 = 0 under (23.10).

<!-- p.351 -->
23.7 Application
325
23.7
Application
Revisit Example 23.5. Card (1993) used the National Longitudinal Survey of
Young Men to estimate the causal effect of education on earnings. The data
set contains 3010 men with ages between 14 and 24 in the year 1966, and
Card (1993) leveraged the geographic variation in college proximity as an IV
for education. Here, Z is the indicator of growing up near a four-year college,
D measures the years of education, and the outcome Y is the log wage in the
year 1976, ranging from 4.6 to 7.8. Additional covariates are race, age, and
squared age, a categorical variable indicating living with both parents, single
mom, or both parents, and variables summarizing the living areas in the past.
> library("car")
> ## Card Data
> card.data = read.csv("card1995.csv")
> Y = card.data[, "lwage"]
> D = card.data[, "educ"]
> Z = card.data[, "nearc4"]
> X = card.data[, c("exper", "expersq", "black", "south",
+
"smsa", "reg661", "reg662", "reg663",
+
"reg664", "reg665", "reg666",
+
"reg667", "reg668", "smsa66")]
> X = as.matrix(X)
Based on TSLS, we can obtain the following the point estimator and 95%
confidence interval.
> Dhat
= lm(D ~ Z + X)$fitted.values
> tslsreg = lm(Y ~ Dhat + X)
> tslsest = coef(tslsreg )[2]
> ## correct se by changing
the
residuals
> res.correct
= Y - cbind (1, D, X)%*%coef(tslsreg)
> tslsreg$residuals = as.vector(res.correct)
> tslsse = sqrt(hccm(tslsreg , type = "hc0")[2, 2])
> res = c(tslsest , tslsest - 1.96*tslsse , tslsest + 1.96*tslsse)
> names(res) = c("TSLS", "lower CI", "upper CI")
> round(res , 3)
TSLS
lower CI upper CI
0.132
0.026
0.237
Using the strategy of the FAR confidence set, we can compute p-value as
a function of b.
> BetaAR
= seq(-0.1, 0.4, 0.001)
> PvalueAR = sapply(BetaAR , function(b){
+
Y_b
= Y - b*D
+
ARreg = lm(Y_b ~ Z + X)
+
coefZ = coef(ARreg )[2]
+
seZ
= sqrt(hccm(ARreg )[2, 2])
