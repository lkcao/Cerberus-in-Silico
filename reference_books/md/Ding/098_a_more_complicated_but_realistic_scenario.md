# III Observational studies > Matching in Observational Studies > A more complicated but realistic scenario

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 231-232. Cite as [Ding/098_a_more_complicated_but_realistic_scenario.md p.N].

<!-- p.231 -->
15.2 A more complicated but realistic scenario
205
15.2
A more complicated but realistic scenario
Even if the control group is large, we often do not have exact matches. What
we can achieve is that Xi ≈Xm(i) or Xi −Xm(i) is small under some distance
metric. So we have only approximate matches. For example, we define
m(i) = arg min
k:Zk=0 d(Xi, Xk),
where d(Xi, Xk) measures the distance between Xi and Xk. Some canonical
choices of the distance are the Euclidean distance
d(Xi, Xk) = (Xi −Xk)T(Xi −Xk),
and the Mahalanobis distance
d(Xi, Xk) = (Xi −Xk)TΩ−1(Xi −Xk)
with Ωbeing the sample covariance matrix of the Xi’s from the whole popu-
lation or only the control group.
I review some subtle issues about matching below. See Stuart (2010) for a
review paper.
1.
(one-to-one or one-to-M matching) The above discussion focused
on one-to-one matching. We can also extend the discussion to one-
to-M matching.
2.
I focus on matching with replacement but some practitioners pre-
fer matching without replacement. If the pool of control units is
large, these two methods will not differ too much for the final re-
sult. Matching with replacement is computationally more conve-
nient, but matching without replacement involves computationally
intensive discrete optimization. Matching with replacement usually
gives matches of higher quality but it introduces dependence by
using the same units multiple times. In contrast, the advantage of
matching without replacement is the independence of matched units
and the simplicity in the subsequent data analysis.
3.
Because of the residual covariate imbalance within matched pairs,
it is crucial to use covariate adjustment when analyzing the data.
In this case, covariate adjustment is not only for efficiency gain but
also for bias correction.
4.
If X is “high dimensional”, it is likely that d(Xi, Xk) is too large
for some unit i in the treated group and for all choices of the units
in the control group. If this happens, we may have to drop some
units that are hard to find matches. By doing this, we effectively
change the study population of interest.

<!-- p.232 -->
206
15 Matching in Observational Studies
5.
It is hard to avoid the above problem. For example, if Xi ∼
N(0, Ip), Xk ∼N(0, Ip), and Xi
Xk, then
(Xi −Xk)T(Xi −Xk) ∼2χ2
p
which has mean 2p and variance 8p (see Chapter A.1.3). The-
ory shows that with large p, imperfect matching causes a large
bias in causal effect estimation. This suggests that if p is large,
we must do some dimension reduction before matching. Rosen-
baum and Rubin (1983b) proposed to use matching based on the
propensity score. With the estimated propensity score, we find
pairs of units {i, m(i)} with small values of |ˆe(Xi) −ˆe(Xm(i))| or
|logit{ˆe(Xi)} −logit{ˆe(Xm(i))}|2, i.e., we have a one-dimensional
matching problem.
15.3
Matching estimator for the average causal effect
In a sequence of papers, Abadie and Imbens (AI) rigorously characterized the
asymptotic properties of the matching estimator and proposed the correspond-
ing large-sample confidence intervals for the average causal effect. They chose
the standard setup for observational studies with {Xi, Zi, Yi(1), Yi(0)}n
i=1
IID
∼
{X, Z, Y (1), Y (0)}.
15.3.1
Point estimation and bias correction
AI focused on 1-M matching with replacement. For a treated unit i, we can
simply impute the potential outcome under the treatment as ˆYi(1) = Yi, and
impute the potential outcome under the control as
ˆYi(0) = M −1 X
k∈Ji
Yk,
where Ji is the set of matched units from the control group for unit i. For
example, we can compute d(Xi, Xk) for all k in the control group, and then
define Ji as the indices of k with the M smallest values of d(Xi, Xk).
For a control unit i, we simply impute the potential outcome under the
control as ˆYi(0) = Yi, and impute the potential outcome under the treatment
as
ˆYi(1) = M −1 X
k∈Ji
Yk,
where Ji is the set of matched units from the treatment group for unit i.
2Define logit(w) = log
w
1−w . The logit function is a map from [0, 1] to (−∞, ∞).
