# IV Difficulties and challenges of observational studies > Rosenbaum-Style p-Values for Matched Observational Studies with Unmeasured Confounding > Worst-case p-values under Rosenbaum's sensitivity analysis model

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 284-285. Cite as [Ding/124_worst_case_p_values_under_rosenbaum_s_sensitivit.md p.N].

<!-- p.284 -->
258
19 Sensitivity Analysis in Matching
Under ignorability, eij is only a function of Xi, and therefore, ei1 = ei2 and
πi1 = 1/2. Thus the treatment assignment mechanism conditional on covari-
ates and potential outcomes is equivalent to that from an MPE with equal
treatment and control probabilities. This is a strategy to analyze matched
observational studies we discussed in Chapter 15.1.
In general, eij is also a function of the unobserved potential outcomes, and
it can range from 0 to 1. Rosenbaum (1987b)’s model for sensitivity analysis
imposes bounds on the odds ratio oi1/oi2.
Assumption 19.1 (Rosenbaum’s sensitivity analysis model) The odds
ratios are bounded by
oi1/oi2 ≤Γ,
oi2/oi1 ≤Γ,
(i = 1, . . . , n)
for some pre-specified Γ ≥1. Equivalently,
1
1 + Γ ≤πi1 ≤
Γ
1 + Γ
(i = 1, . . . , n)
for some pre-specified Γ ≥1.
Under Assumption 19.1, we have a biased MPE with unequal and varying
treatment and control probabilities across pairs. When Γ = 1, we have πi1 =
1/2 and thus a standard MPE. Therefore, Γ > 1 measures the deviation from
the ideal MPE due to the omitted variables in matching.
19.2
Worst-case p-values under Rosenbaum’s sensitivity
analysis model
Consider testing the sharp null hypothesis
H0f : Yij(1) = Yij(0) for i = 1, . . . , n and j = 1, 2
based on the within-pair differences ˆτi = (2Zi1 −1)(Yi1 −Yi2) (i = 1, . . . , n).
Under H0f, |ˆτi| is fixed but Si = I(ˆτi > 0) is random if ˆτi ̸= 0. Consider the
following class of test statistics:
T =
n
X
i=1
Siqi,
where qi ≥0 is a function of (|ˆτ1|, . . . , |ˆτn|). Special cases include the sign
statistic, the pair t statistic (up to some constant shift), and the Wilcoxon
signed-rank statistic:
T =
n
X
i=1
Si,
T =
n
X
i=1
Si|ˆτi|,
T =
n
X
i=1
SiRi,

<!-- p.285 -->
19.3 Examples
259
where (R1, . . . , Rn) are the ranks of (|ˆτ1|, . . . , |ˆτn|).
What is the null distribution of the test statistic T under Assumption 19.1
with a general Γ? It can be quite complicated because Assumption 19.1 does
not fully specify the exact values of the πi1’s. Fortunately, we do not need
to know the exact distribution of T but rather the worst-case distribution
of T that yields the largest p-value under Assumption 19.1. This worst-case
distribution corresponds to
Si
IID
∼Bernoulli

Γ
1 + Γ

.
The corresponding distribution of T has mean
EΓ(T) =
Γ
1 + Γ
n
X
i=1
qi,
and variance
varΓ(T) =
Γ
(1 + Γ)2
n
X
i=1
q2
i ,
with a Normal approximation
T −
Γ
1+Γ
Pn
i=1 qi
q
Γ
(1+Γ)2
Pn
i=1 q2
i
→N(0, 1)
in distribution. In practice, we can report a sequence of p-values as a function
of Γ.
19.3
Examples
19.3.1
Revisiting the LaLonde data
We conduct Rosenbaum-style sensitivity analysis in the matched LaLonde
data. Using the Matching package, we can construct the matched dataset.
library("Matching")
library("sensitivitymv ")
library("sensitivitymw ")
dat <- read.table("cps1re74.csv",header=T)
dat$u74 <- as.numeric(dat$re74 ==0)
dat$u75 <- as.numeric(dat$re75 ==0)
y = dat$re78
z = dat$treat
x = as.matrix(dat[, c("age", "educ", "black",
"hispan", "married", "nodegree",
