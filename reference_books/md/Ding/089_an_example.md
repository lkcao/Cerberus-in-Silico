# III Observational studies > The Average Causal Effect on the Treated Units and Other Estimands > An example

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 212-213. Cite as [Ding/089_an_example.md p.N].

<!-- p.212 -->
18613 The Average Causal Effect on the Treated Units and Other Estimands
13.3
An example
The following R function implements two outcome regression estimators, two
IPW estimators, and the doubly robust estimator for τT. To avoid extreme
estimated propensity scores, we can also truncate them from the above.
ATT.est = function(z, y, x, out.family = gaussian , Utruncps = 1)
{
## sample
size
nn
= length(z)
nn1 = sum(z)
## fitted
propensity
score
pscore
= glm(z ~ x, family = binomial)$fitted.values
pscore
= pmin(Utruncps , pscore)
odds
= pscore/(1 - pscore)
## fitted
potential
outcomes
outcome0 = glm(y ~ x, weights = (1 - z),
family = out.family)$fitted.values
## outcome
regression
estimator
ace.reg0 = lm(y ~ z + x)$coef [2]
ace.reg
= mean(y[z==1]) - mean(outcome0[z==1])
## propensity
score
weighting
estimator
ace.ipw0 = mean(y[z==1]) -
mean(odds*(1 - z)*y)*nn/nn1
ace.ipw
= mean(y[z==1]) -
mean(odds*(1 - z)*y)/mean(odds*(1 - z))
## doubly
robust
estimator
res0
= y - outcome0
ace.dr
= ace.reg - mean(odds*(1 - z)*res0)*nn/nn1
return(c(ace.reg0 , ace.reg , ace.ipw0 , ace.ipw , ace.dr))
}
The following R function further implements the bootstrap variance esti-
mators.
OS_ATT = function(z, y, x, n.boot = 10^2 ,
out.family = gaussian , Utruncps = 1)
{
point.est
= ATT.est(z, y, x, out.family , Utruncps)
## nonparametric
bootstrap
n
= length(z)
x
= as.matrix(x)
boot.est
= replicate(n.boot , {
id.boot = sample (1:n, n, replace = TRUE)

<!-- p.213 -->
13.4 Other estimands
187
ATT.est(z[id.boot], y[id.boot], x[id.boot , ],
out.family , Utruncps)
})
boot.se
= apply(boot.est , 1, sd)
res
= rbind(point.est , boot.se)
rownames(res) = c("est", "se")
colnames(res) = c("reg0", "reg", "HT", "Hajek", "DR")
return(res)
}
Now we re-analyze the data in Example 10.3 to estimate τT. We obtain
reg0
reg
HT
Hajek
DR
est 0.061
-0.351
-1.992
-0.351
-0.187
se
0.227
0.258
0.705
0.328
0.287
without truncating the estimated propensity scores, and
reg0
reg
HT
Hajek
DR
est 0.061
-0.351
-0.597
-0.192
-0.230
se
0.223
0.255
0.579
0.302
0.276
by truncating the estimated propensity scores from the above at 0.9. The HT
estimator is sensitive to the truncation as expected. The regression estima-
tor in Example 13.1 is quite different from other estimators. It imposes an
unnecessary assumption that the regression functions in the treatment and
control group share the same coefficient of X. The regression estimator in
Example 13.2 is much closer to the Hajek and doubly robust estimators. The
estimates above are slightly different from those in Section 12.3.3, suggesting
the existence of treatment effect heterogeneity across τT and τ.
13.4
Other estimands
Li et al. (2018a) gave a unified discussion of the causal estimands in observa-
tional studies. Starting from the conditional average causal effect τ(X), they
proposed a general class of estimands
τ h = E{h(X)τ(X)}
E{h(X)}
indexed by a weighting function h(X) with E{h(X)} ̸= 0. The normalization
in the denominator is to ensure that a constant causal effect τ(X) = τ averages
to the same τ.
