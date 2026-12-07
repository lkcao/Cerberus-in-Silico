# VI Causal Mechanisms with Post-Treatment Variables > Principal Stratification > Principal score method

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 383-386. Cite as [Ding/172_principal_score_method.md p.N].

<!-- p.383 -->
26.5 Principal score method
357
(2008a) and Lee (2009) were two follow-up papers. Cheng and Small (2006)
derived the bounds with multiple treatment arms. Yang and Small (2016)
used a secondary outcome and Yang and Ding (2018a) used detailed survival
information to sharpen the bounds on the survivor average causal effect.
26.5
Principal score method
Without additional assumptions, we can only derive bounds on the causal
effects within principal strata, but cannot identify them in general. We must
impose additional assumptions to achieve nonparametric identification of the
τ(m1, m0)’s. There is no consensus on the choice of the assumptions. Those
additional assumptions are not testable, and their plausibility depends on the
application.
A line of research based on the principal score under the principal ignora-
bility assumption parallels causal inference with unconfounded observational
studies. For simplicity, I focus on the case with strong monotonicity.
26.5.1
Principal score method under strong monotonicity
Assumption 26.3 (strong monotonicity) M(0) = 0.
Similar to the ignorability assumption, we now assume the principal ig-
norability assumption.
Assumption 26.4 (principal ignorability) We have
E{Y (0) | M(1) = 1, X} = E{Y (0) | M(1) = 0, X}.
Assumption 26.4 implies that E{Y (0) | M(1), X} = E{Y (0) | X} or,
equivalently,
E{Y (0)M(1) | X} = E{Y (0) | X}E{M(1) | X},
(26.6)
that is, Y (0) and M(1) are mean independent (or uncorrelated) given X.
Assumptions 26.1, 26.3 and 26.4 ensure nonparametric identification of the
causal effects within principal strata, as summarized by Theorem 26.2 below.
Theorem 26.2 Under Assumptions 26.1, 26.3 and 26.4,
1.the conditional and marginal probabilities of M(1), π(X) =
pr{M(1) = 1 | X} and π = pr{M(1) = 1}, can be identified by
π(X) = pr(M = 1 | Z = 1, X)
and
π = pr(M = 1 | Z = 1)
respectively;

<!-- p.384 -->
358
26 Principal Stratification
2.the principal stratification average causal effects can be identified
by
τ(1, 0) = E(Y | Z = 1, M = 1) −E{π(X)Y | Z = 0}/π
and
τ(0, 0) = E(Y | Z = 1, M = 0) −E{(1 −π(X))Y | Z = 0}/(1 −π).
The conditional probability π(X) = pr{M(1) = 1 | X} is called the prin-
cipal score. Theorem 26.2 states that τ(1, 0) and τ(0, 0) can be identified by
the difference in means with appropriate weights depending on the principal
score.
Proof of Theorem 26.2: I will only prove the result for τ(1, 0). We have
E(Y | Z = 1, M = 1) = E{Y (1) | Z = 1, M(1) = 1} = E{Y (1) | M(1) = 1}.
Moreover,
E{π(X)Y | Z = 0}/π
=
E{π(X)Y (0) | Z = 0}/π
=
E{π(X)Y (0)}/π
(Assumption 26.1)
=
E [E{π(X)Y (0) | X}] /π
(tower property)
=
E [π(X)E{Y (0) | X}] /π
=
E [E{M(1) | X}E{Y (0) | X}] /π
=
E [E{M(1)Y (0) | X}] /π
(by (26.6))
=
E{M(1)Y (0)}/π
=
E{Y (0) | M(1) = 1}.
I relegate the proof of the result for τ(0, 0) as Problem 26.1.
□
Theorem 26.2 motivates the following simple estimators for τ(1, 0) and
τ(0, 0), respectively:
1.
fit a logistic regression of M on X using only data from the treated
group to obtain ˆπ(Xi);
2.
estimate π by ˆπ = Pn
i=1 ZiMi/ Pn
i=1 Zi;
3.
obtain moment estimators:
ˆτ(1, 0) =
Pn
i=1 ZiMiYi
Pn
i=1 ZiMi
−
Pn
i=1(1 −Zi)ˆπ(Xi)Yi
ˆπ Pn
i=1(1 −Zi)
and
ˆτ(0, 0) =
Pn
i=1 Zi(1 −Mi)Yi
Pn
i=1 Zi(1 −Mi) −
Pn
i=1(1 −Zi)(1 −ˆπ(Xi)}Yi
(1 −ˆπ) Pn
i=1(1 −Zi)
;
4.
use the bootstrap to approximate the variances of ˆτ(1, 0) and
ˆτ(0, 0).

