# V Instrumental variables > An Experimental Perspective of the Instrumental Variable > Latent Compliance Status and Effects

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 308-313. Cite as [Ding/134_latent_compliance_status_and_effects.md p.N].

<!-- p.308 -->
282
21 An Experimental Perspective of the Instrumental Variable
For notational simplicity, we assume {Zi, Di(1), Di(0), Yi(1), Yi(0)}n
i=1
IID
∼
{Z, D(1), D(0), Y (1), Y (0)} and sometimes drop the subscript i when it should
not cause confusions.
We start with the CRE.
Assumption 21.1 (randomization) Z
{D(1), D(0), Y (1), Y (0)}.
Randomization allows for the identification of the average causal effects
on D and Y :
τD = E{D(1) −D(0)} = E(D | Z = 1) −E(D | Z = 0)
and
τY = E{Y (1) −Y (0)} = E(Y | Z = 1) −E(Y | Z = 0).
We can use simple difference-in-means estimators ˆτD and ˆτY to estimate τD
and τY , respectively.
Reporting the estimate ˆτY with the associated standard error is called
the intention-to-treat (ITT) analysis. It estimates the effect of the treatment
assignment on the outcome, and the CRE in Assumption 21.1 justifies this
analysis. However, it may not answer the scientific question, that is, the causal
effect of the treatment received on the outcome.
21.2
Latent Compliance Status and Effects
21.2.1
Nonparametric identification
Following Imbens and Angrist (1994) and Angrist et al. (1996), we stratify
the population based on the joint potential values of Ui = {Di(1), Di(0)}.
Because D is binary, we have four possible combinations:
Ui =







a,
if Di(1) = 1 and Di(0) = 1;
c,
if Di(1) = 1 and Di(0) = 0;
d,
if Di(1) = 0 and Di(0) = 1;
n,
if Di(1) = 0 and Di(0) = 0,
where “a” is for “always taker,” “c” is for “complier,” “d” is for “defier,”
and “n” is for “never taker.” Because we cannot observe Di(1) and Di(0)
simultaneously, Ui is a latent variable for the compliance behavior of unit i.
Based on U, we can use the law of total probability to decompose the
average causal effect on Y into four terms:
τY
=
E{Y (1) −Y (0) | U = a}pr(U = a)
+E{Y (1) −Y (0) | U = c}pr(U = c)
+E{Y (1) −Y (0) | U = d}pr(U = d)
+E{Y (1) −Y (0) | U = n}pr(U = n).
(21.1)

<!-- p.309 -->
21.2 Latent Compliance Status and Effects
283
Therefore, τY is a weighted average of four latent subgroup effects. We will
look into more details of the latent groups below.
Assumption 21.2 below restricts the third term in (21.1) to be zero.
Assumption 21.2 (monotonicity) pr(Ui = d) = 0 or Di(1) ≥Di(0) for
all i, that is, there are no defiers.
Assumption 21.2 holds automatically with one-sided noncompliance when
the units assigned to the control arm have no access to the treatment, i.e.,
Di(0) = 0 for all units. Under randomization, Assumption 21.2 has a testable
implication that
pr(D = 1 | Z = 1) ≥pr(D = 1 | Z = 0).
(21.2)
But Assumption 21.2 is much stronger than the inequality (21.2). The former
restricts Di(1) and Di(0) at the individual level whereas the latter restricts
them only on average. Nevertheless, when the testable implication (21.2)
holds, we cannot use the observed data to refute Assumption 21.2.
Assumption 21.3 below restricts the first and last terms in (21.1) to be
zero based on the mechanism of the treatment assignment on the outcome
through only the treatment received.
Assumption 21.3 (exclusion restriction) Yi(1) = Yi(0) for always takers
with Ui = a and never takers with Ui = n.
As equivalent statement of Assumption 21.3 is that Di(1) = Di(0) must
imply Yi(1) = Yi(0) for all i. It requires that the treatment assignment affects
the outcome only if it affects the treatment received. In double-blind RCTs2,
it is biologically plausible because the outcome only depends on the actual
treatment received. That is, if the treatment assignment does not change the
treatment received, it does not change the outcome either. It can be violated
if the treatment assignment has direct effects3 on the outcome, not through
the treatment received. For example, some RCTs are not double-blinded, and
the treatment assignment can have some unknown pathways to the outcome.
Under Assumptions 21.2 and 21.3, the decomposition (21.1) only has the
second term :
τY = E{Y (1) −Y (0) | U = c}pr(U = c).
(21.3)
2In general, it is better to blind the experiment to avoid various biases arising from
placebo effects, patients’ expectations, etc. In double-blind RCTs, both doctors and patients
do not know the treatment; in single-blind RCTs, the patients do not know the treatment
but the doctors know. Sometimes, it is impossible to conduct double or even single-blind
trials; those trials are called open trials.
3I use “direct effects” informally here. See more detailed discussion of the concept in
Chapters 27 and 28 later.

