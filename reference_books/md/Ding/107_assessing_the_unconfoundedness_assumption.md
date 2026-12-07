# IV Difficulties and challenges of observational studies > Difficulties of Unconfoundedness in Observational Studies for Causal Effects > Assessing the unconfoundedness assumption

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 246-249. Cite as [Ding/107_assessing_the_unconfoundedness_assumption.md p.N].

<!-- p.246 -->
22016 Difficulties of Unconfoundedness in Observational Studies for Causal Effects
If we have a causal diagram
X

&
U

x
Z
/ Y
we can read it as the following data-generating process:









X ∼FX(x),
U ∼FU(u),
Z = fZ(X, U, εZ),
Y (z) = fY (X, U, z, εY (z)),
where εZ
εY (z) for both z = 0, 1. We can easily read from the equations
that Z
Y (z) | (X, U) but Z / Y (z) | X, i.e., the unconfoundedness assump-
tion holds conditional on (X, U) but does not hold conditional on X only.
In this case, U is an unmeasured confounder. In this diagram, U is called an
unmeasured confounder.
16.2
Assessing the unconfoundedness assumption
The unconfoundedness assumption
Z
Y (1) | X,
Z
Y (0) | X
implies that
pr{Y (1) | Z = 1, X}
=
pr{Y (1) | Z = 0, X},
pr{Y (0) | Z = 1, X}
=
pr{Y (0) | Z = 0, X}.
So the unconfoundedness assumption basically requires that the counter-
factual distribution pr{Y (1) | Z = 0, X} equals the observed distribution
pr{Y (1) | Z = 1, X}, and the counterfactual distribution pr{Y (0) | Z = 1, X}
equals the observed distribution pr{Y (0) | Z = 0, X}. Because the coun-
terfactual distributions are not directly identifiable from the data, the un-
confoundedness assumption is fundamentally untestable without additional
assumptions. I will discuss two strategies to assess the unconfoundedness as-
sumption. Here, “assess” is a weaker notion than “test”. The former is referred
to as supplementary analysis that supports or undermines the initial analysis,
but the latter is referred to as formal statistical testing.

<!-- p.247 -->
16.2 Assessing the unconfoundedness assumption
221
16.2.1
Using negative outcomes
Assume that Y n is an outcome similar to Y and ideally, shares the same
confounding structure as Y . If we believe Z
Y (z) | X, then we also tend to
believe Z
Y n(z) | X. Moreover, we know, a priori, the effect of Z on Y n:
τ(Z →Y n) = E{Y n(1) −Y n(0)}.
An important example is that τ(Z →Y n) = 0. A causal diagram satisfying
these requirements is below:
X
~
 
/ Y n
Z
/ Y
Example 16.1 Cornfield et al. (1959) studied the causal role of cigarette
smoking on lung cancer based on observational studies. They controlled for
many important background variables but it is still possible to have some un-
measured confounders biasing the observed effects. To strengthen the evidence
for causation, they also reported the effect of cigarette smoking on car acci-
dents, which was close to zero, the anticipated effect based on biology. So even
if they could not rule out unmeasured confounding in the analysis, this sup-
plementary analysis based on a negative outcome makes the evidence of the
causal effect of cigarette smoking on lung cancer stronger.
Example 16.2 Imbens and Rubin (2015) suggested using the lagged outcome
as a negative outcome. In most cases, it is reasonable to believe that the lagged
outcome and the outcome have a similar confounding structure. Since the
lagged outcome happens before the treatment, the average causal effect on it
must be 0. However, their suggestion should be used with caution since in most
studies we simply treat lagged outcomes as an observed confounder.
In some sense, the covariate balance check in Chapter 11 is a special case
of using negative controls. Similar to the problem of using lagged outcomes as
negative controls, those covariates are usually a part of the unconfoundedness
assumption. Therefore, the failure of the covariate balance check does not really
falsify the unconfoundedness assumption but rather the model specification of
the propensity score.
Example 16.3 Observational studies of elderly persons have shown that vac-
cination against influenza remarkably reduces one’s risk of pneumonia/in-
fluenza hospitalization and all-cause mortality in the following season, after
adjustment for measured covariates. Jackson et al. (2006) were skeptical about
the large magnitude and thus conducted supplementary analysis on negative
outcomes. Vaccination often begins in the fall, but influenza transmission is
often minimal until the winter. Based on biology, the effect of vaccination
should be most prominent during influenza season. But Jackson et al. (2006)

