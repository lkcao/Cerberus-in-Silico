# V Instrumental variables > An Experimental Perspective of the Instrumental Variable > Weak IV

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 314-319. Cite as [Ding/136_weak_iv.md p.N].

<!-- p.314 -->
288
21 An Experimental Perspective of the Instrumental Variable
ratio formula ˆτc = ˆτY /ˆτD and use the bootstrap to approximate the asymp-
totic variance. I do not implement the corresponding estimator and variance
estimator but relegate it as Problem 21.8.
21.4
Weak IV
21.4.1
Some simulation
Even if τD > 0, there is a positive probability that ˆτD is zero, so the variance
of ˆτc is infinity (see Problem 21.1). The variance from the Normal approxima-
tion discussed before is not the variance of ˆτc but rather the variance of its
asymptotic distribution. This is a subtle technical point. When τD is close to
0, which is referred to as the weak IV case, the ratio estimator ˆτc = ˆτY /ˆτD
has poor finite-sample properties. In this scenario, ˆτc has finite-sample bias
and non-Normal asymptotic distribution, and the corresponding Wald-type
confidence intervals have poor coverage properties4. In the simple case with
a binary outcome Y , we know that τY must be bounded between −1 and 1,
but there is no guarantee that ˆτc is bounded between −1 and 1.
Figures 21.1a and 21.1b show the histograms of ˆτc and ˆτc,L over simulation
with different πc. I leave the detailed data-generating processes to the R code.
From the figures, the distributions of the estimators ˆτc and ˆτc,L are far from
Normal when πc equals 0.2 and 0.1. Statistical inference based on asymptotic
Normality is unlikely to be reliable.
21.4.2
A procedure robust to weak IV
How do we deal with a weak IV? From a testing perspective, there is an
easy solution. Because τc = τY /τD, so the following two null hypotheses are
equivalent:
H0 : τc = 0 ⇐⇒H′
0 : τY = 0
if τD > 0. Therefore, we simply test H′
0, i.e., the average causal effect of Z on
Y is zero. This echoes our discussion in Section 21.2.2 about the relationship
between the ITT analysis and the IV analysis.
From an estimation perspective, we can focus on the confidence inter-
val although the point estimator has poor finite-sample properties. Because
τc = τY /τD, this is similar to the classical Fieller–Creasy problem in statis-
tics. Below we discuss a strategy for constructing confidence intervals for τc
4The theory often assumes that τD has the order n−1/2. Under this regime, the propor-
tion of compliers goes to 0 as n goes to infinity. The IV method can only identify a subgroup
average causal effect with the proportion shrinking to 0. This is a contrived regime for the-
oretical analysis. It is hard to justify this assumption in practice. The following discussion
does not assume it.

<!-- p.315 -->
21.4 Weak IV
289
strong IV: pi_c = 0.5
τ^c
1
2
3
4
0.0
0.2
0.4
0.6
0.8
weak IV: pi_c = 0.2
τ^c
−60
−40
−20
0
20
40
0.00
0.05
0.10
0.15
weak IV: pi_c = 0.1
τ^c
−1500
−500
0
500
1000
0.000
0.002
0.004
0.006
0.008
(a) Without covariate adjustment
strong IV: pi_c = 0.5
τ^c
1
2
3
4
0.0
0.1
0.2
0.3
0.4
0.5
0.6
weak IV: pi_c = 0.2
τ^c
0
2
4
6
8
10
12
0.00
0.05
0.10
0.15
0.20
0.25
0.30
0.35
weak IV: pi_c = 0.1
τ^c
−400
−200
0
200
400
0.000
0.005
0.010
0.015
(b) With covariate adjustment
FIGURE 21.1: Simulation with strong and weak IVs

