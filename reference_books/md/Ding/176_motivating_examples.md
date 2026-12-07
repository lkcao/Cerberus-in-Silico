# VI Causal Mechanisms with Post-Treatment Variables > Mediation Analysis: Natural Direct and Indirect Effects > Motivating Examples

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 391-392. Cite as [Ding/176_motivating_examples.md p.N].

<!-- p.391 -->
27
Mediation Analysis: Natural Direct and
Indirect Effects
With an intermediate variable M between the treatment Z and outcome Y ,
the causal effects within principal strata defined by U = {M(1), M(0)} can
assess the treatment effect heterogeneity across latent groups U. When M
is indeed on the causal pathway from Z to Y , causal effects within some
principal strata, τ(1, 1) and τ(0, 0), can give information about the direct
effect of Z on Y . However, these direct effects are only for two latent groups.
The causal effects within the other two principal strata, τ(1, 0) and τ(0, 1),
contain both direct and indirect effects. Fundamentally, principal stratification
does not provide any information about the indirect effect of Z on Y through
M because it does not even assume that M can be intervened.
In the above discussion, I use the notions of “direct effect” and “indirect
effect” in a casual way. When M lies on the pathway from Z to Y , researchers
often want to assess the extent to which the effect of Z on Y is through M
and the extent to which the effect is through other pathways. This is called
mediation analysis. It is the topic of this chapter.
27.1
Motivating Examples
In mediation analysis, we have a treatment Z, an outcome Y , a mediator M,
and some background covariates X. Figure 27.1 illustrates their relationship.
Below we give some concrete examples.
X
x

'
Z
/
7
M
/ Y
FIGURE 27.1: Causal diagram for mediation analysis
365

<!-- p.392 -->
366
27
Mediation Analysis: Natural Direct and Indirect Effects
Example 27.1 VanderWeele et al. (2012) conducted mediation analysis to
assess the extent to which the effect of variants on chromosome 15q25.1 on
lung cancer is mediated through smoking and the extent to which it operates
through other causal pathways1. The exposure levels correspond to changes
from 0 to 2 C alleles, smoking intensity is measured by the square root of
cigarettes per day, and the outcome is the lung cancer indicator. VanderWeele
et al. (2012)’s study contained many sociodemographic covariates.
Example 27.2 Rudolph et al. (2018) studied the causal mechanism from
neighborhood poverty to adolescent substance use, mediated by the school and
peer environment. They used data from the National Comorbidity Survey
Replication Adolescent Supplement, a nationally representative survey of U.S.
adolescents conducted during 2001–2004. The treatment is the binary indi-
cator of neighborhood disadvantage, defined as living in the lowest tertile of
neighborhood socioeconomic status based on data from the 2000 U.S. Census.
Four binary mediators are measures of school and peer environments, and six
binary outcomes are measures of substance use. Baseline covariates included
the adolescent’s sex, age, race, immigration generation, family income, etc.
Example 27.3 The mediation package in R contains a dataset called jobs,
which is from JOBS II, a randomized field experiment that investigates the
efficacy of a job training intervention on unemployed workers. We used this
dataset in Chapter 21.5. The program is designed to not only increase reem-
ployment among the unemployed but also enhance the mental health of the job
seekers. It is therefore of interest to assess the indirect effect of the interven-
tion on mental health through job search efficacy and its direct effect acting
through other pathways. We will revisit this example in Chapter 27.4.2 later.
27.2
Nested Potential Outcomes
27.2.1
Natural Direct and Indirect Effects
Below we drop the index i for unit i and assume all random variables are IID
draws from a superpopulation. For simplicity, we focus on a binary treatment
Z.
We first consider the hypothetical intervention on z and define potential
mediators and outcomes corresponding to the intervention on z:
{M(z), Y (z) : z = 0, 1}.
We then consider hypothetical intervention on both z and m and define po-
1Recall Chapter 17 for Fisher’s hypothesis of a common genetic factor that affects the
smoking behavior and lung cancer simultaneously.
