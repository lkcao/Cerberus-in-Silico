# VI Causal Mechanisms with Post-Treatment Variables > Mediation Analysis: Natural Direct and Indirect Effects > Nested Potential Outcomes

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 392-396. Cite as [Ding/177_nested_potential_outcomes.md p.N].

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

<!-- p.393 -->
27.2 Nested Potential Outcomes
367
tential outcomes corresponding to the interventions on z and m:
{Y (z, m) : z = 0, 1; m ∈M},
where M contains all possible values of m. Robins and Greenland (1992) and
Pearl (2001) further consider the nested potential outcomes corresponding to
intervention on z and m = M(z′):
{Y (z, Mz′) : z = 0, 1; z′ = 0, 1}
where I write M(z′) as Mz′ to avoid excessive parentheses. The notation
Y (z, Mz′) is the hypothetical outcome if the treatment were set at level z
and the mediator were set at its potential level M(z′) under treatment z′.
Importantly, z and z′ can be different. With a binary treatment, we have four
nested potential outcomes in total:
{Y (1, M1), Y (1, M0), Y (0, M1), Y (0, M0)}.
The nested potential outcome Y (1, M1) is the hypothetical outcome if the
treatment were set at z = 1 and the mediator were set at what would happen
under z = 1. Similarly, Y (0, M0) is the outcome if the treatment were set at
z = 0 and the mediator were set at what would happen under z = 0. It would
be surprising if Y (1, M1) ̸= Y (1) or Y (0, M0) ̸= Y (0). Therefore, we make the
following composition assumption throughout this chapter.
Assumption 27.1 (composition) Y (z, Mz) = Y (z) for z = 0, 1.
The composition assumption cannot be proved. It is indeed an assumption.
Without causing philosophical debates, we can even define Y (1) as Y (1, M1),
and define Y (0) as Y (0, M0). Then by definition, Assumption 27.1 holds.
The nested potential outcome Y (1, M0) is the hypothetical outcome if the
unit received treatment 1 but its mediator were set at its natural value M0
without the treatment. Similarly, Y (0, M1) is the hypothetical outcome if the
unit received control 0 but its mediator were set at its natural value M1 under
the treatment. They are two cross-world counterfactual terms and are useful
for defining the direct and indirect effects.
Definition 27.1 (total, direct and indirect effects) Define the total ef-
fect of the treatment on the outcome as
τ = E{Y (1) −Y (0)}.
Define the natural direct effect as
nde = E{Y (1, M0) −Y (0, M0)}.
Define the natural indirect effect as
nie = E{Y (1, M1) −Y (1, M0)}.

<!-- p.394 -->
368
27
Mediation Analysis: Natural Direct and Indirect Effects
The total effect is the standard average causal effect of Z on Y . The nat-
ural direct effect measures the effect of the treatment on the outcome if the
mediator were set at the natural value M0 without the intervention. The nat-
ural indirect effect measures the effect of the treatment through changing the
mediator if the treatment itself were set at z = 1. Under the composition
assumption, the natural direct and indirect effects reduce to
nde = E{Y (1, M0) −Y (0)},
nie = E{Y (1) −Y (1, M0)},
and therefore, we can decompose the total effect as the sum of the natural
direct and indirect effects.
Proposition 27.1 By Definition 27.1 and Assumption 27.1, we have
τ = nde + nie.
Mathematically, we can also define the natural indirect effect as
E{Y (0, M1) −Y (0, M0)} where the treatment is fixed at 0. However, this
definition does not lead to the decomposition in Proposition 27.1.
Unfortunately, the nest potential outcome Y (1, M0) is not an easy quantity
to understand due to the cross-world nature of the interventions: the treatment
is set at z = 1 but the mediator is set at its natural value M0 under treatment
z = 0. Clearly, these two interventions on the treatment cannot simultaneously
happen in any realized experiment. To understand the cross-world potential
outcome Y (1, M0), we need to imagine the existence of parallel worlds as
shown in Figure 27.2. Let’s focus on Y (1, M0). When the treatment is set at
z = 1, the mediator must take value M1. If at the same time, we want to
set the mediator at m = M0, we must know the value of M0 for the same
unit from another experiment in the parallel world. This can be an unrealistic
physical experiment because it requires that the same unit is intervened at
two different levels of the treatment. Under some strong assumptions about
the homogeneity of units, we may use another unit’s mediator value under
control as a proxy for M0.
27.2.2
Metaphysics or Science
Causal inference is hard, and there is no agreement even on its mathemati-
cal notation. Robins and Greenland (1992) and Pearl (2001) used the nested
potential outcomes to define the natural direct and indirect effects. However,
Frangakis and Rubin (2002) called Y (1, M0) and Y (0, M1) a priori counter-
factuals because we can not observe them in any physical experiments. In this
sense, they do not exist a priori. According to Popper (1963), a way to distin-
guish science and metaphysics is the falsifiability of the statements. That is,
if a statement is not falsifiable based on any physical experiments or observa-
tions, then it is not a scientific but rather a metaphysical statement. Because
we can not observe Y (1, M0) and Y (0, M1) in any experiments, we can not