<!-- p.316 -->
290
21 An Experimental Perspective of the Instrumental Variable
motivated by Fieller (1954); see Chapter A.4.2. By the duality between confi-
dence intervals and hypothesis tests (See Chapter A.2.5), we can construct a
confidence set for τc by inverting a sequence of null hypotheses
H0(b) : τc = b.
Given the true value τc = b, we have
τY −bτD = 0.
The null hypothesis H0(b) is equivalent to the null hypothesis of zero average
causal effect on the outcome Ai(b) = Yi −bDi:
H0(b) : τA(b) = 0.
Let ˆτA(b) be a generic point estimator for τA(b) with the associated variance
estimator ˆVA(b). The point and variance estimators depend on the settings.
In the CRE without covariates, ˆτA(b) is the difference in means of the out-
come Ai(b) and ˆVA(b) is the Neyman-type variance estimator. In the CRE
with covariates, ˆτA(b) is Lin (2013)’s estimator for the outcome Ai(b) and
ˆVA(b) is the EHW variance estimator in the associated OLS fit of Yi −bDi
on (Zi, Xi, ZiXi) with the correction term5 discussed in Chapter 9.1. In un-
confounded observational studies, we can obtain the estimator for the average
causal effect on Ai(b) and the associated variance estimator based on many
existing strategies in Part III of the book.
Based on ˆτA(b) and ˆVA(b), we can construct a Wald-type test for H0(b).
Inverting tests, we can construct the following confidence set for τc:
(
b : ˆτ 2
A(b)
ˆVA(b)
≤z2
1−α/2
)
where z1−α/2 is the 1 −α/2 upper quantile of the standard Normal ran-
dom variable. This is close to the Anderson–Rubin-type confidence interval
in econometrics (Anderson and Rubin, 1950). Due to its connection to Fieller
(1954), I will call it the Fieller–Anderson–Rubin (FAR) confidence interval.
These weak-IV confidence intervals reduce to the asymptotic confidence in-
tervals when the IV is strong. But they have additional guarantees when the
IV is weak. I recommend using them in practice.
Example 21.1 To gain intuition about the FAR confidence interval, we look
into the simple case of the CRE without covariates. The quadratic inequality
in the confidence interval reduces to
(ˆτY −bˆτD)2
≤
z1−α/2
h
n−1
1 { ˆS2
Y (1) + b2 ˆS2
D(1) −2b ˆSY D(1)}
+n−1
0 { ˆS2
Y (0) + b2 ˆS2
D(0) −2b ˆSY D(0)}
i
,
5If we adopt the finite-population perspective, then we do not need this correction.

<!-- p.317 -->
21.5 Weak IV
291
where { ˆS2
Y (1), ˆS2
D(1), ˆSY D(1)} and { ˆS2
Y (0), ˆS2
D(0), ˆSY D(0)} are the sample
variances and covariances of Y and D under the treatment and control, respec-
tively. The confidence set can be a close interval, two disconnected intervals,
an empty set, or the whole real line. I relegate the detailed discussion to Prob-
lem 21.4.
21.4.3
Implementation and simulation
The following functions can compute a sequence of p-values as a function of
b. The function FARci does not use covariates, and the function FARciX uses
covariates which relies on the function linestimator defined in Chapter 9.2.
FARci = function(Z, D, Y, Lower , Upper , grid)
{
CIrange = seq(Lower , Upper , grid)
Pvalue
= sapply(CIrange , function(t){
Y_t
= Y - t*D
Tauadj
= mean(Y_t[Z==1]) - mean(Y_t[Z==0])
VarAdj
= var(Y_t[Z==1])/sum(Z) +
var(Y_t[Z==0])/sum(1 - Z)
Tstat
= Tauadj/sqrt(VarAdj)
(1 - pnorm(abs(Tstat )))*2
})
return(list(CIrange = CIrange , Pvalue
= Pvalue ))
}
FARciX = function(Z, D, Y, X, Lower , Upper , grid)
{
CIrange = seq(Lower , Upper , grid)
X
= scale(X)
Pvalue
= sapply(CIrange , function(t){
Y_t
= Y - t*D
linest
= linestimator(Z, Y_t, X)
Tstat
= linest [1]/linest [3]
(1 - pnorm(abs(Tstat )))*2
})
return(list(CIrange = CIrange , Pvalue
= Pvalue ))
}
Figure 21.2 displays the p-value as a function of b in simulated data with
different πc. Figures 21.2a and 21.2b are based on two realizations of the same
data-generating process, with details relegated to the R code. In Figure 21.2a,
the FAR confidence sets are all closed intervals, whereas, in Figure 21.2b, the
confidence sets are not closed intervals with πc = 0.2 and πc = 0.1. The shapes
of the confidence sets remain stable across two realizations with πc = 0.5.

