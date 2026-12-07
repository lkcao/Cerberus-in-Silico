# V Instrumental variables > Disentangle Mixture Distributions and Instrumental Variable Inequalities > Homework problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 334-341. Cite as [Ding/144_homework_problems.md p.N].

<!-- p.334 -->
30822 Disentangle Mixture Distributions and Instrumental Variable Inequalities
TABLE 22.2: Binary data and IV inequalities
(a) Investigators et al. (2014)’s study
Z = 1
Z = 0
D = 1
D = 0
D = 1
D = 0
Y = 1
107
68
24
131
Y = 0
42
42
8
79
(b) Hirano et al. (2000)’s study
Z = 1
Z = 0
D = 1
D = 0
D = 1
D = 0
Y = 1
31
85
30
99
Y = 0
424
944
237
1041
22.4
Homework problems
22.1
More detailed data analysis
Examples 22.1 and 22.2 ignored the uncertainty in the estimates. Calculate
the confidence intervals for the true parameters.
22.2
Risk ratio for compliers
With a binary outcome, we can define the risk ratio for compliers as
rrc = pr{Y (1) = 1 | U = c}
pr{Y (0) = 1 | U = c}.
Show that under Assumptions 21.1–21.3, we can identify it by
rrc =
E(DY | Z = 1) −E(DY | Z = 0)
E{(D −1)Y | Z = 1} −E{(D −1)Y | Z = 0}.
Remark: Using Theorem 22.1, we can identify any comparisons between
E{Y (1) | U = c} and E{Y (0) | U = c}.
22.3
Disentangle the mixtures: distributional results
This problem extends Theorem 22.1. Define
fzu(y) = pr{Y (z) = y | U = u},
(z = 0, 1; u = a, n, c)
as the density of Y (z) for latent stratum U = u, and define
gzd(y) = pr(Y = y | Z = z, D = d)

<!-- p.335 -->
22.4 Homework problems
309
as the density of the outcome within the observed group (Z = z, D = d).
Exclusion restriction implies that f1n(y) = f0n(y) and f1a(y) = f0a(y). Let
fn(y) and fa(y) denote them, respectively.
Prove Theorem 22.3 below.
Theorem 22.3 Under Assumptions 21.1–21.3, we can identify the type-
specific densities of the potential outcomes by
fn(y)
=
g10(y),
fa(y)
=
g01(y),
f1c(y)
=
π−1
c {pr(D = 1 | Z = 1)g11(y) −pr(D = 1 | Z = 0)g01(y)},
f0c(y)
=
π−1
c {pr(D = 0 | Z = 0)g00(y) −pr(D = 0 | Z = 1)g10(y)}.
22.4
Alternative form of Theorem 22.2
The inequalities in (22.1) can be re-written as
pr(D = 1, Y = y | Z = 1)
≥
pr(D = 1, Y = y | Z = 0),
pr(D = 0, Y = y | Z = 0)
≥
pr(D = 0, Y = y | Z = 1)
for both y = 0, 1.
22.5
IV inequalities for a general outcome
For a general outcome Y , show that Assumptions 21.1–21.3 imply
pr(D = 1, Y ≥y | Z = 1)
≥
pr(D = 1, Y ≥y | Z = 0),
pr(D = 1, Y < y | Z = 1)
≥
pr(D = 1, Y < y | Z = 0),
pr(D = 0, Y ≥y | Z = 0)
≥
pr(D = 0, Y ≥y | Z = 1),
pr(D = 0, Y < y | Z = 0)
≥
pr(D = 0, Y < y | Z = 1)
for all y.
Remark: Imbens and Rubin (1997) and Kitagawa (2015) discussed similar
results. We can test the first inequality based on an analog of the Kolmogorov–
Smirnov statistic:
KS1 = max
y

Pn
i=1 ZiDi1(Yi ≤y)
Pn
i=1 ZiDi
−
Pn
i=1(1 −Zi)Di1(Yi ≤y)
Pn
i=1(1 −Zi)Di
.
22.6
Example for the IV inequalities
Give an example in which all the IV inequalities hold and another example in
which not all the IV inequalities hold. You need to specify the joint distribution
of (Z, D, Y ) with binary variables.

