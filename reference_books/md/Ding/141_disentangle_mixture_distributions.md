# V Instrumental variables > Disentangle Mixture Distributions and Instrumental Variable Inequalities > Disentangle Mixture Distributions

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 327-330. Cite as [Ding/141_disentangle_mixture_distributions.md p.N].

<!-- p.327 -->
22
Disentangle Mixture Distributions and
Instrumental Variable Inequalities
The IV model in Chapter 21 imposes Assumptions 21.1–21.3:
1.
Z
{D(1), D(0), Y (1), Y (0)};
2.
pr(U = d) = 0;
3.
Y (1) = Y (0) for U = a or n.
Table 22.1 summarizes the observed groups and the corresponding latent
groups under the monotonicity assumption.
TABLE 22.1: Observed groups and latent groups under Assumption 21.2
Z
D
D(1)
latent groups
Z = 1
D = 1
D(1) = 1
U = c or a
Z = 1
D = 0
D(1) = 0
U = n
Z = 0
D = 1
D(0) = 1
U = a
Z = 0
D = 0
D(0) = 0
U = c or n
Interestingly, Assumptions 21.1–21.3 together have some testable implica-
tions. Balke and Pearl (1997) called them the instrumental variable inequal-
ities. This chapter will give an intuitive derivation of a special case of these
inequalities. The proof is a direct consequence of identifying the means of the
potential outcomes for all latent groups defined by U.
22.1
Disentangle Mixture Distributions
We summarize the main results in Theorem 22.1 below. Define
πu = pr(U = u)
(u = a, n, c)
as the proportion of type U = u, and
µzu = E{Y (z) | U = u}
(z = 0, 1; u = a, n, c).
301

<!-- p.328 -->
30222 Disentangle Mixture Distributions and Instrumental Variable Inequalities
as the mean of the potential outcome Y (z) for type U = u. Exclusion re-
striction implies that µ1n = µ0n and µ1a = µ0a. Let µn and µa denote them,
respectively.
Theorem 22.1 Under Assumptions 21.1–21.3, we can identify the propor-
tions of the latent types by
πn
=
pr(D = 0 | Z = 1),
πa
=
pr(D = 1 | Z = 0),
πc
=
E(D | Z = 1) −E(D | Z = 0),
and the type-specific means of the potential outcomes by
µn
=
E(Y | Z = 1, D = 0),
µa
=
E(Y | Z = 0, D = 1),
µ1c
=
π−1
c
{E(DY | Z = 1) −E(DY | Z = 0)} ,
µ0c
=
π−1
c

E{(1 −D)Y | Z = 0} −E{(1 −D)Y | Z = 1}

.
Proof of Theorem 22.1: Part I: We first identify the proportions of the
latent compliance types. We can identify the proportion of the never takers
by
pr(D = 0 | Z = 1)
=
pr(U = n | Z = 1)
=
pr(U = n)
=
πn,
and the proportion of the always takers by
pr(D = 1 | Z = 0)
=
pr(U = a | Z = 0)
=
pr(U = a) = πa.
Therefore, the proportion of compliers is
πc
=
pr(U = c)
=
1 −πn −πa
=
1 −pr(D = 0 | Z = 1) −pr(D = 1 | Z = 0)
=
E(D | Z = 1) −E(D | Z = 0)
=
τD,
which is coherent with our previous discussion. Although we do not know
individual latent compliance types for all units, we can identify the proportions
of never-takers, always-takers, and compliers.
Part II: We then identify the means of the potential outcomes within latent
compliance types. The observed group (Z = 1, D = 0) only has never takers,
so
E(Y | Z = 1, D = 0) = E{Y (1) | Z = 1, U = n} = E{Y (1) | U = n} = µn.

