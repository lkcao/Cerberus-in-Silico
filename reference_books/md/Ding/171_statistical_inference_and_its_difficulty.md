# VI Causal Mechanisms with Post-Treatment Variables > Principal Stratification > Statistical Inference and Its Difficulty

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 379-383. Cite as [Ding/171_statistical_inference_and_its_difficulty.md p.N].

<!-- p.379 -->
26.4 Statistical Inference and Its Difficulty
353
It is called the survivor average causal effect (Rubin, 2006a). It is the aver-
age causal effect of the treatment on the outcome for those units who survive
regardless of the treatment status.
Example 26.3 (unemployment) The unemployment problem is isomor-
phic to the truncation-by-death problem because the wage is well-defined only
if the unit is employed in the first place. Therefore, the only well-defined sub-
group effect is (26.4), the employed average causal effect. Previously, Heckman
(1979) proposed a model, now called the Heckman Selection Model, to deal with
unemployment in modeling the wage, viewing the wages of those unemployed
as missing values2. However, Zhang and Rubin (2003) and Zhang et al. (2009)
argued that τ(1, 1) is a more meaningful quantity under the potential outcomes
framework.
Example 26.4 (surrogate endpoint) Intuitively, we want to assess the ef-
fect of the treatment on the outcome via the effect of the treatment on the
surrogate endpoint. Therefore, a good surrogate endpoint should satisfy two
conditions: first, if the treatment does not affect the surrogate, then it does
not affect the outcome either; second, if the treatment affects the surrogate,
then it affects the outcome too. The first condition is called the “causal ne-
cessity” by Frangakis and Rubin (2002), and the second condition is called
the “causal sufficiency” by Gilbert and Hudgens (2008). Based on (26.3) for
a binary surrogate endpoint, causal necessity requires that τ(1, 1) and τ(0, 0)
are zero, and causal sufficiency requires that τ(1, 0) and τ(0, 1) are not zero.
26.4
Statistical Inference and Its Difficulty
In Example 26.1, if we have randomization, monotonicity, and exclusion re-
striction, then we can identify the complier average causal effect τ(1, 0). This
is the key result derived in Chapter 21.
However, in other examples, we cannot impose the exclusion restriction
assumption. For instance, τ(1, 1) is the main parameter of interest in Examples
26.2 and 26.3, and τ(1, 1) and τ(0, 0) are both of interest in Example 26.4.
2Heckman won the Nobel prize of economics in 2000 “for his development of theory
and methods for analyzing selective samples.” His model contains two stages. First, the
employment status is determined by a latent linear model
Mi = 1(XT
i β + ui ≥0).
Second, the latent log wage is determined by a linear model
Y ∗
i = WT
i γ + vi
and Y ∗
i is observed as Yi only if Mi = 1. In his two-stage model, the covariates Xi and Wi
may differ, and the errors (ui, vi) are correlated bivariate Normal.

<!-- p.380 -->
354
26 Principal Stratification
Without the exclusion restriction assumption, it is very challenging to identify
the principal stratification average causal effect. Sometimes, we cannot even
impose the monotonicity assumption, and thus cannot identify the proportions
of the latent strata in the first place.
26.4.1
Special case: truncation by death with binary out-
come
I use the simple setting with a binary treatment, binary survival status, and
binary outcome to illustrate the idea and especially the difficulty of statistical
inference based on principal stratification.
In addition to Assumption 26.1, we impose the monotonicity.
Assumption 26.2 (monotonicity) M(1) ≥M(0).
Theorem 22.1 demonstrates that under Assumptions 26.1 and 26.2, we can
identify the proportions of the three latent strata by
π(1,1)
=
pr(M = 1 | Z = 0),
π(0,0)
=
pr(M = 0 | Z = 1),
π(1,0)
=
pr(M = 1 | Z = 1) −pr(M = 1 | Z = 0).
Our goal is to identify the survivor average causal effect τ(1, 1). First, we
can easily identify E{Y (0) | M(1) = 1, M(0) = 1} because the observed group
(Z = 0, M = 1) consists of only survivors:
E{Y (0) | M(1) = 1, M(0) = 1} = E(Y | Z = 0, M = 1).
The key is then to identify E{Y (1) | M(1) = 1, M(0) = 1}. The observed
group (Z = 1, M = 1) is a mixture of two strata (1, 1) and (1, 0), therefore we
have
E(Y | Z = 1, M = 1)
=
π(1,1)
π(1,1) + π(1,0)
E{Y (1) | M(1) = 1, M(0) = 1}
+
π(1,0)
π(1,1) + π(1,0)
E{Y (1) | M(1) = 1, M(0) = 0}.
(26.5)
We have two unknown parameters but only one equation in (26.5). So we can-
not uniquely determine E{Y (1) | M(1) = 1, M(0) = 1} from the above equa-
tion (26.5). Nevertheless, (26.5) contains some information about the quantity
of interest. That is, E{Y (1) | M(1) = 1, M(0) = 1} is partially identified by
Definition 18.1.
For a binary outcome Y , we know that E{Y (1) | M(1) = 1, M(0) = 0} is
bounded between 0 and 1, and consequently, E{Y (1) | M(1) = 1, M(0) = 1}