<!-- p.336 -->
31022 Disentangle Mixture Distributions and Instrumental Variable Inequalities
22.7
Violations of the key assumptions
Theorem 21.1 relies on randomization, monotonicity, and exclusion restriction.
The latter two are not testable even in randomized experiments. When they
are violated, the IV estimator no longer identifies the CACE. This problem
gives two cases below, which are restatements of Propositions 2 and 3 in
Angrist et al. (1996). Recall πu = pr(U = u) and τu = E{Y (1)−Y (0) | U = u}
for u = a, n, c, d.
Theorem 22.4 (a) Under Assumptions 21.1 and 21.2 without the exclusion
restriction, we have
E(Y | Z = 1) −E(Y | Z = 0)
E(D | Z = 1) −E(D | Z = 0) −τc = πaτa + πnτn
πc
.
(b) Under Assumptions 21.1 and 21.3 without the monotonicity, we have
E(Y | Z = 1) −E(Y | Z = 0)
E(D | Z = 1) −E(D | Z = 0) −τc = πd(τc + τd)
πc −πd
.
Prove Theorem 22.4.
22.8
Problems of other analyses
In the process of deriving the IV inequalities in Section 22.1, we disentangled
the mixture distributions by identifying the proportions of the latent strata as
well as the conditional means of their potential outcomes. These results help
to understand the drawbacks of other seemingly reasonable analyses. I review
three estimators below and suppose Assumptions 21.1–21.3 hold.
1.
The as-treated analysis compares the means of the outcomes among
units receiving the treatment and control, yielding
τat = E(Y | D = 1) −E(Y | D = 0).
Show that
τat = πaµa + pr(Z = 1)πcµ1c
pr(D = 1)
−πnµn + pr(Z = 0)πcµ0c
pr(D = 0)
.
2.
The per-protocol analysis compares the units that comply with the
treatment assigned in treatment and control groups, yielding
τpp = E(Y | Z = 1, D = 1) −E(Y | Z = 0, D = 0).
Show that
τpp = πaµa + πcµ1c
πa + πc
−πnµn + πcµ0c
πn + πc
.

<!-- p.337 -->
22.4 Homework problems
311
3.
We may also want to compare the outcomes among units receiving
the treatment and control, conditioning on their treatment assign-
ment, yielding
τZ=1
=
E(Y | Z = 1, D = 1) −E(Y | Z = 1, D = 0),
τZ=0
=
E(Y | Z = 0, D = 1) −E(Y | Z = 0, D = 0).
Show that they reduce to
τZ=1 = πaµa + πcµ1c
πa + πc
−µn,
τZ=0 = µa −πnµn + πcµ0c
πn + πc
.
22.9
Bounds on the average causal effect on the whole population
Extend the discussion in Section 22.1 based on the notation in Section 21.6.
With the potential outcome Y (d), define the average causal effect of the treat-
ment received on the outcome as
δ = E{Y (d = 1) −Y (d = 0)},
and modify the definition of µzu as
mdu = E{Y (d) | U = u},
(z = 0, 1; u = a, n, c)
due to the change of the notation. They satisfy
δ =
X
u=a,n,c
πu(m1u −m0u).
Section 22.1 identifies πa, πn, πc, m1a = µ1a, m0n = µ0n, m1c = µ1c and
m0c = µ0c. But the data do not contain any information about m0a and m1n.
Therefore, we cannot identify δ. With a bounded outcome, we can bound δ.
Theorem 22.5 Under Assumptions 21.2–21.4 with a bounded outcome in
[y, y], we have δ ≤δ ≤δ, where
δ = δ′ −ypr(D = 1 | Z = 0) + ypr(D = 0 | Z = 1)
and
δ = δ′ −ypr(D = 1 | Z = 0) + ypr(D = 0 | Z = 1)
with δ′ = E(DY | Z = 1) −E(Y −DY | Z = 0).
Prove Theorem 22.5.
Remark: In the special case with a binary outcome, the bounds simplify
to
δ = E(DY | Z = 1) −E(D + Y −DY | Z = 0)
and
δ = E(DY + 1 −D | Z = 1) −E(Y −DY | Z = 0).

