# IV Difficulties and challenges of observational studies > Sensitivity Analysis for the Average Causal Effect with Unmeasured Confounding > Manski-type worse-case bounds on the average causal effect without assumptions

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 274-276. Cite as [Ding/119_manski_type_worse_case_bounds_on_the_average_cau.md p.N].

<!-- p.274 -->
248
18 Sensitivity Analysis for Average Causal Effect
TABLE 18.1: Science Table with bounded outcome [y, y], where y and y are
two constants
Z
Y (1)
Y (0)
Lower Y (1)
Upper Y (1)
Lower Y (0)
Upper Y (0)
1
Y1(1)
?
Y1(1)
Y1(1)
y
y
...
...
...
...
...
...
...
1
Yn1(1)
?
Yn1(1)
Yn1(1)
y
y
0
?
Yn1+1(0)
y
y
Yn1+1(0)
Yn1+1(0)
...
...
...
...
...
...
...
0
?
Yn(0)
y
y
Yn(0)
Yn(0)
Assuming
E{Y (1) | Z = 1, X}
=
E{Y (1) | Z = 0, X},
E{Y (0) | Z = 1, X}
=
E{Y (0) | Z = 0, X},
we can identify the counterfactual means by the observables:
E{Y (1) | Z = 0} = E {E(Y | Z = 1, X) | Z = 0}
and, similarly,
E{Y (0) | Z = 1} = E {E(Y | Z = 0, X) | Z = 1} .
The second strategy in the next section assumes nothing except that the
outcomes are bounded between y and y. This is natural for binary outcomes
with y = 0 and y = 1. With this assumption, the two counterfactual means
are also bounded between y and y, which implies the worst-case bounds on
τ. Table 18.1 illustrates the basic idea and Chapter 18.2 below reviews this
strategy in more detail.
18.2
Manski-type worse-case bounds on the average
causal effect without assumptions
Assume that the outcome is bounded between y and y. From the decomposi-
tion
E{Y (1)} = E{Y (1) | Z = 1}pr(Z = 1) + E{Y (1) | Z = 0}pr(Z = 0),
we can derive that E{Y (1)} has lower bound
E{Y | Z = 1}pr(Z = 1) + ypr(Z = 0)

<!-- p.275 -->
18.2 Manski-type worse-case bounds on the average causal effect without assumptions 249
and upper bound
E{Y | Z = 1}pr(Z = 1) + ypr(Z = 0).
Similarly, from the decomposition
E{Y (0)} = E{Y (0) | Z = 1}pr(Z = 1) + E{Y (0) | Z = 0}pr(Z = 0),
we can derive that E{Y (0)} has lower bound
ypr(Z = 1) + E{Y | Z = 0}pr(Z = 0)
and upper bound
ypr(Z = 1) + E{Y | Z = 0}pr(Z = 0).
Combining these bounds, we can derive that the average causal effect τ =
E{Y (1)} −E{Y (0)} has the lower bound
E{Y | Z = 1}pr(Z = 1) + ypr(Z = 0) −ypr(Z = 1) −E{Y | Z = 0}pr(Z = 0)
and the upper bound
E{Y | Z = 1}pr(Z = 1)+ypr(Z = 0)−ypr(Z = 1)−E{Y | Z = 0}pr(Z = 0).
The length of the bounds is y −y. The bounds are not informative but are
better than the a priori bounds [y−y, y−y] with length 2(y−y). Without fur-
ther assumptions, the observed data distribution does not uniquely determine
τ. In this case, we say that τ is partially identified, with the formal definition
below.
Definition 18.1 (partial identification) A parameter θ is partially iden-
tified if the observed data distribution is compatible with multiple values of
θ.
Compare Definitions 10.1 and 18.1. If the parameter θ is uniquely deter-
mined by the observed data distribution, then it is identifiable; otherwise, it
is only partially identifiable. Therefore, τ is identifiable with the ignorability
assumption, but only partially identifiable without the ignorability assump-
tion.
Cochran (1953) used the idea of worse-case bounds in surveys with missing
data but abandoned the idea because it often gives very conservative results.
Similarly, the above worst-case bounds on τ are often uninteresting from a
practical perspective because they often cover 0. Moreover, this strategy does
not apply to the settings with unbounded outcomes.
Manski applied the idea to causal inference (Manski, 1990) and many other
econometric models (Manski, 2003). This idea of bounding causal parameters
with minimal assumptions is powerful when coupled with other qualitative

<!-- p.276 -->
250
18 Sensitivity Analysis for Average Causal Effect
assumptions. Manski (2003) surveyed many strategies. For instance, we may
believe that the treatment does not harm any units, so the monotonicity
assumption holds: Y (1) ≥Y (0). Then the lower bound on τ is zero but the
upper bound is unchanged. Another type of assumption is Z = I{Y (1) ≥
Y (0)}, that is, the treatment selection is based on the difference between the
latent potential outcomes. This assumption can also improve the bounds on τ.
A more detailed discussion of this approach is beyond the scope of this book.
18.3
Sensitivity analysis for the average causal effect
The first strategy is optimistic and assumes that the potential outcomes do
not differ across treatment and control groups, conditional on the observed
covariates. The second strategy is pessimistic and does not infer the coun-
terfactual means based on the observed data at all. The following strategy is
in-between.
18.3.1
Identification formulas
Define
E{Y (1) | Z = 1, X}
E{Y (1) | Z = 0, X} = ε1(X),
E{Y (0) | Z = 1, X}
E{Y (0) | Z = 0, X} = ε0(X),
which are the sensitivity parameters. For simplicity, we can further assume
that they are constant independent of X. In practice, we need to fix them or
vary them in a pre-specified range. Recall that µ1(X) = E(Y | Z = 1, X) and
µ0(X) = E(Y | Z = 0, X) are the conditional mean functions of the observed
outcomes under treatment and control, respectively. We can identify the two
counterfactual means and the average causal effect as follows.
Theorem 18.1 With known ε1(X) and ε0(X), we have
E{Y (1) | Z = 0}
=
E {µ1(X)/ε1(X) | Z = 0} ,
E{Y (0) | Z = 1}
=
E {µ0(X)ε0(X) | Z = 1}
and therefore
τ
=
E{ZY + (1 −Z)µ1(X)/ε1(X)}
−E{Zµ0(X)ε0(X) + (1 −Z)Y }
(18.1)
=
E{Zµ1(X) + (1 −Z)µ1(X)/ε1(X)}
−E{Zµ0(X)ε0(X) + (1 −Z)µ0(X)}.
(18.2)
