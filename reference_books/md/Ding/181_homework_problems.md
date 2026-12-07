# VI Causal Mechanisms with Post-Treatment Variables > Mediation Analysis: Natural Direct and Indirect Effects > Homework problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 403-407. Cite as [Ding/181_homework_problems.md p.N].

<!-- p.403 -->
27.6 Sensitivity analysis
377
27.5
Sensitivity analysis
Mediation analysis relies on strong and untestable assumptions. One crucial
assumption is that there is no unmeasured confounding among the treatment,
mediator, and outcome. Various sensitivity analysis methods appeared in the
literature. In particular, Ding and Vanderweele (2016) proposed Cornfield-
type sensitivity bounds, and Zhang and Ding (2022) proposed a sensitivity
analysis method tailored to the Baron–Kenny method based on linear struc-
tural equation models. These are beyond the scope of this book.
27.6
Homework problems
27.1
Robins and Greenland (1992)’s clarification of the units based on nested
potential outcomes
Assume (Z, M, Y ) are all binary. Based on the joint value of
M(1), M(0), Y (1, M1), Y (1, M0), Y (0, M1), Y (0, M0),
how many types of units do we have?
If we assume monotonicity of Z on M, that is,
M(1) ≥M(0),
then how many types of units do we have?
If we further assume monotonicity of Z and M on Y , that is,
Y (1, m) ≥Y (0, m),
Y (z, 1) ≥Y (z, 0)
for all z and m, then how many types of units do we have?
27.2
Sequential randomization and joint randomization
Show (27.1) is equivalent to Assumptions 27.2 and 27.3.
27.3
Verifying the assumptions for mediation analysis
Show that Assumptions 27.2–27.5 hold under the data generating process in
Example 27.4. Also show that if we allow εM and εY to be εM(z) and εY (z, m),
then Assumptions 27.2–27.5 can fail.
27.4
Another set of assumptions for the mediation formula
Imai et al. (2010) invoked the following set of assumptions to derive the me-
diation formula.

<!-- p.404 -->
378
27
Mediation Analysis: Natural Direct and Indirect Effects
Assumption 27.7 We have
{Y (z, m), M(z′)}
Z | X
and
Y (z, m)
M(z′) | (Z = z′, X)
for all z, z′, m.
Theorem 27.2 Under Assumption 27.7, the mediation formula in Theorem
27.1 holds.
Prove Theorem 27.2.
27.5
Difference method and product method are identical
In the main text, we first obtain the OLS fits

ˆ
Mi
=
ˆβ0 + ˆβ1Zi + ˆβT
2Xi,
ˆYi
=
ˆθ0 + ˆθ1Zi + ˆθ2Mi + ˆθT
4Xi.
The estimate for the NIE is the product ˆθ2 ˆβ1, which is called the product
method.
Alternatively, we can first obtain OLS fits:
 ˆYi
=
ˆα0 + ˆα1Zi + ˆαT
1Xi,
ˆYi
=
ˆθ0 + ˆθ1Zi + ˆθ2Mi + ˆθT
4Xi.
Another estimate for the NIE is the difference ˆα1 −ˆθ1, which is called the
difference method.
Show that ˆα1 −ˆθ1 = ˆθ2 ˆβ1.
Remark: Recall Cochran’s formula in Problem 16.2.
27.6
Natural indirect effect with a binary mediator
Prove Corollary 27.2.
27.7
With treatment-outcome interaction on the outcome
VanderWeele (2015) suggested using the following linear models:

E(M | Z, X)
=
β0 + β1Z + βT
2X,
E(Y | Z, M, X)
=
θ0 + θ1Z + θ2M + θ3ZM + θT
4X,
where the outcome model has the interaction term between the treatment and
the mediator.
Under the above linear models, show that
nde = θ1 + θ3{β0 + βT
2E(X)},
nie = (θ2 + θ3)β1.

<!-- p.405 -->
27.6 Homework problems
379
How do we estimate nde and nie with IID data?
Remark: Consider the simple case with a binary Z and binary M. Under
the linear models, the average causal effect of Z of M equals β1, and the aver-
age causal effect of M on Y equals θ2 + θ3E(Z). Therefore, it is possible that
both of these effects are positive, but the natural indirect effect is negative.
For instance:
β1 = 1,
θ2 = 1,
θ3 = −1.5,
E(Z) = 0.5.
This is somewhat paradoxical and can be called the mediator paradox. Chen
et al. (2007) reported a related surrogate endpoint paradox or intermediate
variable paradox.
27.8
Mediation analysis with continuous mediator and binary outcome
Consider the following Normal linear model for the mediator and logistic
model for the binary outcome:

