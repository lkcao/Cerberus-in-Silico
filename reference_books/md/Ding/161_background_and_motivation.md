# V Instrumental variables > Application of the Instrumental Variable Method: Mendelian Randomization > Background and motivation

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 365-368. Cite as [Ding/161_background_and_motivation.md p.N].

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

<!-- p.366 -->
34025 Application of the Instrumental Variable Method: Mendelian Randomization
FIGURE 25.1: Causal graph for MR
(SNPs). Because of pleiotropy, 1 it is possible that the genetic IVs have a
direct effect on the outcome of interest, so Figure 25.1 also allows for the
violation of the exclusion restriction assumption.
The standard linear IV model assumes away the direct effect of the IVs
on the outcome. Definition 25.1 below gives both the structural and reduced
forms.
Definition 25.1 (linear IV model) The standard linear IV model
Y
=
β0 + βD + βuU + εY ,
(25.1)
D
=
γ0 + γ1G1 + · · · + γpGp + γuU + εD,
(25.2)
has reduced form
Y
=
β0 + βγ0 + βγ1G1 + · · · + βγpGp + (βu + β0γu)U + εY , (25.3)
D
=
γ0 + γ1G1 + · · · + γpGp + γuU + εD,
(25.4)
Definition 25.2 below allows for the violation of exclusion restriction. Then,
G1, . . . , Gp are not valid IVs.
Definition 25.2 (linear model with possibly invalid IVs) The linear model
Y
=
β0 + βD + α1G1 + · · · + αpGp + βuU + εY ,
(25.5)
D
=
γ0 + γ1G1 + · · · + γpGp + γuU + εD,
(25.6)
1Pleiotropy occurs when one gene influences two or more seemingly unrelated phenotypic
traits.

<!-- p.367 -->
25.1 Background and motivation
341
has reduced form
Y
=
(β0 + βγ0) + (α1 + βγ1)G1 + · · · + (αp + βγp)Gp
+(βu + βγu)U + εY ,
(25.7)
D
=
γ0 + γ1G1 + · · · + γpGp + γuU + εD.
(25.8)
Definitions 25.1 and 25.2 are slightly different from the linear IV model in
Chapter 23. They include the confounder U explicitly. But this slight difference
does not change the discussion fundamentally.
In Definition 25.1 with exclusion restriction, we have
Γj = βγj,
(j = 1, . . . , p).
In Definition 25.2 without exclusion restriction, we have
Γj = αj + βγj,
(j = 1, . . . , p).
If we have individual data, we can apply the classic TSLS estimator to
estimate β under the linear IV model in Definition 25.1. However, most MR
studies do not have individual data but rather summary statistics from mul-
tiple genome-wide association studies. A canonical MR study with summary
statistics has the following data structure.
Assumption 25.1 (MR study with summary statistics) (a) We have
the regression coefficients of the treatment on the genetic IVs ˆγ1, . . . , ˆγp as
well as the standard errors seD1, . . . , seDp. Assume
ˆγ1 →γ1, . . . , ˆγp →γp
(25.9)
in probability, and ignore the uncertainty in the standard errors.
(b) We have the regression coefficients of the outcome on the genetic IVs
ˆΓ1, . . . , ˆΓp as well as with standard errors seY 1, . . . , seY p. Assume
ˆΓ1 →Γ1, . . . , ˆΓp →Γp
(25.10)
in probability, and ignore the uncertainty in the standard errors.
(c) Assume ˆγ1, . . . , ˆγp, ˆΓ1, . . . , ˆΓp are jointly Normal and independent.
The asymptotic Normality of the regression coefficients can be justified
by the CLT. The standard errors are accurate estimates of the true standard
errors in large samples. Therefore, the only subtle assumption is the joint
independence of the regression coefficients. The independence of the ˆγj’s and
the ˆΓj’s are reasonable because they are often calculated based on different
samples.
The independence among the ˆγj’s can be reasonable if the Gj’s are in-
dependent and the true linear model for D holds with homoskedastic error
terms. See Chapter B.4. However, this assumption can be tricky if the error

<!-- p.368 -->
34225 Application of the Instrumental Variable Method: Mendelian Randomization
term of the linear model is heteroskedastic. Without the independence of the
Gj’s, it is hard to justify the independence. If the regression coefficients are
from nonlinear models, then it is even harder to justify the independence. The
independence among the ˆΓj’s follows from a similar argument.
This chapter focuses on the statistical inference of β based on the above
summary statistics in Assumption 25.1.
25.2
MR based on summary statistics
25.2.1
Fixed-effect estimator
Under Definition 25.1, αj = 0 which implies that β = Γj/γj for all j. A simple
approach is based on the so-called meta-analysis (Bowden et al., 2018), that
is, combining multiple estimates ˆβj = ˆΓj/ˆγj for the common parameter β,
also called the fixed effect. Using delta method (see Example A.3), the ratio
estimator ˆβj has approximate squared standard error
se2
j = (se2
Y j + ˆβ2
j se2
Dj)/ˆγ2
j .
Therefore, the best linear combination to estimate β is the Fisher weighting
based on the inverses of the variances (see Problem A.6):
ˆβfisher0 =
Pp
j=1 ˆβj/se2
j
Pp
j=1 1/se2
j
which has variance (Pp
j=1 1/se2
j)−1. Ignoring the uncertainty due to ˆγj quan-
tified by seDj, the estimator reduces to
ˆβfisher1 =
Pp
j=1 ˆβjˆγ2
j /se2
Y j
Pp
j=1 ˆγ2
j /se2
Y j
=
Pp
j=1 ˆΓjˆγj/se2
Y j
Pp
j=1 ˆγ2
j /se2
Y j
,
which has variance (Pp
j=1 ˆγ2
j /se2
Y j)−1. Inference based on ˆβfisher1 is subopti-
mal although it is more widely used in practice (Bowden et al., 2018). Both
ˆβfisher0 and ˆβfisher1 are called the fixed-effect estimators.
Focus on the suboptimal yet simpler estimator ˆβfisher1. Under Definition
25.2, we can show that
ˆβfisher1 →
Pp
j=1 Γjγj/se2
Y j
Pp
j=1 γ2
j /se2
Y j
= β +
Pp
j=1 αjγj/se2
Y j
Pp
j=1 γ2
j /se2
Y j
in probability. If αj = 0 for all j, ˆβfisher1 is consistent. Even if this does not
hold, it is still possible that ˆβfisher1 is consistent as long as the inner product
between αj and γj weighted by 1/se2
Y j is zero. This holds if we have many
genetic instruments and violation of the exclusion restriction, captured by αj,
is an independent random draw from a distribution with mean zero.
