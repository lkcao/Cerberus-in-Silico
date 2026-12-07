# VI Causal Mechanisms with Post-Treatment Variables > Mediation Analysis: Natural Direct and Indirect Effects > The Mediation Formula Under Linear Models

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 400-403. Cite as [Ding/179_the_mediation_formula_under_linear_models.md p.N].

<!-- p.400 -->
374
27
Mediation Analysis: Natural Direct and Indirect Effects
27.4
The Mediation Formula Under Linear Models
Theorem 27.1 gives the nonparametric identification formula for mediation
analysis. It allows us to derive various formulas for mediation analysis under
different models. I will introduce the famous Baron–Kenny method under lin-
ear models below. VanderWeele (2015) gives explicit formulas for the natural
direct and indirect effects for many commonly used models. I relegate the
details of other models to Section 27.6.
27.4.1
The Baron–Kenny Method
X

β2

θ4

Z
β1
/
θ1
=
M
θ2
/ Y
indirect effect: β1θ2
direct effect: θ1
FIGURE 27.3: The Baron–Kenny method for mediation under linear models
The Baron–Kenny method assumes the following linear models for the
mediator and outcome given the treatment and covariates.
Assumption 27.6 (linear models for the Baron–Kenny method) Both
the mediator and outcome follow linear models:

E(M | Z, X)
=
β0 + β1Z + βT
2X,
E(Y | Z, M, X)
=
θ0 + θ1Z + θ2M + θT
4X.
Under these linear models, the formulas for the natural direct and indirect
effects simplify to functions of the coefficients.
Corollary 27.3 (Baron–Kenny formulas for mediation) Under Assump-
tions 27.2–27.5 and 27.6, we have
nde = θ1,
nie = θ2β1.
The formulas in Corollary 27.3 are intuitive based on Figure 27.3. The

<!-- p.401 -->
27.4 The Mediation Formula Under Linear Models
375
direct effect equals the coefficient on the path Z →Y , and the indirect effect
equals the product of the coefficients on the path Z →M →Y . I give the
proof below based on Theorem 27.1.
Proof of Corollary 27.3: The conditional NDE equals
nde(x) =
X
m
θ1pr(M = m | Z = 0, X = x) = θ1
and the conditional NIE equals
nie(x)
=
X
m
(θ0 + θ1 + θ2m + θT
4x)
×{pr(M = m | Z = 1, X = x) −pr(M = m | Z = 0, X = x)}
=
θ2{E(M = m | Z = 1, X = x) −E(M = m | Z = 0, X = x)}
=
θ2β1,
which do not depend on x. Therefore, they are also the formulas for the
unconditional natural direct and indirect effects.
□
If we obtain OLS estimators of these coefficients, we can estimate the direct
and indirect effects by
ˆ
nde = ˆθ1,
ˆ
nie = ˆθ2 ˆβ1,
which is called the Baron–Kenny method (Judd and Kenny, 1981; Baron and
Kenny, 1986) although it had several antecedents (e.g., Hyman, 1955; Alwin
and Hauser, 1975; Judd and Kenny, 1981; Sobel, 1982).
Standard software packages report the standard error of
ˆ
nde from OLS.
Sobel (1982, 1986) used the delta method to obtain the standard error of ˆ
nie.
Based on the formula in Example A.2, the asymptotic variance of ˆθ2 ˆβ1 equals
var(ˆθ2)β2
1 + θ2
2var(ˆβ1). So the estimated variance is
ˆ
var(ˆθ2)ˆβ2
1 + ˆθ2
2 ˆ
var(ˆβ1).
Testing the null hypothesis of nie based on ˆθ2 ˆβ1 and the estimated variance
above is called Sobel’s test in the literature of mediation analysis.
27.4.2
An Example
We can easily implement the Baron–Kenny method via the following code.
library("car")
BKmediation = function(Z, M, Y, X)
{
## two
regressions
and
coefficients
mediator.reg
= lm(M ~ Z + X)
mediator.Zcoef = mediator.reg$coef [2]
mediator.Zse
= sqrt(hccm(mediator.reg)[2, 2])

<!-- p.402 -->
376
27
Mediation Analysis: Natural Direct and Indirect Effects
outcome.reg
= lm(Y ~ Z + M + X)
outcome.Zcoef
= outcome.reg$coef [2]
outcome.Zse
= sqrt(hccm(outcome.reg)[2, 2])
outcome.Mcoef
= outcome.reg$coef [3]
outcome.Mse
= sqrt(hccm(outcome.reg)[3, 3])
## Baron -Kenny
point
estimates
NDE = outcome.Zcoef
NIE = outcome.Mcoef*mediator.Zcoef
## Sobel ’s variance
estimate
based the delta
method
NDE.se = outcome.Zse
NIE.se = sqrt(outcome.Mse^2*mediator.Zcoef ^2 +
outcome.Mcoef ^2*mediator.Zse ^2)
res = matrix(c(NDE , NIE ,
NDE.se , NIE.se ,
NDE/NDE.se , NIE/NIE.se),
2, 3)
rownames(res) = c("NDE", "NIE")
colnames(res) = c("est", "se", "t")
res
}
Revisiting Example 27.3, we obtain the following estimates for the direct
and indirect effects:
> jobsdata = read.csv("jobsdata.csv")
> Z = jobsdata$treat
> M = jobsdata$job_seek
> Y = jobsdata$depress2
> getX
= lm(treat ~ econ_hard + depress1 +
+
sex + age + occp + marital +
+
nonwhite + educ + income ,
+
data = jobsdata)
> X = model.matrix(getX)[,
-1]
> res = BKmediation(Z, M, Y, X)
> round(res , 3)
est
se
t
NDE
-0.037 0.042
-0.885
NIE
-0.014 0.009
-1.528
Both the estimates for the direct and indirect effects are negative although
they are insignificant.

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