<!-- p.318 -->
292
21 An Experimental Perspective of the Instrumental Variable
0
1
2
3
4
5
0.0
0.2
0.4
0.6
0.8
1.0
strong IV: pi_c = 0.5
τc
−5
0
5
10
15
20
25
30
0.0
0.2
0.4
0.6
0.8
1.0
weak IV: pi_c = 0.2
τc
−10
−5
0
5
10
15
20
25
0.0
0.2
0.4
0.6
0.8
1.0
weak IV: pi_c = 0.1
τc
(a) Realization 1
0
1
2
3
4
5
0.0
0.2
0.4
0.6
0.8
1.0
strong IV: pi_c = 0.5
τc
−5
0
5
10
15
20
25
30
0.0
0.2
0.4
0.6
0.8
1.0
weak IV: pi_c = 0.2
τc
−10
−5
0
5
10
15
20
25
0.0
0.2
0.4
0.6
0.8
1.0
weak IV: pi_c = 0.1
τc
(b) Realization 2
FIGURE 21.2: FAR confidence interval based on simulated data with different
πc: two realizations

<!-- p.319 -->
21.5 Application
293
21.5
Application
The mediation package contains a dataset jobs from the Job Search Interven-
tion Study (JOBS II), which was a randomized field experiment that investi-
gated the efficacy of a job training intervention on unemployed workers. The
variable treat is the indicator for whether a participant was randomly selected
for the JOBS II training program, and the variable comply is the indicator for
whether a participant actually participated in the JOBS II program. An out-
come of interest is job_seek for measuring the level of job-search self-efficacy
with values from 1 to 5. Covariates include sex, age, marital, nonwhite, educ,
and income.
> jobsdata = read.csv("jobsdata.csv")
> Z = jobsdata$treat
> D = jobsdata$comply
> Y = jobsdata$job_seek
> getX
= lm(treat ~ sex + age + marital
+
+ nonwhite + educ + income ,
+
data = jobsdata)
> X = model.matrix(getX)[,
-1]
We can estimate τc by ˆτc and obtain the standard error based on ˆV ˆ
A and
the bootstrap. We can further conduct covariate adjustment to obtain ˆτc,L
and obtain the standard error based on the bootstrap. The results are below.
The point estimator and the standard error are stable across methods.
> ## without
covariates
> res = rbind(IV_Wald_delta(Z, D, Y),
+
IV_Wald_bootstrap(Z, D, Y, n.boot = 10^3))
> ## with
covariates
> res = rbind(res ,
+
IV_Lin_bootstrap(Z, D, Y, X, n.boot = 10^3))
> res = cbind(res , res[, 1] - 1.96*res[, 2],
+
res[, 1] + 1.96*res[, 2])
> row.names(res) = c("delta", "bootstrap", "with
covariates")
> colnames(res)
= c("est", "se", "lower CI", "upper CI")
> round(res , 3)
est
se lower CI upper CI
delta
0.109
0.081
-0.050
0.268
bootstrap
0.109
0.083
-0.054
0.271
with
covariates
0.118
0.082
-0.042
0.278
We can also construct the FAR confidence sets by inverting tests. They
are similar to the confidence intervals above.
lower CI upper CI
without
covariates
-0.050
0.267
with
covariates
-0.047
0.282
