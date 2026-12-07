# V Instrumental variables > An Econometric Perspective of the Instrumental Variable > Examples of studies with IVs

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 342-343. Cite as [Ding/146_examples_of_studies_with_ivs.md p.N].

<!-- p.342 -->
316
23 An Econometric Perspective of the Instrumental Variable
this perspective and the experimental perspective in Chapters 21 and 22. I
will start with examples and then give more algebraic details.
23.1
Examples of studies with IVs
Finding IV for causal inference is more an art than a science. The algebraic
details in later sections are not the most complicated ones in statistics. How-
ever, it is fundamentally challenging to find IVs in empirical research. Below
are some famous examples.
Example 23.1 In an encouragement design, Z is the randomly assigned
treatment, D is the final treatment received, and Y is the outcome. The IV
assumptions encoded by Figure 23.1 are plausible in double-blind RCTs as
discussed in Chapter 21. This is the ideal case for IV.
Example 23.2 Hearst et al. (1986) reported that men with low lottery num-
bers in the Vietnam Era draft lottery had higher mortality rates afterward.
They attributed this to the negative effect of military service. Angrist (1990)
further reported that men with low lottery numbers in the Vietnam Era draft
lottery had lower subsequent earnings. He attributed this to the negative effect
of military service. These explanations are plausible because the lottery num-
bers were randomly generated, men with low lottery numbers were more likely
to have military service, and the lottery numbers were unlikely to affect the
subsequent mortality or earnings. That is, Figure 23.1 is plausible. Angrist
et al. (1996) reanalyzed the data using the IV framework. Here, the lottery
number is the IV, military service is the treatment, and mortality or earnings
is the outcome.
Example 23.3 Angrist and Krueger (1991) studied the return of schooling
in years on earnings, using the quarter of birth as an IV. This IV is plausible
because of the pseudo-randomization of the quarter of birth. It affected the
years of schooling because (1) most states in the U.S. required the students to
enter school in the calendar year in which they turned six, and (2) compul-
sory schooling laws typically required students to remain in school before their
sixteenth birthday. More importantly, it is plausible that the quarter of birth
did not affect earnings directly.
Example 23.4 Angrist and Evans (1998) studied the effect of family size on
mothers’ employment and work, using the sibling sex composition as an IV.
This IV is plausible because of the pseudo-randomization of the sibling sex
composition. Moreover, parents in the U.S. with two children of the same sex
are more likely to have a third child than those parents with two children of
different sex. It is also plausible that the sibling sex composition does not affect
the mother’s employment and work directly.

<!-- p.343 -->
23.2 Brief Review of the Ordinary Least Squares
317
Example 23.5 Card (1993) studied the effect of schooling on wages, using the
geographic variation in college proximity as an IV. In particular, Z contains
dummy variables for whether a subject grew up near a two-year college or a
four-year college. Although this study is classic, it might be a poor example
for IV because parents’ choices of where to live might not be random, and
moreover, where a subject grew up might matter for the subsequent wage.
Example 23.6 Voight et al. (2012) studied the causal effect of plasma high-
density lipoprotein (HDL) cholesterol on the risk of heart attack based on
Mendelian randomization. They used some single-nucleotide polymorphisms
(SNPs) as genetic IV for HDL, which are random with respect to the unmea-
sured confounders between HDL and heart attack by Mendel’s second law, and
affect heart attack only through HDL. I will give more details of Mendelian
randomization in Chapter 25.
23.2
Brief Review of the Ordinary Least Squares
Before discussing the econometric view of IV, I will first review the OLS (see
Chapter B). This is a standard topic in statistics. However, it has different
mathematical formulations, and the choice of formulation matters for the in-
terpretation.
The first view is based on projection. Given a random variable Y and a
random variable or vector D with finite second moments, define the population
OLS coefficient as
β
=
arg min
b
E(Y −DTb)2
=
E(DDT)−1E(DY ),
and then define the population residual as ε = Y −DTβ. By definition, Y
decomposes into
Y = DTβ + ε,
(23.1)
which must satisfy
E(Dε) = 0.
Based on (Di, Yi)n
i=1
IID
∼(D, Y ), the OLS estimator of β is the moment esti-
mator
ˆβ =
 n
X
i=1
DiDT
i
!−1
n
X
i=1
DiYi.
