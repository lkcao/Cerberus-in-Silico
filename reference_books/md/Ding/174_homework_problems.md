# VI Causal Mechanisms with Post-Treatment Variables > Principal Stratification > Homework problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 387-391. Cite as [Ding/174_homework_problems.md p.N].

<!-- p.387 -->
26.7 Homework problems
361
26.7
Homework problems
26.1
Complete the proof of Theorem 26.2
Prove the result for τ(0, 0) in Theorem 26.2.
26.2
Principal score method under monotonicity
This problem extends Theorem 26.2, with Assumption 26.3 replaced by As-
sumption 26.2 and Assumption 26.4 replaced by Assumption 26.5 below.
Assumption 26.5 (principal ignorability) We have
E{Y (1) | M(1) = 1, M(0) = 0, X} = E{Y (1) | M(1) = 1, M(0) = 1, X}
and
E{Y (0) | M(1) = 1, M(0) = 0, X} = E{Y (0) | M(1) = 0, M(0) = 0, X}.
Theorem 26.3 Under Assumptions 26.1, 26.2 and 26.5,
1.the conditional and marginal principal scores can be identified
by
π(0,0)(X)
=
pr(M = 0 | Z = 1, X),
π(1,1)(X)
=
pr(M = 1 | Z = 0, X),
π(1,0)(X)
=
pr(M = 1 | Z = 1, X) −pr(M = 1 | Z = 0, X).
and
π(0,0)
=
pr(M = 0 | Z = 1),
π(1,1)
=
pr(M = 1 | Z = 0),
π(1,0)
=
pr(M = 1 | Z = 1) −pr(M = 1 | Z = 0)
respectively;
2.the principal stratification average causal effects can be identified
by
τ(1, 0)
=
E

w1,(1,0)(X)Y | Z = 1, M = 1
	
−E

w0,(1,0)(X)Y | Z = 0, M = 0
	
,
τ(0, 0)
=
E(Y | Z = 1, M = 0) −E

w0,(0,0)(X)Y | Z = 0, M = 0
	
,
τ(1, 1)
=
E

w1,(1,1)(X)Y | Z = 1, M = 1
	
−E(Y | Z = 0, M = 1)

<!-- p.388 -->
362
26 Principal Stratification
with
w1,(1,0)(X)
=
π(1,0)(X)
π(1,0)(X) + π(1,1)(X)
.
π(1,0)
π(1,0) + π(1,1)
,
w0,(1,0)(X)
=
π(1,0)(X)
π(1,0)(X) + π(0,0)(X)
.
π(1,0)
π(1,0) + π(0,0)
,
w0,(0,0)(X)
=
π(0,0)(X)
π(1,0)(X) + π(0,0)(X)
.
π(0,0)
π(1,0) + π(0,0)
,
w1,(1,1)(X)
=
π(1,1)(X)
π(1,0)(X) + π(1,1)(X)
.
π(1,1)
π(1,0) + π(1,1)
.
Remark: Based on Theorem 26.3, we can construct weighting estimators.
Theorem 26.3 is Proposition 2 in Ding and Lu (2017), which also provided
more details for the estimation.
26.3
Principal score method in observational studies
This problem extends Theorem 26.2, with Assumption 26.1 replaced by the
ignorability assumption below.
Assumption 26.6 Z
{M(1), M(0), Y (1), Y (0)} | X.
Recall the definition of the propensity score e(X) = pr(Z = 1 | X). We
have the following identification result.
Theorem 26.4 Under Assumptions 26.6, 26.3 and 26.4,
1.the conditional and marginal probabilities of M(1), π(X) =
pr{M(1) = 1 | X} and π = pr{M(1) = 1}, can be identified by
π(X) = pr(M = 1 | Z = 1, X)
and
π = E{pr(M = 1 | Z = 1, X)}
respectively;
2.the principal stratification average causal effects can be identified
by
τ(1, 0) = E
M
π
Z
e(X)Y

−E
π(X)
π
1 −Z
1 −e(X)Y

and
τ(0, 0) = E
1 −M
1 −π
Z
e(X)Y

−E
1 −π(X)
1 −π
1 −Z
1 −e(X)Y

.
Prove Theorem 26.4.

<!-- p.389 -->
26.7 Homework problems
363
26.4
General principal score method
Extend Theorems 26.3 and 26.4 under Assumptions 26.6, 26.2 and 26.5.
Remark: See Jiang et al. (2022).
26.5
Recommended reading
Frangakis and Rubin (2002) proposed the principal stratification framework.
Zhang and Rubin (2003) derived large-sample bounds on the survivor average
causal effect. Jiang and Ding (2021) reviewed various strategies to identify
the causal effects within principal strata. Jiang et al. (2022) gave a unified
discussion of this strategy for observational studies and proposed multiply
robust estimators for causal effects within principal strata.

<!-- p.390 -->

<!-- p.391 -->
27
Mediation Analysis: Natural Direct and
Indirect Effects
With an intermediate variable M between the treatment Z and outcome Y ,
the causal effects within principal strata defined by U = {M(1), M(0)} can
assess the treatment effect heterogeneity across latent groups U. When M
is indeed on the causal pathway from Z to Y , causal effects within some
principal strata, τ(1, 1) and τ(0, 0), can give information about the direct
effect of Z on Y . However, these direct effects are only for two latent groups.
The causal effects within the other two principal strata, τ(1, 0) and τ(0, 1),
contain both direct and indirect effects. Fundamentally, principal stratification
does not provide any information about the indirect effect of Z on Y through
M because it does not even assume that M can be intervened.
In the above discussion, I use the notions of “direct effect” and “indirect
effect” in a casual way. When M lies on the pathway from Z to Y , researchers
often want to assess the extent to which the effect of Z on Y is through M
and the extent to which the effect is through other pathways. This is called
mediation analysis. It is the topic of this chapter.
27.1
Motivating Examples
In mediation analysis, we have a treatment Z, an outcome Y , a mediator M,
and some background covariates X. Figure 27.1 illustrates their relationship.
Below we give some concrete examples.
X
x

'
Z
/
7
M
/ Y
FIGURE 27.1: Causal diagram for mediation analysis
365