<!-- p.310 -->
284
21 An Experimental Perspective of the Instrumental Variable
Similarly, we can decompose the average causal effect on D into four terms:
τD
=
E{D(1) −D(0) | U = a}pr(U = a)
+E{D(1) −D(0) | U = c}pr(U = c)
+E{D(1) −D(0) | U = d}pr(U = d)
+E{D(1) −D(0) | U = n}pr(U = n)
=
0 × pr(U = a) + 1 × pr(U = c) + (−1) × pr(U = d) + 0 × pr(U = n),
which, under Assumption 21.2, reduces to
τD = pr(U = c).
(21.4)
By (21.4), the proportion of the compliers πc = pr(U = c) equals the average
causal effect of the treatment assigned on D, an identifiable quantity under
the CRE. Although we do not know all the compliers based on the observed
data, we can identify their proportion in the whole population based on (21.4).
Combining (21.3) and (21.4), we have the following result.
Theorem 21.1 Under Assumptions 21.2–21.3, we have
E{Y (1) −Y (0) | U = c} = τY
τD
if τD ̸= 0.
Following Imbens and Angrist (1994) and Angrist et al. (1996), we define
a new causal effect below.
Definition 21.1 (CACE or LATE) Define
τc = E{Y (1) −Y (0) | U = c}
as the “complier average causal effect (CACE)” or the “local average treatment
effect (LATE)”. It has alternative forms:
τc
=
E{Y (1) −Y (0) | D(1) = 1, D(0) = 0}
=
E{Y (1) −Y (0) | D(1) > D(0)}.
The CACE is the average causal effect of Z on Y among compliers with
D(1) = 1, D(0) = 0, or, equivalently, units with D(1) > D(0) under the
monotonicity. Based on Definition 21.1, we can rewrite Theorem 21.1 as
τc = τY
τD
,
that is, the CACE or LATE equals the ratio of the average causal effects on Y
over that on D. Under Assumption 21.1, we further identify the CACE below.