<!-- p.248 -->
22216 Difficulties of Unconfoundedness in Observational Studies for Causal Effects
found a greater effect before the influenza season, suggesting that the observed
effect is due to unmeasured confounding.
Jackson et al. (2006) seems the most convincing one since the influenza-
related outcomes before and during the influenza season should have simi-
lar confounding patterns. Cornfield et al. (1959)’s additional evidence seems
weaker since car accidents and lung cancer have very different causal mecha-
nisms with respect to cigarette smoking. In fact, Fisher (1957)’s critique was
that the relationship between cigarette smoking on lung cancer may be due
to an unobserved genetic factor (see Chapter 17). Such a genetic factor might
affect cigarette smoking and lung cancer simultaneously, but it seems unlikely
that it also affects car accidents.
Lipsitch et al. (2010) is a recent article on negative outcomes. Rosenbaum
(1989) discussed the role of known effects in causal inference.
16.2.2
Using negative exposures
Negative exposures are duals of negative outcomes. Assume Zn is a treatment
variable similar to Z and shares the same confounding structure as Z. If we
believe Z
Y (z) | X, then we tend to believe Zn
Y (z) | X. Moreover, we
know, a priori, the effect of Zn on Y
τ(Zn →Y ) = E{Y (1n) −Y (0n)}.
An important example is that τ(Zn →Y ) = 0. A causal diagram satisfying
these requirements is below:
Zn
X
o
~
 
Z
/ Y
Example 16.4 Sanderson et al. (2017) give many examples of negative ex-
posures in determining the effect of intrauterine exposure on later outcomes
by comparing the association of maternal exposure during pregnancy with the
outcome of interest, with the association of paternal exposure with the same
outcome. They review studies on the effect of maternal and paternal smoking
on offspring outcomes, and studies on the effect of maternal and paternal BMI
on later offspring BMI and autism spectrum disorder. In these examples, we
expect the association of maternal exposure with the outcome to be larger than
that of paternal exposure with the outcome.
16.2.3
Summary
The unconfoundedness assumption is fundamentally untestable without ad-
ditional assumptions. Although negative outcomes and negative controls in

<!-- p.249 -->
16.3 Problems of over-adjustment
223
observational studies cannot prove or disprove unconfoundedness, using them
in supplementary analyses can strengthen the evidence for causation. How-
ever, it is often non-trivial to conduct this type of supplementary analysis
because it involves more data and more importantly, a deeper understand-
ing of the causal problems to find convincing negative outcomes and negative
controls.
16.3
Problems of over-adjustment
We have discussed many methods for estimating causal effects under the un-
confoundedness assumption:
Z
{Y (1), Y (0)} | X.
This is an assumption conditioning on X. It is crucial to select the right set
of X that ensures the conditional independence. Rosenbaum (2002b) wrote
that “there is no reason to avoid adjustment for a variable describing subjects
before treatment.” Similarly, Rubin (2007) wrote that “typically, the more
conditional an assumption, the more acceptable it is.” Both argued that we
should control for all observed pretreatment covariates. VanderWeele and Sh-
pitser (2011) called it the pretreatment criterion. Pearl disagreed with this
recommendation and gave two counterexamples below.
16.3.1
M-bias
M-bias appears in the following causal diagram with an M-structure:
U1

 
U2

~
X
Z
Y
We can read from the diagram the data-generating process:









U1
U2,
X = fX(U1, U2, εX),
Z = fZ(U1, εZ),
Y = Y (z) = fY (U2, εY ),
where (εX, εZ, εY ) are independent random error terms. In the above causal