<!-- p.338 -->
31222 Disentangle Mixture Distributions and Instrumental Variable Inequalities
22.10
One-sided noncompliance and statistical inference
Consider a randomized encouragement design where the units assigned to the
control have no access to the treatment. For unit i, let Zi be the binary treat-
ment assigned, Di be the binary treatment received, and Yi be the outcome
of interest. One-sided noncompliance happens when
Zi = 0 =⇒Di = 0
(i = 1, . . . , n).
Suppose that Assumption 21.1 holds.
1. Does monotonicity Assumption 21.2 hold in this case? How many
latent strata defined by {Di(1), Di(0)} are there in this problem?
How do we identify their proportions by the observed data distri-
bution?
2. State the assumption of exclusion restriction. Under exclusion re-
striction, show that E{Y (z) | U = u} can be identified by the ob-
served data distributions. Give the formulas for all possible values
of z and u. How do we identify the CACE in this case?
3. If we observe pretreatment covariates Xi for all units i, how do we
use the covariate information to improve the estimation efficiency
of the CACE?
4. Under Assumption 21.1, the exclusion restriction Assumption 21.3
has testable implications, which are the IV inequalities for one-sided
noncompliance. State the IV inequalities.
5. Sommer and Zeger (1991) provided the following dataset:
Z = 1
Z = 0
D = 1
D = 0
D = 1
D = 0
Y = 1
9663
2385
0
11514
Y = 0
12
34
0
74
The treatment assigned Z is whether or not the child was assigned
to the vitamin A supplement, the treatment received indicator D
is whether or not the child received the vitamin A supplement, and
the binary outcome Y is the survival indicator. The original RCT
was conducted in Indonesia. Re-analyze the data.
Remark: Bloom (1984) first discussed one-sided noncompliance and pro-
posed the estimator ˆτc = ˆτY /ˆτD, which is sometimes called the Bloom esti-
mator. Bloom (1984)’s notation is different from this chapter.
22.11
One-sided noncompliance with partial adherence
Sanders and Karim (2021, Table 3) reported the following data from an RCT
aiming to estimate the efficacy of smoking cessation interventions among in-
dividuals with psychotic disorders.

<!-- p.339 -->
22.4 Homework problems
313
group assigned
treatment received
group size
# positive outcomes
Control
None
151
25
Treatment
None
35
7
Treatment
Partial
42
17
Treatment
Full
70
40
Three tiers of treatment received are defined as follows: “full” treatment
corresponds to attending all 8 treatment sessions, “partial” corresponds to
attending 5 to 7 sessions, and “none” corresponds to < 5 sessions. The outcome
is defined as the binary indicator of smoking reduction of 50% or greater
relative to baseline, measured at three months.
In this problem, the treatment assignment Z is binary but the treatment
received D takes three values 0, 0.5, 1 for “none”, “partial”, and “full.” The
three-leveled D causes complications, but it can only be 0 under the control
assignment. How many latent strata U = {D(1), D(0)} do we have in this
problem? Can we identify their proportions?
How do we extend the exclusion restriction to this problem? What can be
the causal effects of interest? Can we identify them?
Analyze the data based on the questions above.
22.12
Recommended reading
Balke and Pearl (1997) derived more general IV inequalities.

<!-- p.340 -->

<!-- p.341 -->
23
An Econometric Perspective of the
Instrumental Variable
Chapters 21 and 22 discuss the IV method from the experimental perspective.
Figure 23.1 illustrates the intuition behind the discussion.
U
~

Z
/ D
/ Y
FIGURE 23.1: Causal diagram for IV
In an encouragement design with noncompliance, Z is randomized, so it
is independent of the confounder U between the treatment received D and
the outcome Y . Importantly, the treatment assignment Z does not have any
direct effect on the outcome Y . It acts as an IV for the treatment received D
in the sense that it affects the outcome Y only through the treatment received
D. This IV is generated by the experimenter.
In many applications, randomization is infeasible. Then how can we draw
causal inference in the presence of unmeasured confounding between the treat-
ment D and outcome Y ? A clever idea from econometrics is to find natural
experiments to mimic the setting of encouragement designs. To identify the
causal effect of D on Y with unmeasured confounding, we can find another
variable Z that satisfies the assumptions of the diagram in Figure 23.1. The
variable Z must satisfy the following conditions:
1.
it should be close to being randomized so that it is independent of
the unmeasured confounding U;
2.
it should change the distribution of D;
3.
it should affect the outcome Y only indirectly through D but not
directly.
If all these conditions hold, then Z is a valid IV for estimating the effect of D
on Y .
This chapter will provide the traditional econometrics perspective on IV.
It is based on linear regression. Imbens and Angrist (1994) and Angrist et al.
(1996) made a fundamental contribution by clarifying the connection between
315