<!-- p.329 -->
22.2 Disentangle Mixture Distributions
303
The observed group (Z = 0, D = 1) only has always takers, so
E(Y | Z = 0, D = 1) = E{Y (0) | Z = 0, U = a} = E{Y (0) | U = a} = µa.
The observed group (Z = 1, D = 1) has both compliers and always takers, so
E(Y | Z = 1, D = 1)
=
E{Y (1) | Z = 1, D(1) = 1}
=
E{Y (1) | D(1) = 1}
=
pr{D(0) = 1 | D(1) = 1}E{Y (1) | D(1) = 1, D(0) = 1}
+pr{D(0) = 0 | D(1) = 1}E{Y (1) | D(1) = 1, D(0) = 0}
=
πc
πc + πa
µ1c +
πa
πc + πa
µa.
Solve the linear equation above to obtain
µ1c
=
π−1
c
{(πc + πa)E(Y | Z = 1, D = 1) −πaE(Y | Z = 0, D = 1)}
=
π−1
c
{pr(D = 1 | Z = 1)E(Y | Z = 1, D = 1)
−pr(D = 1 | Z = 0)E(Y | Z = 0, D = 1)}
=
π−1
c
{E(DY | Z = 1) −E(DY | Z = 0)} .
The observed group (Z = 0, D = 0) has both compliers and never takers, so
E(Y | Z = 0, D = 0)
=
E{Y (0) | Z = 0, D(0) = 0}
=
E{Y (0) | D(0) = 0}
=
pr{D(1) = 1 | D(0) = 0}E{Y (0) | D(1) = 1, D(0) = 0}
+pr{D(1) = 0 | D(0) = 0}E{Y (0) | D(1) = 0, D(0) = 0}
=
πc
πc + πn
µ0c +
πn
πc + πn
µn.
Solve the linear equation above to obtain
µ0c
=
π−1
c
{(πc + πn)E(Y | Z = 0, D = 0) −πnE(Y | Z = 1, D = 0)}
=
π−1
c
{pr(D = 0 | Z = 0)E(Y | Z = 0, D = 0)
−pr(D = 0 | Z = 1)E(Y | Z = 1, D = 0)}
=
π−1
c

E{(1 −D)Y | Z = 0} −E{(1 −D)Y | Z = 1}

.
□
Based on the formulas of µ1c and µ0c in Theorem 22.1, we can simplify
τc = µ1c −µ0c as
τc = {E(Y | Z = 1) −E(Y | Z = 0)}/πc,
which is the same as the formula in Theorem 21.1 before.
Theorem 22.1 focuses on identifying the means of the potential outcomes,
µzu. Imbens and Rubin (1997) derived more general identification formulas
for the distribution of the potential outcomes; I leave the details to Problem
22.3.

<!-- p.330 -->
30422 Disentangle Mixture Distributions and Instrumental Variable Inequalities
22.2
Testable implications: Instrumental Variable In-
equalities
Is there any additional value of the detour to derive the formula of τc through
Theorem 22.1? The answer is yes. For binary outcome, the following inequal-
ities must be true:
0 ≤µ1c ≤1,
0 ≤µ0c ≤1,
which implies four inequalities
E(DY | Z = 1) −E(DY | Z = 0)
≥
0,
E(DY | Z = 1) −E(DY | Z = 0)
≤
E(D | Z = 1) −E(D | Z = 0),
E{(1 −D)Y | Z = 0} −E{(1 −D)Y | Z = 1}
≥
0,
E{(1 −D)Y | Z = 0} −E{(1 −D)Y | Z = 1}
≤
E(D | Z = 1) −E(D | Z = 0).
Rearranging terms, we obtain the following unified inequalities.
Theorem 22.2 (Instrumental Variable Inequalities) With a binary out-
come Y , Assumptions 21.1–21.3 imply
E(Q | Z = 1) −E(Q | Z = 0) ≥0,
(22.1)
where Q = DY, D(1 −Y ), (D −1)Y and D + Y −DY .
Under the IV assumptions 21.1–21.3, the difference in means for Q =
DY, D(1 −Y ), (D −1)Y and D + Y −DY must all be non-negative. Impor-
tantly, these implications only involve the distribution of the observed vari-
ables. Rejection of the IV inequalities leads to rejection of the IV assumptions.
Balke and Pearl (1997) derived more general IV inequalities with and with-
out assuming monotonicity. The proving strategy above is due to Jiang and
Ding (2020) for a slightly more complex setting. Theorem 22.2 states the
testable implications only for a binary outcome. Problem 22.4 gives an equiv-
alent form, and Problem 22.5 gives the result for a general outcome.
22.3
Examples
For a binary outcome, we can estimate all the parameters by the method of
moments below.
IVbinary = function(n111 , n110 , n101 , n100 ,
n011 , n010 , n001 , n000 ){
