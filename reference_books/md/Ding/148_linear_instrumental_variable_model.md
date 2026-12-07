# V Instrumental variables > An Econometric Perspective of the Instrumental Variable > Linear Instrumental Variable Model

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 345-346. Cite as [Ding/148_linear_instrumental_variable_model.md p.N].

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

<!-- p.346 -->
320
23 An Econometric Perspective of the Instrumental Variable
The mathematical requirement (23.3) seems simple. However, it is a
key challenge in empirical research to find such a variable Z that satisfies
(23.3). Since the condition (23.3) involves the unobservable ε, it is generally
untestable.
23.4
The Just-Identified Case
We first consider the case in which Z and D have the same dimension and
E(ZDT) has full rank. The condition E(εZ) = 0 implies that
E{Z(Y −DTβ)} = 0.
Solve the linear equations to obtain
E(ZY ) = E(ZDT)β =⇒β = E(ZDT)−1E(ZY )
if E(ZDT) is not degenerate. The OLS is a special case if E(εD) = 0, i.e., D
acts as an IV for itself. The resulting moment estimator is
ˆβiv =
 n
X
i=1
ZiDT
i
!−1
n
X
i=1
ZiYi.
(23.4)
It can be insightful to work out the details for the case with a scalar D
and Z. See Example 23.7 below.
Example 23.7 In the simple case with an intercept and scalar D and Z, we
have the model
 Y = α + βD + ε,
E(ε) = 0,
cov(ε, Z) = 0,
Under this model, we have
cov(Z, Y ) = βcov(Z, D)
which implies
β = cov(Z, Y )
cov(Z, D).
Standardize the numerator and denominator by var(Z) to obtain
β = cov(Z, Y )/var(Z)
cov(Z, D)/var(Z),
which equals the ratio between the coefficients of Z in the OLS fits of Y and D
