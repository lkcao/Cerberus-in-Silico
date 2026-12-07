# V Instrumental variables > Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity > Application

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 358-361. Cite as [Ding/157_application.md p.N].

<!-- p.358 -->
33224 Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity
In both sharp and fuzzy regression discontinuity, the key is to specify the
neighborhood around the cutoff point. Practically, a smaller neighborhood
leads to a smaller bias but a larger variance, while a larger neighborhood
leads to a larger bias but a smaller variance. That is, we face a bias-variance
trade-off. Some automatic procedures exist based on some statistical criteria,
which rely on some strong conditions. It seems wiser to conduct sensitivity
analysis over a range of the choice of the neighborhood.
Assume that we have specified the neighborhood of x0 determined by a
bandwidth h. For data with Xi ∈[x0 −h, x0 + h], we can estimate τD(x0) by
ˆτD(x0) = the coefficient of Zi in the OLS fit of Di on {1, Zi, Ri, Li},
and estimate τY (x0)
ˆτY (x0) = the coefficient of Zi in the OLS fit of Yi on {1, Zi, Ri, Li},
recalling the definitions Ri = max(Xi −x0, 0) and Li = min(Xi −x0, 0). Then
we can estimate the local complier average causal effect by
ˆτc(x0) = ˆτY (x0)/ˆτD(x0).
This is an indirect least squares estimator. By Theorem 23.1, it is numerically
identical to
the coefficient of Di in the TSLS fit of Yi on {1, Di, Ri, Li}
with Di instrumented by Zi. In sum, after specifying h, the estimation of
τc(x0) reduces to a TSLS procedure with the local data around the cutoff
point.
24.3
Application
24.3.1
Re-analyzing Asher and Novosad (2020)’s data
Revisit Example 24.1. We can compute the point estimates and standard
errors for a sequence of h based on the outcome occupation_index_andrsn.
library("car")
road_dat = read.csv("indianroad.csv")
table(road_dat$t, road_dat$r2012)
road_dat$runv = road_dat$left + road_dat$right
## sensitivity
analysis
seq.h
= seq(10, 80, 1)
frd_sa = lapply(seq.h, function(h){
road_sub = subset(road_dat , abs(runv)<=h)
road_sub$r2012hat = lm(r2012 ~ t + left + right ,

<!-- p.359 -->
24.3 Application
333
data = road_sub)$fitted.values
tslsreg = lm(occupation_index_andrsn ~ r2012hat + left + right ,
data = road_sub)
res = with(road_sub ,
{
occupation_index_andrsn -
cbind (1, r2012 , left , right)%*%coef(tslsreg)
})
tslsreg$residuals = as.vector(res)
c(coef(tslsreg )[2],
sqrt(hccm(tslsreg , type = "hc2")[2, 2]),
length(res))
})
frd_sa = do.call(rbind , frd_sa)
Figure 24.2 shows the results. The treatment effect is not significant unless h
is large.
The package rdrobust selects the bandwidth automatically. The results
suggest that receiving a new road did not affect the outcome significantly.
> library("rdrobust")
> frd_road = with(road_dat ,
+
{
+
rdrobust(y = occupation_index_andrsn ,
+
x = runv ,
+
c = 0,
+
fuzzy = r2012)
+
})
> res = cbind(frd_road$coef , frd_road$se)
> round(res , 3)
Coeff Std. Err.
Conventional
-0.253
0.301
Bias -Corrected
-0.283
0.301
Robust
-0.283
0.359
24.3.2
Re-analyzing Li et al. (2015)’s data
Revisit Example 24.2. Recall that the running variable is 15,000 minus the
standardized income. In the analysis, I restrict the data to a subset with this
running between [−5, 000, 5, 000], and then divide the running variable by
5, 000 so that the running variable is bounded between [−1, 1] at cutoff point
zero. We can compute the point estimates and standard errors for a sequence
of h.
library("car")
italy = read.csv("italy.csv")
italy$left
= pmin(italy$rv0 , 0)
italy$right = pmax(italy$rv0 , 0)

<!-- p.360 -->
33424 Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity
−1.0
−0.5
0.0
0.5
20
40
60
80
bandwidth h
estimate
3000
6000
9000
20
40
60
80
bandwidth h
sample size
FIGURE 24.2: Re-analyzing Asher and Novosad (2020)’s data, with point
estimates and standard errors from TSLS.

<!-- p.361 -->
24.4 Discussion
335
## sensitivity
analysis
seq.h
= seq (0.1, 1, 0.01)
frd_sa = lapply(seq.h, function(h){
italy_sub = subset(italy , abs(rv0)<=h)
italy_sub$Dhat = lm(D ~ Z + left + right ,
data = italy_sub)$fitted.values
tslsreg = lm(outcome ~ Dhat + left + right ,
data = italy_sub)
res = with(italy_sub ,
{
outcome -
cbind (1, D, left , right)%*%coef(tslsreg)
})
tslsreg$residuals = as.vector(res)
c(coef(tslsreg )[2],
sqrt(hccm(tslsreg , type = "hc2")[2, 2]),
length(res))
})
frd_sa = do.call(rbind , frd_sa)
Figure 24.3 shows the results and suggests that the university grant did
not affect the dropout rate significantly.
The results based on the package rdrobust reach the same conclusion.
> library("rdrobust")
> frd_italy = with(italy ,
+
{
+
rdrobust(y = outcome ,
+
x = rv0 ,
+
c = 0,
+
fuzzy = D)
+
})
> res = cbind(frd_italy$coef , frd_italy$se)
> round(res , 3)
Coeff Std. Err.
Conventional
-0.149
0.101
Bias -Corrected
-0.155
0.101
Robust
-0.155
0.121
24.4
Discussion
Both Chapter 20 and this chapter formulate regression discontinuity based on
the continuity of the conditional expectations of the potential outcomes given
the running variables. This perspective is mathematically simpler but it only
