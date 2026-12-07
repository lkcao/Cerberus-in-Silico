# V Instrumental variables > An Experimental Perspective of the Instrumental Variable > Application

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 319-320. Cite as [Ding/137_application.md p.N].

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

<!-- p.320 -->
294
21 An Experimental Perspective of the Instrumental Variable
Figure 21.3 plots the p-values for a sequence of tests.
−0.2
−0.1
0.0
0.1
0.2
0.3
0.4
0.0
0.2
0.4
0.6
0.8
1.0
without covariates
τc
p−value
−0.2
−0.1
0.0
0.1
0.2
0.3
0.4
0.0
0.2
0.4
0.6
0.8
1.0
with covariates
τc
p−value
FIGURE 21.3: Confidence interval of τc by inverting tests: upper panel without
covariate adjustment, and lower panel with covariate adjustment
21.6
Interpreting the CACE
The notation for potential outcomes {D(1), D(0), Y (1), Y (0)} is with respect
to the hypothetical intervention of the treatment assigned Z. So τc is the
average causal effect of the treatment assigned on the outcome for compliers.
Fortunately, D = Z for compliers, so we can also interpret τc as the average
