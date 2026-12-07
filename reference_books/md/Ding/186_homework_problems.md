# VI Causal Mechanisms with Post-Treatment Variables > Controlled Direct Effect > Homework problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 410-413. Cite as [Ding/186_homework_problems.md p.N].

<!-- p.410 -->
384
28 Controlled Direct Effect
TABLE 28.1: Causal frameworks for intermediate variables
chapter
framework
direct effect
indirect effect
26
principal stratification
τ(1, 1), τ(0, 0)
?
27
mediation analysis
nde
nie
28
controlled direct effect
cde(m)
?
and cross-world independence. The principal stratification and controlled di-
rect effect frameworks cannot define indirect effects but they do not involve
nested potential outcomes and cross-world independence. Moreover, the prin-
cipal stratification framework does not necessarily require that M lies on the
causal pathway from the treatment to the outcome. However, its identifica-
tion and estimation involves disentangling mixture distributions, which is a
nontrivial task in statistics.
28.4
Homework problems
28.1
cde and nde
Show that under cross-world independence Y (z, m)
M(z′) | X for all z, z′
and m, the conditional controlled direct effect cde(m | x) = E{Y (1, m) −
Y (0, m) | X = x} and the conditional natural direct effect nde(x) =
E{Y (1, M0) −Y (0, M0) | X = x} have the following relationship:
nde(x) =
X
m
cde(m | x)pr(M0 = m | X = x)
for a discrete M. Without the cross-world independence, does this relationship
still hold in general?
28.2
Observational studies with a multi-valued treatment
Theorem 28.1 is a special case of the following theorem for unconfounded
observational studies with multiple treatment levels (Imai and Van Dyk, 2004;
Cattaneo, 2010). Below, I state the general problem and theorem.
Consider an observational study with a multi-valued treatment Z ∈
{1, . . . , K}, covariates X, and outcome Y . Unit i has K potential outcomes
Yi(1), . . . , Yi(K) corresponding to the K treatment levels. In general, we can
define causal effect in terms of contrasts of the potential outcomes:
τC =
K
X
k=1
CkE{Y (k)}

<!-- p.411 -->
28.4 Homework problems
385
where PK
k=1 Ck = 0. The canonical choice of the pairwise comparison
τk,k′ = E{Y (k) −Y (k′)}.
Therefore, the key is to identify and estimate the means of the potential out-
comes µk = E{Y (k)} under the ignorability and overlap assumptions below
based on IID data of (Zi, Xi, Yi)n
i=1.
Assumption 28.2 Z
{Y (1), . . . , Y (K)} | X and pr(Z = k | X) > 0 for
k = 1, . . . , K.
Define the generalized propensity score as
ek(X) = pr(Z = k | X),
and define the conditional outcome mean as
µk(X) = E(Y | Z = k, X)
for k = 1, . . . , K. We have the following theorem.
Theorem 28.2 Under Assumption 28.2, we have
µk = E{µk(X)} = E
I(Z = k)Y
ek(X)

.
Moreover, based on the working models ek(X, α) and µk(X, β) for ek(X) and
µk(X), respectively, we have the doubly robust formula
µdr
k = E{µk(X, β)} + E
I(Z = k){Y −µk(X, β)}
ek(X, α)

,
which equals µk if either ek(X, α) = ek(X) or µk(X, β) = µk(X).
Prove Theorem 28.2.
Remark: Theorem 28.1 is a special case of Theorem 28.2 if we view the
(Z, M) in Theorem 28.1 as a treatment with four levels. The cde(m) is a
special case of τC.
28.3
cde in the linear outcome model
Show that under Assumption 28.1, if E(Y | Z, M, X) = θ0+θ1Z+θ2M +θT
4X,
then
cde(m) = θ1
for all m; if E(Y | Z, M, X) = θ0 + θ1Z + θ2M + θ3ZM + θT
4X, then
cde(m) = θ1 + θ3m.

<!-- p.412 -->
386
28 Controlled Direct Effect
28.4
cde in the logistic outcome model
Show that for a binary outcome, under Assumption 28.1, if
logit{pr(Y = 1 | Z, M, X)} = θ0 + θ1Z + θ2M + θT
4X,
then
cde(m) = E{expit(θ0 + θ1 + θ2m + θT
4X) −expit(θ0 + θ2m + θT
4X)};
if
logit{pr(Y = 1 | Z, M, X)} = θ0 + θ1Z + θ2M + θ3ZM + θT
4X,
then
cde(m) = E{expit(θ0 + θ1 + θ2m + θ3m + θT
4X) −expit(θ0 + θ2m + θT
4X)}.
28.5
Recommended reading
Nguyen et al. (2021) provided a friendly review of of the topics in Chapters
27 and 28.

<!-- p.413 -->
29
Time-Varying Treatment and Confounding
Studies with time-varying treatments are common in biomedical and social
sciences. James Robins championed the research in biostatistics. A classic ex-
ample is that HIV patients may take azidothymidine, an antiretroviral medi-
cation, on and off over time (Robins et al., 2000; Hern´an et al., 2000). Similar
problems also exist in other fields. In education, a classic example is that
students may receive different types of instructions over time (Hong and Rau-
denbush, 2008). In political science, a classic example is that candidates con-
tinuously recalibrate their campaign strategy based on time-varying polls and
opponent actions (Blackwell, 2013).
Causal inference with time-varying treatments is not a simple extension of
causal inference with a treatment at a single time point. The main challenge
is time-varying confounding. Even if we assume all time-varying confounders
are observed, we still face statistical challenges in adjusting for those con-
founders. On the one hand, we should stratify on these confounders to adjust
for confounding; on the other hand, stratifying on post-treatment variables
will cause bias. Due to these two conflicting goals, causal inference with time-
varying treatments and confounding requires more sophisticated statistical
methods. It is the main topic of this chapter.
To minimize the notational burden, I will use the setting with treatments at
two time points to convey the most important ideas. Extensions to treatments
at multiple time points can be conceptually straightforward although technical
complexities will arise in finite samples. I will discuss the complexities and
relegate general results to Problems 29.7–29.10.
29.1
Basic setup and sequential ignorability
Start with treatments at two time points. The temporal order (not the causal
diagram) of the variables with two time points is below:
X0 →Z1 →X1 →Z2 →Y
where
• X0 denotes the baseline pre-treatment covariates;
387