<!-- p.385 -->
26.5 Principal score method
359
26.5.2
An example
The following function can compute the point estimates of ˆτ(1, 0) and ˆτ(0, 0).
psw = function(Z, M, Y, X) {
## probabilities of 10 and 00
pi.10 = mean(M[Z==1])
pi.00 = 1 - pi.10
## conditional
probabilities of 10 and 00
ps.10 = glm(M ~ X, family = binomial ,
weights = Z)$fitted.values
ps.00 = 1 - ps.10
## PCEs 10 and 00
tau .10 = mean(Y[Z==1&M==1]) - mean(Y[Z==0]*ps .10[Z==0])/pi.10
tau .00 = mean(Y[Z==1&M==0]) - mean(Y[Z==0]*ps .00[Z==0])/pi.00
c(tau.10, tau .00)
}
The following function can compute the point estimators as well as the
bootstrap standard errors.
psw.boot = function(Z, M, Y, X, n.boot = 500){
## point
estimates
point.est = psw(Z, M, Y, X)
## bootstrap
standard
errors
n = length(Z)
boot.est = replicate(n.boot , {
id.boot = sample (1:n, n, replace = TRUE)
psw(Z[id.boot], M[id.boot], Y[id.boot], X[id.boot , ])
})
boot.se
= apply(boot.est , 1, sd)
## results
res
= rbind(point.est , boot.se)
rownames(res) = c("est", "se")
colnames(res) = c("tau10", "tau00")
return(res)
}
Revisit the data used in Chapter 21.5. Previously, we assumed exclusion
restriction for the IV analysis. Now, we drop the exclusion restriction but
assume principal ignorability. The results are below.
> jobsdata = read.csv("jobsdata.csv")
> getX
= lm(treat ~ sex + age + marital
+
+ nonwhite + educ + income ,
+
data = jobsdata)
> X = model.matrix(getX)[,
-1]
> Z = jobsdata$treat
> M = jobsdata$comply
> Y = jobsdata$job_seek

<!-- p.386 -->
360
26 Principal Stratification
> table(Z, M)
M
Z
0
1
0 299
0
1 228 372
> psw.boot(Z, M, Y, X)
tau10
tau00
est
0.1694979
-0.09904909
se
0.1042405
0.15612983
The point estimator ˆτ(1, 0) does not differ much from the one based on the
IV analysis. The point estimator ˆτ(0, 0) is close to zero with a large standard
error. In this example, exclusion restriction seems a reasonable assumption.
26.5.3
Extensions
Follmann (2000), Hill et al. (2002), Jo and Stuart (2009), Jo et al. (2011)
and Stuart and Jo (2015) started the literature of using the principal score to
identify causal effects within principal strata. Ding and Lu (2017) provided a
theoretical foundation for this strategy. They proved Theorem 26.2 as well as
a more general version under monotonicity; see Problem 26.2.
26.6
Other methods
To estimate principal stratification average causal effects without the exclu-
sion restriction assumption, Zhang et al. (2009) proposed to use the Normal
mixture models. However, the inference based on the Normal mixture models
can be quite fragile. A strategy is to use additional information to improve
the inference under some restrictions (Ding et al., 2011; Mealli and Pacini,
2013; Mattei et al., 2013; Jiang et al., 2016).
Conceptually, the principal stratification framework works for general M.
A multi-valued M generates many latent principal strata, and a continuous
M generates infinitely many latent principal strata. In those cases, identifying
the probability of the principal strata is non-trivial in the first place let alone
identifying the principal stratification average causal effects. Jiang and Ding
(2021) reviewed some useful strategies.
