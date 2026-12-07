# V Instrumental variables > An Econometric Perspective of the Instrumental Variable > Brief Review of the Ordinary Least Squares

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 343-345. Cite as [Ding/147_brief_review_of_the_ordinary_least_squares.md p.N].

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

<!-- p.344 -->
318
23 An Econometric Perspective of the Instrumental Variable
Because
ˆβ
=
 n
X
i=1
DiDT
i
!−1
n
X
i=1
Di(DT
i β + εi)
=
β +
 n
X
i=1
DiDT
i
!−1
n
X
i=1
Diεi,
we can show that ˆβ is consistent for β by the law of large numbers and the
fact E(εD) = 0. The classic EHW robust variance estimator for cov(ˆβ) is
ˆVehw =
 n
X
i=1
DiDT
i
!−1  n
X
i=1
ˆε2
i DiDT
i
!  n
X
i=1
DiDT
i
!−1
where ˆεi = Yi −DT
i ˆβ is the residual.
The second view is to treat
Y = DTβ + ε,
(23.2)
as a true model for the data-generating process. That is, given the random
variables (D, ε), we generate Y based on the linear equation (23.2). Im-
portantly, in the data-generating process, ε and D may be correlated with
E(Dε) ̸= 0. Figure 23.2 gives such an example. This is the fundamental dif-
ference compared with the first view where E(εD) = 0 holds by the definition
of the population OLS. Consequently, the OLS estimator can be inconsistent:
ˆβ →β + E(DDT)−1E(Dε) ̸= β
in probability, as the sample size n approaches infinity.
I end this section with definitions of endogenous and exogenous regressors
based on (23.2), although their definitions are not unique in econometrics.
Definition 23.1 When E(εD) ̸= 0, the regressor D is called endogenous;
when E(εD) = 0, the regressor D is called exogenous.
The terminology in Definition 23.1 is standard in econometrics. When
E(εD) ̸= 0, we also say that we have endogeneity; when E(εD) = 0, we also
say that we have exogeneity.
In the first view of OLS, the notions of endogeneity and exogeneity do
not play any roles because E(εD) = 0 by definition. Statisticians holding the
first view usually find the notions of endogeneity and exogeneity strange, and
consequently, find the idea of IV unnatural. To understand the econometric
view of IV, we must switch to the second view of OLS.

<!-- p.345 -->
23.3 Linear Instrumental Variable Model
319
U
~

D
 
ε

Y
(a) E(Dε) ̸= 0
ε


D
/ Y
(b) marginalized over ε
FIGURE 23.2: Different representations of the endogenous regressor D. In the
upper panel, U represents unmeasured common causes of D and ε.
23.3
Linear Instrumental Variable Model
When D is endogenous, the OLS estimator is inconsistent. We must use ad-
ditional information to construct a consistent estimator for β. I will focus on
the following linear IV model:
Definition 23.2 (linear IV model) We have
Y = DTβ + ε,
with
E(εZ) = 0.
(23.3)
The linear IV model in Definition 23.2 can be illustrated by the following
causal graph:
ε


Z
/ D
/ Y
The above linear IV model allows that E(εD) ̸= 0 but requires an alterna-
tive moment condition (23.3). With E(ε) = 0 by incorporating the intercept,
the new condition states that Z is uncorrelated with the error term ε. But
any randomly generated noise is uncorrelated with ε, so an additional con-
dition must hold to ensure that Z is useful for estimating β. Intuitively, the
additional condition requires that Z is correlated to D, with more technical
details stated below.
