# V Instrumental variables > Application of the Instrumental Variable Method: Mendelian Randomization > MR based on summary statistics

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 368-370. Cite as [Ding/162_mr_based_on_summary_statistics.md p.N].

<!-- p.368 -->
34225 Application of the Instrumental Variable Method: Mendelian Randomization
term of the linear model is heteroskedastic. Without the independence of the
Gj’s, it is hard to justify the independence. If the regression coefficients are
from nonlinear models, then it is even harder to justify the independence. The
independence among the ˆΓj’s follows from a similar argument.
This chapter focuses on the statistical inference of β based on the above
summary statistics in Assumption 25.1.
25.2
MR based on summary statistics
25.2.1
Fixed-effect estimator
Under Definition 25.1, αj = 0 which implies that β = Γj/γj for all j. A simple
approach is based on the so-called meta-analysis (Bowden et al., 2018), that
is, combining multiple estimates ˆβj = ˆΓj/ˆγj for the common parameter β,
also called the fixed effect. Using delta method (see Example A.3), the ratio
estimator ˆβj has approximate squared standard error
se2
j = (se2
Y j + ˆβ2
j se2
Dj)/ˆγ2
j .
Therefore, the best linear combination to estimate β is the Fisher weighting
based on the inverses of the variances (see Problem A.6):
ˆβfisher0 =
Pp
j=1 ˆβj/se2
j
Pp
j=1 1/se2
j
which has variance (Pp
j=1 1/se2
j)−1. Ignoring the uncertainty due to ˆγj quan-
tified by seDj, the estimator reduces to
ˆβfisher1 =
Pp
j=1 ˆβjˆγ2
j /se2
Y j
Pp
j=1 ˆγ2
j /se2
Y j
=
Pp
j=1 ˆΓjˆγj/se2
Y j
Pp
j=1 ˆγ2
j /se2
Y j
,
which has variance (Pp
j=1 ˆγ2
j /se2
Y j)−1. Inference based on ˆβfisher1 is subopti-
mal although it is more widely used in practice (Bowden et al., 2018). Both
ˆβfisher0 and ˆβfisher1 are called the fixed-effect estimators.
Focus on the suboptimal yet simpler estimator ˆβfisher1. Under Definition
25.2, we can show that
ˆβfisher1 →
Pp
j=1 Γjγj/se2
Y j
Pp
j=1 γ2
j /se2
Y j
= β +
Pp
j=1 αjγj/se2
Y j
Pp
j=1 γ2
j /se2
Y j
in probability. If αj = 0 for all j, ˆβfisher1 is consistent. Even if this does not
hold, it is still possible that ˆβfisher1 is consistent as long as the inner product
between αj and γj weighted by 1/se2
Y j is zero. This holds if we have many
genetic instruments and violation of the exclusion restriction, captured by αj,
is an independent random draw from a distribution with mean zero.

<!-- p.369 -->
25.3 MR based on summary statistics
343
25.2.2
Egger regression
Start with Definition 25.1. With the true parameters, we have
Γj = βγj
(j = 1, . . . , p);
with the estimates, the above identity holds only approximately
ˆΓj ≈βˆγj
(j = 1, . . . , p).
This seems a classic least-squares problem of {ˆΓj}p
j=1 on {ˆγj}p
j=1. We can fit
a WLS of ˆΓj on ˆγj, with or without an intercept, possibly weighted by wj,
to estimate β. The following results hold thanks to the algebraic properties of
the WLS reviewed in Chapter B.5.
Without an intercept, the coefficient of ˆγj is
ˆβegger1 =
Pp
j=1 ˆγj ˆΓjwj
Pp
j=1 ˆγ2
j wj
,
which reduces to ˆβfisher1 if wj = 1/se2
Y j. The WLS is called the Egger regres-
sion. It is more general than the fixed-effect estimators in Section 25.2.1. With
an intercept, the coefficient of ˆγj is
ˆβegger0 =
Pp
j=1(ˆγj −ˆγw)(ˆΓj −ˆΓw)wj
Pp
j=1(ˆγj −ˆγw)2wj
where ˆγw = Pp
j=1 ˆγjwj/ Pp
j=1 wj and ˆΓw = Pp
j=1 ˆΓjwj/ Pp
j=1 wj are the
weighted averages of the ˆγj’s and ˆΓj’s, respectively.
Even without assuming that all γj’s are zero under Definition 25.2, we
have
ˆβegger0 →
Pp
j=1(γj −γw)(Γj −Γw)wj
Pp
j=1(γj −γw)2wj
= β +
Pp
j=1(γj −γw)(αj −αw)wj
Pp
j=1(γj −γw)2wj
in probability, where γw, Γw and αw are the corresponding weighted averages
of the true parameters. So ˆβegger0 is consistent for β as long as the WLS
coefficient of αj on γj is zero. This is weaker than αj = 0 for all j. This
weaker assumption holds if γj and αj are realizations of independent random
variables, which is called the Instrument Strength Independent of Direct Effect
(InSIDE) assumption (Bowden et al., 2015). More interestingly, the intercept
from the Egger regression is
ˆαegger0 = ˆΓw −ˆβegger0ˆγw,
which, under the InSIDE assumption, converges to
Γw −βγw = αw
in probability. So the intercept estimates the weighted average of the direct
effects.

<!-- p.370 -->
34425 Application of the Instrumental Variable Method: Mendelian Randomization
25.3
An example
First, the following function can implement Fisher weighting.
fisher.weight = function(est , se)
{
n = sum(est/se^2)
d = sum(1/se^2)
res = c(n/d, sqrt (1/d))
names(res) = c("est", "se")
res
}
I use the bmi.sbp data in the mr.raps package (Zhao et al., 2020) to illus-
trate the Fisher weighting based on different variance estimates. The results
based on ˆβfisher0 and ˆβfisher1 are similar.
> bmisbp = read.csv("mr_bmisbp.csv")
> bmisbp$iv
= with(bmisbp , beta.outcome/beta.exposure)
> bmisbp$se.iv
= with(bmisbp , se.outcome/beta.exposure)
> bmisbp$se.iv1
= with(bmisbp ,
+
sqrt(se.outcome ^2 + iv^2*se.exposure ^2)/beta.exposure)
> fisher.weight(bmisbp$iv , bmisbp$se.iv)
est
se
0.31727680
0.05388827
> fisher.weight(bmisbp$iv , bmisbp$se.iv1)
est
se
0.31576007
0.05893783
The Egger regressions with or without the intercept also give very similar
results. But the standard errors are quite different from those based on Fisher
weighting.
> mr.egger = lm(beta.outcome ~ 0 + beta.exposure ,
+
data = bmisbp ,
+
weights = 1/se.outcome ^2)
> summary(mr.egger)$coef
Estimate
Std. Error
t value
Pr(>|t|)
beta.exposure
0.3172768
0.1105994
2.868704
0.004681659
>
> mr.egger.w = lm(beta.outcome ~ beta.exposure ,
+
data = bmisbp ,
+
weights = 1/se.outcome ^2)
> summary(mr.egger.w)$coef
Estimate
Std. Error
t value
Pr(>|t|)
(Intercept)
0.0001133328
0.002079418
0.05450217
0.956603931
beta.exposure
0.3172989306
0.110948506
2.85987564
0.004811017
Figure 25.2 shows the raw data as well as the fitted Egger regression line
with the intercept.