<!-- p.395 -->
27.3 Nested Potential Outcomes
369
falsify any statements involving them except for the trivial ones (e.g., some
outcomes are binary, or continuous, or bounded). Therefore, a strict Popperian
statistician would view mediation analysis as metaphysics.
More strikingly, Dawid (2000) criticized the potential outcomes framework
to be metaphysical, and he called Rubin’s “Science Table” defined in Chapter
2.2 a “metaphysical array.” This is a critique on not only the a priori counter-
factuals Y (1, M0) and Y (0, M1) but also the simpler potential outcomes Y (1)
and Y (0). Dawid (2000) argued that because we can never observe Y (1) and
Y (0) jointly, then introducing the notation {Y (1), Y (0)} is a metaphysical ac-
tivity. He is correct about the metaphysical nature of the joint distribution of
pr{Y (1), Y (0)}, but he is incorrect about the marginal distributions. Based on
the observed data, we indeed can falsify some statements about the marginal
distributions, although we cannot falsify any statements about the joint dis-
tribution.2 Therefore, even according to Popper (1963), Rubin’s Science Table
is not metaphysical because it has some nontrivial falsifiable implications al-
though not all implications are falsifiable. This is the fundamental difference
between {Y (1), Y (0)} and {Y (1, M0), Y (0, M1)}.
intervetion z = 0
intervetion z = 1
parallel worlds
M0
Y(0) = Y(0,M0)
M1
Y(1) = Y(1,M1)
world 0
world 0′ 
world 1
world 1′ 
intervention m = M0
Y(z, m) = Y(1,M0)
intervention m = M1
Y(z, m) = Y(0,M1)
cross-world communications
FIGURE 27.2: Cross-world potential outcomes Y (1, M0) and Y (0, M1)
2By the probability theory, given the marginal distributions of pr(Y (1) ≤y1) and
pr(Y (0) ≤y0), we can bound the joint distribution of pr(Y (1) ≤y1, Y (0) ≤y0) by the
Frechet–Hoeffding inequality:
max{0, pr(Y (1) ≤y1) + pr(Y (0) ≤y0) −1}
≤
pr(Y (1) ≤y1, Y (0) ≤y0)
≤
min{pr(Y (1) ≤y1), pr(Y (0) ≤y0)}.
This is often a loose inequality. Unfortunately, we do not have any information beyond this
inequality without imposing additional assumptions.

<!-- p.396 -->
370
27
Mediation Analysis: Natural Direct and Indirect Effects
27.3
The Mediation Formula
Pearl (2001)’s mediation formula relies on the following four assumptions. The
first three essentially assume that the treatment and the mediator are both
randomized conditional on observed covariates.
Assumption 27.2 There is no treatment-outcome confounding:
Z
Y (z, m) | X
for all z and m.
Assumption 27.3 There is no mediator-outcome confounding:
M
Y (z, m) | (X, Z)
for all z and m.
Assumptions 27.2 and 27.3 together are often called sequential ignorability.
They are equivalent to the assumption that (Z, M) are jointly randomized
conditioning on X:
(Z, M)
Y (z, m) | X
(27.1)
for all z and m. I leave the proof of (27.1) as Problem 27.2.
Assumption 27.4 There is no treatment-mediator confounding:
Z
M(z) | X
for all z.
The last assumption is the cross-world independence.
Assumption 27.5 There is no cross-world independence between the poten-
tial outcomes and potential mediators:
Y (z, m)
M(z′) | X
for all z, z′ and m.
Assumptions 27.2–27.4 are very strong, but at least they hold under exper-
iments with randomized treatment and mediator. Assumption 27.5 is stronger
because no physical experiment can ensure it. Because we can never observe
Y (z, m) and M(z′) in any experiment if z ̸= z′, Assumption 27.5 can never
be validated so it is fundamentally metaphysical.
I give an example below in which Assumptions 27.2–27.5 all hold.