<!-- p.381 -->
26.4 Statistical Inference and Its Difficulty
355
is bounded between the solutions to the following two equations:
E(Y | Z = 1, M = 1)
=
π(1,1)
π(1,1) + π(1,0)
E{Y (1) | M(1) = 1, M(0) = 1}
+
π(1,0)
π(1,1) + π(1,0)
and
E(Y | Z = 1, M = 1) =
π(1,1)
π(1,1) + π(1,0)
E{Y (1) | M(1) = 1, M(0) = 1}.
Therefore, E{Y (1) | M(1) = 1, M(0) = 1} has lower bound
{π(1,1) + π(1,0)}E(Y | Z = 1, M = 1) −π(1,0)
π(1,1)
,
and upper bound
{π(1,1) + π(1,0)}E(Y | Z = 1, M = 1)
π(1,1)
.
We can then derive the bounds on τ(1, 1), summarized in Theorem 26.1 below.
Theorem 26.1 Under Assumptions 26.1 and 26.2 with a binary Y , we have
{π(1,1) + π(1,0)}E(Y | Z = 1, M = 1) −π(1,0)
π(1,1)
−E(Y | Z = 0, M = 1)
≤
τ(1, 1)
≤
{π(1,1) + π(1,0)}E(Y | Z = 1, M = 1)
π(1,1)
−E(Y | Z = 0, M = 1).
We can use Imbens and Manski (2004)’s confidence interval for τ(1, 1)
which involves two steps: first, we obtain the estimated lower and upper
bounds [ˆl, ˆu] with estimated standard errors (sel, seu); second, we construct
the confidence interval as [ˆl −z1−αsel, ˆu + z1−αseu], where z1−α is the 1 −α
quantile of the standard Normal distribution. The validity of Imbens and
Manski (2004)’s confidence interval relies on some regularity conditions. In
most truncation by death problems, those conditions hold because the lower
and upper bounds are quite different, and they are bounded away from the
extreme values −1 and 1. I omit the technical details here.
To summarize, this is a challenging problem since we cannot identify the
parameter based on the observed data even with an infinite sample size. We
can derive large-sample bounds for τ(1, 1) but the statistical inference based
on the bounds is not standard. If we do not have monotonicity, the large-
sample bounds have even more complex forms; see Zhang and Rubin (2003)
and Jiang et al. (2016, Appendix A).

<!-- p.382 -->
356
26 Principal Stratification
TABLE 26.1: Data truncated by death with * indicating the outcomes for
dead patients
Treatment Z = 1
Y = 1
Y = 0
total
M = 1
54
268
322
M = 0
*
*
109
Control Z = 0
Y = 1
Y = 0
total
M = 1
59
218
277
M = 0
*
*
152
26.4.2
An application
I use the data in Yang and Small (2016) from the Acute Respiratory Dis-
tress Syndrome Network study which involves 861 patients with lung injury
and acute respiratory distress syndrome. Patients were randomized to receive
mechanical ventilation with either lower tidal volumes or traditional tidal vol-
umes. The outcome is the binary indicator for whether patients could breathe
without assistance by day 28. Table 26.1 summarizes the observed data.
We first obtain the point estimators of the latent strata:
ˆπ(1,1)
=
277
277 + 152 = 0.646,
ˆπ(0,0)
=
109
109 + 322 = 0.253,
ˆπ(1,0)
=
1 −0.646 −0.253 = 0.101.
The sample means of the outcome for surviving patients are
ˆE(Y | Z = 1, M = 1)
=
54
302 = 0.168,
ˆE(Y | Z = 0, M = 1)
=
59
277 = 0.213.
The estimates for the bounds on E{Y (1) | M(1) = 1, M(0) = 1} are
(0.646 + 0.101) × 0.168 −0.101
0.101
, (0.646 + 0.101) × 0.168
0.101

= [0.037, 0.194],
so the bounds on τ(1, 1) are
[0.037 −0.213, 0.194 −0.213] = [−0.176, −0.019].
Incorporating the sampling uncertainty based on the bootstrap, the confidence
interval based on Imbens and Manski (2004)’s method is [−0.267, 0.039], which
covers 0.
26.4.3
Extensions
Zhang and Rubin (2003) started the literature of large-sample bounds. Imai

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
