# III Observational studies > Matching in Observational Studies > A simple starting point: many more control units

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 229-231. Cite as [Ding/097_a_simple_starting_point_many_more_control_units.md p.N].

<!-- p.229 -->
15
Matching in Observational Studies
Matching has a long history in empirical research. W. Cochran and D. Rubin
popularized it in statistical causal inference. Cochran and Rubin (1973) is
an early review paper. Rubin (2006b) collects Rubin’s contributions to this
topic. This chapter also discusses modern contributions by Abadie and Imbens
(2006, 2008, 2011) based on the asymptotic analysis of matching estimators.
15.1
A simple starting point: many more control units
      treated group              
 
 
 
 
       control group
X1
X2
Xn1
Xm(1)
Xm(2)
Xm(n1)
⋮
FIGURE 15.1: Illustration of matching in observational studies
203

<!-- p.230 -->
204
15 Matching in Observational Studies
Figure 15.1 illustrates the basic idea of matching in treatment-control ob-
servational studies. Consider a simple case with the number of control units n0
being much larger than the number of treated units n1. For unit i = 1, . . . , n1
in the treated group, we find a unit m(i) in the control group such that
Xi = Xm(i). In the ideal case, we have exact matches. Therefore, the units
within a matched pair have the same propensity score e(Xi) = e(Xm(i)). Con-
sequently, conditional on the event that one unit receives the treatment and
the other receives the control, the probability of unit i receiving the treatment
and unit m(i) receiving the control is
pr(Zi = 1, Zm(i) = 0 | Zi + Zm(i) = 1, Xi, Xm(i)) = 1/2
by a symmetry argument.1 That is, the treatment assignment is identical to
the MPE conditioning on the covariates and the event that each pair has
a treated unit and a control unit. So we can analyze the exactly matched
observational study as if it is an MPE, using either the FRT or the Neymanian
approach in Chapter 7. This gives us inference on the causal effect on the
treated units.
We can also find multiple control units for each treated unit. In general,
we can find Mi matched control units for the treated unit i. When the Mi’s
vary, it is called the variable-ratio matching (Ming and Rosenbaum, 2000,
2001; Pimentel et al., 2015). With perfect matching, the treatment assignment
mechanism is identical to the general matched experiment discussed in Section
7.7. We can use the analytic results in that section to analyze the matched
observational study.
Rosenbaum (2002b) advocated the above analysis strategy. In most obser-
vational studies, however, Xi = Xm(i) does not hold for all units. The above
reasoning for FRT does not hold. Recently, Guo and Rothenh¨ausler (2022) re-
ported negative results on the consequence of inexact matching in FRT. This
is a warning of this strategy.
1The rigorous argument is
pr(Zi = 1, Zm(i) = 0 | Zi + Zm(i) = 1, Xi, Xm(i))
=
pr(Zi = 1, Zm(i) = 0 | Xi, Xm(i))
pr(Zi = 1, Zm(i) = 0 | Xi, Xm(i)) + pr(Zi = 0, Zm(i) = 1 | Xi, Xm(i))
=
e(Xi){1 −e(Xm(i))}
e(Xi){1 −e(Xm(i))} + {1 −e(Xi)}e(Xm(i))
=
1
2 .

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
