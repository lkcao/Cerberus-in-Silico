# III Observational studies > Observational Studies, Selection Bias, and Nonparametric Identification of Causal Effects > Motivating Examples

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 165-167. Cite as [Ding/070_motivating_examples.md p.N].

<!-- p.165 -->
10
Observational Studies, Selection Bias, and
Nonparametric Identification of Causal
Effects
Cochran (1965) summarized two common characteristics of observational
studies:
1.
the objective is to elucidate cause-and-effect relationships;
2.
it is not feasible to use controlled experimentation.
The first characteristic is identical to that of randomized experiments dis-
cussed in Part II of this book, but the second differs fundamentally from
randomized experiments.
Dorn (1953) suggested that the planner of an observational study should
always ask the following question:
How would the study be conducted if it were possible to do it by controlled
experimentation?
It is always helpful to follow Dorn (1953)’s suggestion because the potential
outcomes framework has an intrinsic link to an experiment, either a real exper-
iment or a thought experiment. Part III of this book will discuss causal infer-
ence with observational studies. It will clarify the fundamental differences be-
tween observational studies and randomized experiments. Nevertheless, many
ideas of causal inference with observational studies are deeply connected to
those with randomized experiments.
10.1
Motivating Examples
Example 10.1 (job training program) LaLonde (1986) was interested in
the causal effect of a job training program on earnings. He compared the results
based on a randomized experiment to the results based on observational stud-
ies. We have used the experimental data before, which is the lalonde dataset
in the Matching package. We have also used an observational counterpart
cps1re74.csv in Chapter 1.2.1 and Problem 1.4. LaLonde (1986) found that
139

<!-- p.166 -->
140
10 Observational Studies
many traditional statistical or econometric methods for observational studies
gave quite different estimates compared with the estimates based on the exper-
imental data. Dehejia and Wahba (1999) re-analyzed the data using methods
motivated by causal inference, and found that those methods can recover the
experimental gold standard well. Since then, this has become a canonical ex-
ample in causal inference with observational studies.
Example 10.2 (smoking and homocysteine) Bazzano et al. (2003) com-
pared the homocysteine1 levels in daily smokers and non-smokers based on the
data from the National Health and Nutrition Examination Survey (NHANES)
2005–2006. Rosenbaum (2018) documented the data as homocyst in the pack-
age senstrat. The dataset has the following important covariates:
female
1=female, 0=male
age3
three age categories: 20–39, 40–50, ≥60
ed3
three education categories: < high school, high school, some college
bmi3
three BMI categories: <30, [30, 35), ≥35
pov2
TRUE=income at least twice the poverty level, FALSE otherwise
Example 10.3 (school meal program and body mass index) Chan et al.
(2016) used a subsample of the data from NHANES 2007–2008 to study
whether participation in school meal programs led to an increase in BMI for
school children. They documented the data as nhanes_bmi in the package ATE.
The dataset has the following important covariates:
age
Age
ChildSex
Sex (1: male, 0: female)
black
Race (1: black, 0: otherwise)
mexam
Race (1: Hispanic: 0 otherwise)
pir200 plus
Family above 200% of the federal poverty level
WIC
Participation in the special supplemental nutrition program
Food Stamp
Participation in food stamp program
fsdchbi
Childhood food security
AnyIns
Any insurance
RefSex
Sex of the adult respondent (1: male, 0: female)
RefAge
Age of the adult respondent
A common feature of Examples 10.1–10.3 is that we are interested in esti-
mating the causal effect of a nonrandomized treatment on an outcome. They
are all from observational studies.
1Homocysteine is a type of amino acid. A high level of homocysteine in the blood is
regarded as a marker of cardiovascular disease.

<!-- p.167 -->
10.2 Causal effects and selection bias under the potential outcomes framework 141
10.2
Causal effects and selection bias under the potential
outcomes framework
For unit i (i = 1, . . . , n), we have pretreatment covariates Xi, a binary treat-
ment indicator Zi, and an observed outcome Yi with two potential outcomes
Yi(1) and Yi(0) under the treatment and control, respectively. For simplicity,
we assume
{Xi, Zi, Yi(1), Yi(0)}n
i=1
IID
∼{X, Z, Y (1), Y (0)}.
So we can drop the subscript i for quantities of this population. The causal
effects of interest are the average causal effect
τ = E{Y (1) −Y (0)},
the average causal effect on the treated units
τT = E{Y (1) −Y (0) | Z = 1},
and the average causal effect on the control units:
τC = E{Y (1) −Y (0) | Z = 0}.
By the linearity of the expectation, we have
τT
=
E{Y (1) | Z = 1} −E{Y (0) | Z = 1}
=
E(Y | Z = 1) −E{Y (0) | Z = 1}
and
τC
=
E{Y (1) | Z = 0} −E{Y (0) | Z = 0}
=
E{Y (1) | Z = 0} −E(Y | Z = 0).
In the above two formulas of τT and τC, the quantities E(Y | Z = 1) and
E(Y | Z = 0) are directly estimable from the data, but the quantities E{Y (0) |
Z = 1} and E{Y (1) | Z = 0} are not. The latter two are counterfactuals
because they are the means of the potential outcomes corresponding to the
treatment level that is the opposite of the actual received treatment.
The simple difference in means, also known as the prima facie2 causal
effect,
τPF
=
E(Y | Z = 1) −E(Y | Z = 0)
=
E{Y (1) | Z = 1} −E{Y (0) | Z = 0}
2It is a Latin phrase, which means “based on the first impression” or “accepted as correct
until proved otherwise.” Holland (1986) used this phrase.