M | Z, X
∼
N(β0 + β1Z + βT
2X, σ2
M),
logit{pr(Y = 1 | Z, M, X)}
=
θ0 + θ1Z + θ2M + θT
4X,
where logit(w) = log{w/(1−w)} with inverse expit(w) = (1+e−w)−1. Express
nde and nie in terms of the model parameters and the distribution of X. How
do we estimate nde and nie with IID data?
27.9
Mediation analysis with binary mediator and continuous outcome
Consider the following logistic model for the binary mediator and linear model
for the outcome:

logit{pr(M = 1 | Z, X)}
=
β0 + β1Z + βT
2X,
E(Y | Z, M, X)
=
θ0 + θ1Z + θ2M + θT
4X.
Under these models, show that
nde = θ1,
nie = θ2E

expit(β0 + β1 + βT
2X) −expit(β0 + βT
2X)
	
.
How do we estimate nde and nie with IID data?
27.10
Mediation analysis with binary mediator and outcome
Consider the following logistic models for the binary mediator and outcome:

logit{pr(M = 1 | Z, X)}
=
β0 + β1Z + βT
2X,
logit{pr(Y = 1 | Z, M, X)}
=
θ0 + θ1Z + θ2M + θT
4X.
Express nde and nie in terms of the model parameters and the distribution
of X. How do we estimate nde and nie with IID data?

<!-- p.406 -->
380
27
Mediation Analysis: Natural Direct and Indirect Effects
27.11
Modify the definitions to drop the cross-world independence
Define
Y (z, FMz′|X) =
Z
Y (z, m)f(Mz′ = m | X)dm
as the potential outcome under treatment z and a random draw from the
distribution of Mz′ | X. With a discrete M, the definition simplifies to
Y (z, FMz′|X) =
X
m
Y (z, m)pr(Mz′ = m | X).
The key difference between Y (z, Mz′) and Y (z, FMz′|X) is that Mz′ is the
potential mediator for the same unit whereas FMz′|X is a random draw from
the conditional distribution of the potential mediator in the whole population.
Define the natural direct and indirect effects as
nde = E{Y (1, FM0|X)−Y (0, FM0|X)},
nie = E{Y (1, FM1|X)−Y (1, FM0|X)}.
Show that under Assumptions 27.2–27.4, the identification formulas for
nde and nie remain the same as in the main text.
Remark: Modifying the definitions of the nested potential outcomes al-
lows us to relax the strong cross-world independence assumption but weakens
the interpretation of the natural direct and indirect effects. See VanderWeele
(2015) for more discussion and VanderWeele and Tchetgen Tchetgen (2017)
for an application to a more complex setting with time-varying treatment and
mediator.
27.12
Connections between principal stratification and mediation analysis
VanderWeele (2008) and Forastiere et al. (2018) reviewed and compared prin-
cipal stratification and mediation analysis.

<!-- p.407 -->
28
Controlled Direct Effect
The formulation of mediation analysis in Chapter 27 relies on the nested po-
tential outcomes, and fundamentally, some nested potential outcomes are not
observable in any physical experiments. If we stick to the Popperian philosophy
of science reviewed in Chapter 27.2.2, we should only define causal parame-
ters in terms of quantities that are observable under some experiments. This
chapter discusses an alternative view of causal inference with an intermediate
variable. In this view, we only define the direct effect but can not define the
indirect effect.
28.1
Definition of the controlled direct effect
We view Z and M as two treatment factors that can be manipulated, and
define potential outcomes Y (z, m) for z = 0, 1 and m ∈M. Based on these
potential outcomes, we can define the controlled direct effect (CDE) below.
Definition 28.1 (CDE) Define
cde(m) = E{Y (1, m) −Y (0, m)}.
By definition, cde(m) is the average causal effect of the treatment if
the intermediate variable is fixed at m. The parameter cde(m) can capture
the direct effect of the treatment holding the mediator at m. However, this
formulation cannot capture the indirect effect. In particular, the parameter
E{Y (z, 1) −Y (z, 0)} only measures the effect of the mediator on the outcome
holding the treatment at z. This is not a meaningful definition of the indirect
effect.
28.2
Identification and estimation of the controlled di-
rect effect
To identify cde(m), we need the following assumption, which requires that Z
and M are jointly randomized given X.
381