<!-- p.311 -->
21.2 Latent Compliance Status and Effects
285
Corollary 21.1 Under Assumptions 21.1–21.3, we have
τc = E(Y | Z = 1) −E(Y | Z = 0)
E(D | Z = 1) −E(D | Z = 0).
Therefore, under CRE, monotonicity, and exclusion restriction, we can
nonparametrically identify the CACE as the ratio of the difference in means
of the outcome over the difference in means of the treatment received.
21.2.2
Estimation
Based on Corollary 21.1, we can estimate τc by a simple ratio
ˆτc = ˆτY
ˆτD
,
which is called the Wald estimator (Wald, 1940) or the IV estimator. In the
above discussion, Z acts as the IV for D.
We can obtain the variance estimator based on the following heuristics
(see Example A.3):
ˆτc −τc = (ˆτY −τcˆτD)/ˆτD ≈(ˆτY −τcˆτD)/τD = ˆτA/τD,
where ˆτA is the difference-in-means of the adjusted outcome Ai = Yi −τcDi.
So the asymptotic variance of ˆτc is close to the variance of ˆτA divided by τ 2
D.
The variance estimation proceeds in the following steps:
1.
obtain the adjusted outcomes ˆAi = Yi −ˆτcDi (i = 1, . . . , n);
2.
obtain the Neyman-type variance estimate based on the adjusted
outcomes:
ˆV ˆ
A =
ˆS2
ˆ
A(1)
n1
+
ˆS2
ˆ
A(0)
n0
,
where ˆS2
ˆ
A(1) and ˆS2
ˆ
A(0) are the sample variances of the ˆAi’s under
the treatment and control, respectively;
3.
obtain the final variance estimator ˆV ˆ
A/ˆτ 2
D.
See Problem 21.2 for the justification of the above variance estimator.
Alternatively, we can also use the bootstrap to approximate the variance of ˆτc.
The following functions can calculate the point estimator ˆτc and the standard
error with the formula ˆV ˆ
A and the bootstrap.
## IV point
estimator
IV_Wald = function(Z, D, Y)
{
tau_D = mean(D[Z==1]) - mean(D[Z==0])
tau_Y = mean(Y[Z==1]) - mean(Y[Z==0])
CACE
= tau_Y/tau_D

<!-- p.312 -->
286
21 An Experimental Perspective of the Instrumental Variable
c(tau_D, tau_Y, CACE)
}
## IV se via the delta
method
IV_Wald_delta = function(Z, D, Y)
{
est
= IV_Wald(Z, D, Y)
AdjustedY
= Y - D*est [3]
VarAdj
= var(AdjustedY[Z==1])/sum(Z) +
var(AdjustedY[Z==0])/sum(1 - Z)
c(est[3], sqrt(VarAdj)/abs(est [1]))
}
##IV se via the
bootstrap
IV_Wald_bootstrap = function(Z, D, Y, n.boot = 200)
{
est
= IV_Wald(Z, D, Y)
CACEboot
= replicate(n.boot , {
id.boot = sample (1: length(Z), replace = TRUE)
IV_Wald(Z[id.boot], D[id.boot], Y[id.boot ])[3]
})
c(est[3], sd(CACEboot ))
}
Under the null hypothesis that τc = 0, we can approximate the variance by
ˆVY /ˆτ 2
D, where ˆVY is the Neyman-type variance estimate for the difference in
means of Y . This variance estimator is inconsistent if the true τc is not zero.
Therefore, it works for testing but not for estimation. Nevertheless, it gives
insights for the ITT estimator and the Wald estimator. The ITT estimator
ˆτY has estimated standard error
p ˆVY . The Wald estimator ˆτY /ˆτD essentially
equals the ITT estimator multiplied by 1/ˆτD > 1, which is larger in magnitude
but at the same time, its estimated standard error increases by the same factor.
Based on the variance estimators ˆVY and ˆVY /ˆτ 2
D, the confidence intervals for
τY and τc are
ˆτY ± z1−α/2
q
ˆVY
and
ˆτY /ˆτD ± z1−α/2
q
ˆVY /ˆτD =

ˆτY ± z1−α/2
q
ˆVY

/ˆτD
respectively, where z1−α/2 is the 1−α/2 upper quantile of the standard Normal
random variable. These confidence intervals give the same qualitative conclu-
sions since they will both cover zero or not. In some sense, the IV analysis
provides the same qualitative information as the ITT analysis of Y although
it involves more complicated procedures.

<!-- p.313 -->
21.3 Covariates
287
21.3
Covariates
21.3.1
Covariate adjustment in the CRE
We now consider completely randomized experiments with covariates and as-
sume
Z
{D(1), D(0), Y (1), Y (0), X}.
With covariates X, we can obtain Lin (2013)’s estimators ˆτD,L and ˆτY,L for
both D and Y , resulting in ˆτc,L = ˆτY,L/ˆτD,L. We can approximate the asymp-
totic variance of ˆτc,L using the bootstrap. The following functions can calculate
the point estimator ˆτc,Lp and the standard error based on the bootstrap.
## covariate
adjustment in IV analysis
IV_Lin = function(Z, D, Y, X)
{
X
= scale(as.matrix(X))
tau_D = lm(D ~ Z + X + Z*X)$coef [2]
tau_Y = lm(Y ~ Z + X + Z*X)$coef [2]
CACE
= tau_Y/tau_D
c(tau_D, tau_Y, CACE)
}
##IV_adj se via the
bootstrap
IV_Lin_bootstrap = function(Z, D, Y, X, n.boot = 200)
{
X
= scale(as.matrix(X))
est
= IV_Lin(Z, D, Y, X)
CACEboot
= replicate(n.boot , {
id.boot = sample (1: length(Z), replace = TRUE)
IV_Lin(Z[id.boot], D[id.boot], Y[id.boot], X[id.boot , ])[3]
})
c(est[3], sd(CACEboot ))
}
21.3.2
Covariates in conditional randomization or uncon-
founded observational studies
If randomization holds conditionally, i.e.,
Z
{D(1), D(0), Y (1), Y (0)} | X,
then we must adjust for covariates to avoid bias. The analysis is also straight-
forward since we already have discussed many estimators in Part III for esti-
mating the effects of Z on D and Y , respectively. We can just use them in the
