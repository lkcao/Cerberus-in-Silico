# V Instrumental variables > Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 363-365. Cite as [Ding/159_homework_problems.md p.N].

<!-- p.363 -->
24.5 Homework Problems
337
identifies the local effects precisely at the cutoff point of the running variable.
Hahn et al. (2001) started this line of literature.
An alternative, not so dominant perspective is based on local randomiza-
tion (Cattaneo et al., 2015; Li et al., 2015). If we view the running variable as
a noisy measure of some underlying truth and the cutoff point is somewhat
arbitrarily chosen, the units near the cutoff point do not differ systematically.
This suggests that in a small neighborhood of the cutoff point, the units receive
the treatment and the control in a random fashion just as in a randomized
experiment. Similar to the issue of choosing h in the first perspective, it is
crucial to decide how local should the randomized experiment be under the
regression discontinuity. It is not easy to quantify the intuition mathemat-
ically, and again conducting sensitivity analysis with a range of h seems a
reasonable approach in the second perspective as well.
See Sekhon and Titiunik (2017) for a more conceptual discussion of regres-
sion discontinuity.
24.5
Homework Problems
24.1
Proof of Theorem 24.1
Prove Theorem 24.1.
24.2
Data analysis
Section 24.3.1 reports the estimate of the effect on occupation_index_andrsn.
Four other outcome variables are transport_index_andrsn, firms_index_andrsn,
consumption_index_andrsn, and agriculture_index_andrsn, with meanings de-
fined in the original paper. Estimate the effects on these outcomes.
24.3
Reflection on the analysis of Li et al. (2015)’s data
In Li et al. (2015), a key variable determining the treatment status is the
binary application status A, which has potential outcomes A(1) and A(0)
corresponding to the treatment Z = 1 and control Z = 0. By definition,
D(1) = A(1),
D(0) = 0,
so the compliers {D(1), D(0)} = (1, 0) is equivalent to A(1) = 1. So
τc(x0) = E{Y (1) −Y (0) | A(1) = 1, X = x0}.
Section 24.3.2 used the whole data set to estimate τc(x0).
An alternative analysis is to use the units with A = 1 only. Then the treat-
ment status is determined by X. However, this analysis can be problematic

<!-- p.364 -->
33824 Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity
because
lim
ε→0+ E{Y | A = 1, X = x0 + ε} −lim
ε→0+ E{Y | A = 1, X = x0 −ε}
=
E{Y (1) | A(1) = 1, X = x0} −E{Y (0) | A(0) = 1, X = x0}.
(24.1)
Prove (24.1) and explain why this analysis can be problematic.
Remark: The left-hand side of (24.1) is the identification formula of the
local average treatment effect at X = x0, conditional on A = 1. The right-
hand side of (24.1) is the difference in means of the potential outcomes for
the subgroups of units with (A(1) = 1, X = x0) and (A(0) = 1, X = x0),
respectively. See Chapter 26 later for related discussions.
24.4
Recommended reading
Imbens and Lemieux (2008) gave practical guidance to regression discontinuity
based on the potential outcomes framework. Lee and Lemieux (2010) reviewed
regression discontinuity and its applications in economics.

<!-- p.365 -->
25
Application of the Instrumental Variable
Method: Mendelian Randomization
Katan (1986) was concerned with the observational studies suggesting that
low serum cholesterol levels were associated with the risk of cancer. As we
have discussed, however, observational studies suffer from unmeasured con-
founding. Consequently, it is difficult to interpret the observed association as
causality. In the particular problem studied by Katan (1986), it is even pos-
sible that early stages of cancer reversely cause low serum cholesterol levels.
Disentangling the causal effect of the serum cholesterol level on cancer seems
a hard problem using standard epidemiologic studies. Katan (1986) argued
that Apolipoprotein E genes are associated with serum cholesterol levels but
do not directly affect the cancer status. So if low serum cholesterol levels cause
cancer, we should observe differences in cancer risks among people with and
without the genotype that leads to different serum cholesterol levels. Using our
language for causal inference, Katan (1986) proposed to use Apolipoprotein
E genes as IVs.
Katan (1986) did not conduct any data analysis but just proposed a con-
ceptual design that could address not only unmeasured confounding but also
reverse causality. Since then, more complicated and sophisticated studies have
been conducted thanks to the modern genome-wide association studies. These
studies used genetic information as IVs for exposures in epidemiologic studies
to estimate the causal effects of exposures on outcomes. They were all moti-
vated by Mendel’s second law, the law of random assortment, which suggests
that the inheritance of one trait is independent of the inheritance of other
traits. Therefore, the method of using genetic information as IV is called
Mendelian Randomization (MR).
25.1
Background and motivation
Graphically, Figure 25.1 shows the causal diagram on the treatment D, out-
come Y , unmeasured confounder U, as well as the genetic IVs G1, . . . , Gp.
In many MR studies, the genetic IVs are single nucleotide polymorphisms
339
