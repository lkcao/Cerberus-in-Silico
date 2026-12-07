# V Instrumental variables > Disentangle Mixture Distributions and Instrumental Variable Inequalities

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 327-327. Cite as [Ding/140_disentangle_mixture_distributions_and_instrument.md p.N].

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
