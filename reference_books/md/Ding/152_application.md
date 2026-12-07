# V Instrumental variables > An Econometric Perspective of the Instrumental Variable > Application

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 351-352. Cite as [Ding/152_application.md p.N].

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

<!-- p.352 -->
326
23 An Econometric Perspective of the Instrumental Variable
+
Tstat = coefZ/seZ
+
(1 - pnorm(abs(Tstat )))*2
+ })
Figure 23.3 shows the p-values for a sequence of tests for the coefficient of D
based on following R code:
> plot(PvalueAR ~ BetaAR , type = "l",
+
xlab = "coefficient of D",
+
ylab = "p-value",
+
main = "Fieller -Anderson -Rubin
interval
based on Card ’s data")
> point.est = BetaAR[which.max(PvalueAR )]
> abline(h = 0.05, lty = 2, col = "grey")
> abline(v = point.est , lty = 2, col = "grey")
> ARCI = range(BetaAR[PvalueAR
>= 0.05])
> abline(v = ARCI [1], lty = 2, col = "grey")
> abline(v = ARCI [2], lty = 2, col = "grey")
We report the point estimate as the value of b with the largest p-value as well
as the confidence interval as the region of b with p-values larger than 0.05.
> FARres = c(point.est , ARCI)
> names(FARres) = c("FAR est", "lower CI", "upper CI")
> round(FARres , 3)
FAR est lower CI upper CI
0.132
0.028
0.282
Comparing the TSLS and FAR methods, the lower confidence limits are very
close but the upper confidence limits are slightly different due to the possibly
heavy right tail of the distribution of the TSLS estimator. Overall, the TSLS
and FAR methods give similar results in this example because the IV is not
weak.
23.8
Homework
23.1
More algebra for TSLS in Section 23.5
1.
Show that the ˆΓ in (23.8) equals
ˆΓ =
 n
X
i=1
ZiZT
i
!−1
n
X
i=1
ZiDT
i .
2.
Show ˆβtsls defined in (23.5) reduces to ˆβiv defined in (23.4) if Z and
D have the same dimension and
n−1
n
X
i=1
ZiZT
i ,
n−1
n
X
i=1
ZiDT
i
