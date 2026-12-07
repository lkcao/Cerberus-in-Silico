# Objective function module

Source: Bates, Machler, Bolker & Walker (2015) Fitting Linear Mixed-Effects Models Using lme4, Journal of Statistical Software 67(1). PDF pages 13-24. Cite as [JSSlme4/002_objective_function_module.md p.N].

<!-- p.13 -->
Journal of Statistical Software
13
R> thetanew <- round(runif(length(theta)), 1)
we may update Lambdat as follows,
R> Lambdati@x <- thetanew[Lind]
Section 3.6 describes the process of updating the relative covariance factor in more detail.
3. Objective function module
3.1. Model reformulation for improved computational stability
In our initial formulation of the linear mixed model (Equations 2, 3, and 4), the covari-
ance parameter vector, θ, appears only in the marginal distribution of the random eﬀects
(Equation 3). However, from the perspective of computational stability and eﬃciency, it is
advantageous to reformulate the model such that θ appears only in the conditional distribu-
tion for the response vector given the random eﬀects. Such a reformulation allows us to work
with singular covariance matrices, which regularly arise in practice (e.g., during intermediate
steps of the nonlinear optimizer, Section 4).
The reformulation is made by deﬁning a spherical4 random-eﬀects variable, U, with distribu-
tion
U ∼N(0, σ2Iq).
(10)
If we set
B = ΛθU,
(11)
then B will have the desired N(0, Σθ) distribution (Equation 3). Although it may seem more
natural to deﬁne U in terms of B we must write the relationship as in Equation 11 to allow
for singular Λθ. The conditional distribution (Equation 2) of the response vector given the
random eﬀects may now be reformulated as
(Y|U = u) ∼N(µY|U=u, σ2W −1),
(12)
where
µY|U=u = Xβ + ZΛθu + o
(13)
is a vector of linear predictors, which can be interpreted as a conditional mean (or mode).
Similarly, we also deﬁne µU|Y=yobs as the conditional mean (or mode) of the spherical random
eﬀects given the observed value of the response vector. Note also that we use the u symbol
throughout to represent a speciﬁc value of the random variable, U.
3.2. Penalized least squares
Our computational methods for maximum likelihood ﬁtting of the linear mixed model involve
repeated applications of the PLS method. In particular, the PLS problem is to minimize the
penalized weighted residual sum-of-squares,
r2(θ, β, u) = ρ2(θ, β, u) + ∥u∥2 ,
(14)
4N(µ, σ2I) distributions are called “spherical” because contours of the probability density are spheres.

<!-- p.14 -->
14
Linear Mixed Models with lme4
over
"
u
β
#
, where
ρ2(θ, β, u) =
W 1/2 h
yobs −µY|U=u
i
2
(15)
is the weighted residual sum-of-squares. This notation makes explicit the fact that r2 and ρ2
both depend on θ, β, and u. The reason for the word “penalized” is that the term, ∥u∥2, in
Equation 14 penalizes models with larger magnitude values of u.
In the so-called “pseudo-data” approach we write the penalized weighted residual sum-of-
squares as the squared length of a block matrix equation,
r2(θ, β, u) =

"
W 1/2(yobs −o)
0
#
−
"
W 1/2ZΛθ
W 1/2X
Iq
0
# "
u
β
#
2
.
(16)
This pseudo-data approach shows that the PLS problem may also be thought of as a standard
least squares problem for an extended response vector, which implies that the minimizing
value,
"
µU|Y=yobs
bβθ
#
, satisﬁes the normal equations,
"
Λ⊤
θ Z⊤W (yobs −o)
X⊤W (yobs −o)
#
=
"
Λ⊤
θ Z⊤W ZΛθ + I
Λ⊤
θ Z⊤W X
X⊤W ZΛθ
X⊤W X
# "
µU|Y=yobs
bβθ
#
,
(17)
where µU|Y=yobs is the conditional mean of U given that Y = yobs. Note that this conditional
mean depends on θ, although we do not make this dependency explicit in order to reduce
notational clutter.
The cross-product matrix in Equation 17 can be Cholesky decomposed,
"
Λ⊤
θ Z⊤W ZΛθ + I
Λ⊤
θ Z⊤W X
X⊤W ZΛθ
X⊤W X
#
=
"
Lθ
0
R⊤
ZX
R⊤
X
# "
L⊤
θ
RZX
0
RX
#
.
(18)
We may use this decomposition to rewrite the penalized weighted residual sum-of-squares as
r2(θ, β, u) = r2(θ) +
L⊤
θ (u −µU|Y=yobs) + RZX(β −bβθ)

2 +
RX(β −bβθ)

2 ,
(19)
where we have simpliﬁed notation by writing r2(θ, bβθ, µU|Y=yobs) as r2(θ). This is an im-
portant expression in the theory underlying lme4. It relates the penalized weighted residual
sum-of-squares, r2(θ, β, u), with its minimum value, r2(θ).
This relationship is useful in
the next section where we integrate over the random eﬀects, which is required for maximum
likelihood estimation.
3.3. Probability densities
The residual sums-of-squares discussed in the previous section can be used to express various
probability densities, which are required for maximum likelihood estimation of the linear

<!-- p.15 -->
Journal of Statistical Software
15
mixed model5,
fY|U(yobs|u) =
|W |1/2
(2πσ2)n/2 exp
"
−ρ2(θ, β, u)
2σ2
#
,
(20)
fU(u) =
1
(2πσ2)q/2 exp
"
−∥u∥2
2σ2
#
,
(21)
fY,U(yobs, u) =
|W |1/2
(2πσ2)(n+q)/2 exp
"
−r2(θ, β, u)
2σ2
#
,
(22)
fU|Y(u|yobs) = fY,U(yobs, u)
fY(yobs)
,
(23)
where
fY(yobs) =
Z
fY,U(yobs, u)du.
(24)
The log-likelihood to be maximized can therefore be expressed as
L(θ, β, σ2|yobs) = log fY(yobs).
(25)
The integral in Equation 24 may be more explicitly written as
fY(yobs) =
|W |1/2
(2πσ2)(n+q)/2 exp


−r2(θ) −
RX(β −bβθ)

2
2σ2


Z
exp


−
L⊤
θ (u −µU|Y=yobs) + RZX(β −bβθ)

2
2σ2

du,
(26)
which can be evaluated with the change of variables,
v = L⊤
θ (u −µU|Y=yobs) + RZX(β −bβθ).
(27)
The Jacobian determinant of the transformation from u to v is |Lθ|. Therefore we are able
to write the integral as
fY(yobs) =
|W |1/2
(2πσ2)(n+q)/2 exp


−r2(θ) −
RX(β −bβθ)

2
2σ2


Z
exp
"
−∥v∥2
2σ2
#
|Lθ|−1dv,
(28)
which by the properties of exponential integrands becomes,
exp L(θ, β, σ2|yobs) = fY(yobs) = |W |1/2|Lθ|−1
(2πσ2)n/2
exp


−r2(θ) −
RX(β −bβθ)

2
2σ2

.
(29)
5These expressions only technically hold at the observed value, yobs, of the response vector, Y.

<!-- p.16 -->
16
Linear Mixed Models with lme4
3.4. Evaluating and proﬁling the deviance and the REML criterion
We are now in a position to understand why the formulation in Equations 2 and 3 is particu-
larly useful. We are able to explicitly proﬁle β and σ out of the log-likelihood (Equation 25), to
ﬁnd a compact expression for the proﬁled deviance (negative twice the proﬁled log-likelihood)
and the proﬁled REML criterion as a function of the relative covariance parameters, θ, only.
Furthermore these criteria can be evaluated quickly and accurately.
To estimate the parameters, θ, β, and σ2, we minimize negative twice the log-likelihood,
which can be written as
−2L(θ, β, σ2|yobs) = log |Lθ|2
|W | + n log(2πσ2) + r2(θ)
σ2
+
RX(β −bβθ)

2
σ2
.
(30)
It is very easy to proﬁle out β, because it enters into the ML criterion only through the
ﬁnal term, which is zero if β = bβθ, where bβθ is found by solving the penalized least-squares
problem in Equation 16. Therefore we can write a partially proﬁled ML criterion as
−2L(θ, σ2|yobs) = log |Lθ|2
|W | + n log(2πσ2) + r2(θ)
σ2 .
(31)
This criterion is only partially proﬁled because it still depends on σ2. Diﬀerentiating this
criterion with respect to σ2 and setting the result equal to zero yields,
0 = n
bσ2
θ
−r2(θ)
bσ4
θ
,
(32)
which leads to a maximum proﬁled likelihood estimate,
bσ2
θ = r2(θ)
n
.
(33)
This estimate can be substituted into the partially proﬁled criterion to yield the fully proﬁled
ML criterion,
−2L(θ|yobs) = log |Lθ|2
|W | + n
"
1 + log
 
2πr2(θ)
n
!#
.
(34)
This expression for the proﬁled deviance depends only on θ.
Although q, the number of
columns in Z and the size of Σθ, can be very large indeed, the dimension of θ is small,
frequently less than 10. The lme4 package uses generic nonlinear optimizers (Section 4) to
optimize this expression over θ to ﬁnd its maximum likelihood estimate.
The REML criterion
The REML criterion can be obtained by integrating the marginal density for Y with respect
to the ﬁxed eﬀects (Laird and Ware 1982),
Z
fY(yobs)dβ = |W |1/2|Lθ|−1
(2πσ2)n/2
exp
"
−r2(θ)
2σ2
# Z
exp


−
RX(β −bβθ)

2
2σ2

dβ,
(35)

<!-- p.17 -->
Journal of Statistical Software
17
which can be evaluated with the change of variables,
v = RX(β −bβθ).
(36)
The Jacobian determinant of the transformation from β to v is |RX|. Therefore we are able
to write the integral as
Z
fY(yobs)dβ = |W |1/2|Lθ|−1
(2πσ2)n/2
exp
"
−r2(θ)
2σ2
# Z
exp
"
−∥v∥2
2σ2
#
|RX|−1dv,
(37)
which simpliﬁes to,
Z
fY(yobs)dβ = |W |1/2|Lθ|−1|RX|−1
(2πσ2)(n−p)/2
exp
"
−r2(θ)
2σ2
#
.
(38)
Minus twice the log of this integral is the (unproﬁled) REML criterion,
−2LR(θ, σ2|yobs) = log |Lθ|2|RX|2
|W |
+ (n −p) log(2πσ2) + r2(θ)
σ2 .
(39)
Note that because β gets integrated out, the REML criterion cannot be used to ﬁnd a point
estimate of β. However, we follow others in using the maximum likelihood estimate, bβbθ, at
the optimum value of θ = bθ. The REML estimate of σ2 is,
bσ2
θ = r2(θ)
n −p,
(40)
which leads to the proﬁled REML criterion,
−2LR(θ|yobs) = log |Lθ|2|RX|2
|W |
+ (n −p)
"
1 + log
 
2πr2(θ)
n −p
!#
.
(41)
3.5. Changes relative to previous formulations
We compare the PLS problem as formulated in Section 3.2 with earlier versions and describe
why we use this version. What have become known as “Henderson’s mixed-model equations”
are given as Equation 6 of Henderson Jr. (1982) and would be expressed as
"
X⊤X/σ2
X⊤Z/σ2
Z⊤X/σ2
Z⊤Z/σ2 + Σ−1
# "
bβθ
µB|Y=yobs
#
=
"
X⊤yobs/σ2
Z⊤yobs/σ2
#
,
(42)
in our notation (ignoring weights and oﬀsets, without loss of generality). The matrix written
as R in Henderson Jr. (1982) is σ2In in our formulation of the model.
Bates and DebRoy (2004) modiﬁed the PLS equations to
"
Z⊤Z + Ω
Z⊤X
X⊤Z
X⊤X
# "
µB|Y=yobs
bβθ
#
=
"
X⊤yobs
Z⊤yobs
#
,
(43)

<!-- p.18 -->
18
Linear Mixed Models with lme4
where Ωθ =

Λ⊤
θ Λθ
−1 = σ2Σ−1 is the relative precision matrix for a given value of θ. They
also showed that the proﬁled log-likelihood can be expressed (on the deviance scale) as
−2L(θ) = log
 
|Z⊤Z + Ω|
|Ω|
!
+ n
"
1 + log
 
2πr2(θ)
n
!#
.
(44)
The primary diﬀerence between Equation 42 and Equation 43 is the order of the blocks in the
system matrix. The PLS problem can be solved using a Cholesky factor of the system matrix
with the blocks in either order. The advantage of using the arrangement in Equation 43
is to allow for evaluation of the proﬁled log-likelihood. To evaluate |Z⊤Z + Ω| from the
Cholesky factor that block must be in the upper-left corner, not the lower right. Also, Z is
sparse whereas X is usually dense. It is straightforward to exploit the sparsity of Z⊤Z in the
Cholesky factorization when the block containing this matrix is the ﬁrst block to be factored.
If X⊤X is the ﬁrst block to be factored, it is much more diﬃcult to preserve sparsity.
The main change from the formulation in Bates and DebRoy (2004) to the current formulation
is the use of a relative covariance factor, Λθ, instead of a relative precision matrix, Ωθ, and
solving for the mean of U|Y = yobs instead of the mean of B|Y = yobs. This change improves
stability, because the solution to the PLS problem in Section 3.2 is well-deﬁned when Λθ is
singular whereas the formulation in Equation 43 cannot be used in these cases because Ωθ
does not exist.
It is important to allow for Λθ to be singular because situations where the parameter esti-
mates, bθ, produce a singular Λbθ do occur in practice. And even if the parameter estimates
do not correspond to a singular Λθ, it may be desirable to evaluate the estimation criterion
at such values during the course of the numerical optimization of the criterion.
Bates and DebRoy (2004) also provided expressions for the gradient of the proﬁled log-
likelihood expressed as Equation 44. These expressions can be translated into the current
formulation. From Equation 34 we can see that (again ignoring weights),
∇(−2L(θ)) = ∇log(|Lθ|2) + ∇

n log(r2(θ))

= ∇log(|Λ⊤
θ Z⊤ZΛθ + I|) + n

∇r2(θ)

/r2(θ)
= ∇log(|Λ⊤
θ Z⊤ZΛθ + I|) +

∇r2(θ)

/(c
σ2).
(45)
The ﬁrst gradient is easy to express but diﬃcult to evaluate for the general model.
The
individual elements of this gradient are
∂log(|Λ⊤
θ Z⊤ZΛθ + I|)
∂θi
= tr

∂

Λ⊤
θ Z⊤ZΛθ

∂θi

Λ⊤
θ Z⊤ZΛθ + I
−1


= tr
"
LθL⊤
θ
−1
 
Λ⊤
θ Z⊤Z ∂Λθ
∂θi
+ ∂Λ⊤
θ
∂θi
Z⊤ZΛθ
!#
.
(46)
The second gradient term can be expressed as a linear function of the residual, with individual
elements of the form
∂r2(θ)
∂θi
= −2u⊤∂Λ⊤
θ
∂θi
Z⊤
y −ZΛθu −X bβθ

,
(47)

<!-- p.19 -->
Journal of Statistical Software
19
Name/description
Pseudocode
Math
Type
Mapping from covariance
parameters to relative
covariance factor
mapping
function
Response vector
y
yobs (Section 1.1)
double vector
Fixed-eﬀects model matrix
X
X (Equation 2)
double densea matrix
Transposed random-eﬀects
model matrix
Zt
Z⊤(Equation 2)
double sparse matrix
Square-root weights matrix
sqrtW
W 1/2 (Equation 2)
double diagonal matrix
Oﬀset
offset
o (Equation 2)
double vector
aIn previous versions of lme4 a sparse X matrix, useful for models with categorical ﬁxed-eﬀect predictors
with many levels, could be speciﬁed; this feature is not currently available.
Table 5: Inputs into a linear mixed model.
using the results of Golub and Pereyra (1973). Although we do not use these results in lme4,
they are used for certain model types in the MixedModels package for Julia and do provide
improved performance.
3.6. Penalized least squares algorithm
For eﬃciency, in lme4 itself, PLS is implemented in compiled C++ code using the Eigen
(Guennebaud, Jacob, and and others 2015) templated C++ package for numerical linear
algebra.
Here however, in order to improve readability we describe a version in pure R.
Section 3.7 provides greater detail on the techniques and concepts for computational eﬃciency,
which is important in cases where the nonlinear optimizer (Section 4) requires many iterations.
The PLS algorithm takes a vector of covariance parameters, θ, as inputs and returns the
proﬁled deviance (Equation 34) or the REML criterion (Equation 41). This PLS algorithm
consists of four main steps:
1. Update the relative covariance factor.
2. Solve the normal equations.
3. Update the linear predictor and residuals.
4. Compute and return the proﬁled deviance.
PLS also requires the objects described in Table 5, which deﬁne the structure of the model.
These objects do not get updated during the PLS iterations, and so it is useful to store various
matrix products involving them (Table 6). Table 7 lists the objects that do get updated over
the PLS iterations. The symbols in this table correspond to a version of lme4 that is imple-
mented entirely in R (i.e., no compiled code as in lme4 itself). This implementation is called
lme4pureR and is currently available on Github (https://github.com/lme4/lme4pureR/).
PLS step I: Update relative covariance factor
The ﬁrst step of PLS is to update the relative covariance factor, Λθ, from the current value
of the covariance parameter vector, θ. The updated Λθ is then used to update the random-

<!-- p.20 -->
20
Linear Mixed Models with lme4
Pseudocode
Math
ZtW
Z⊤W 1/2
ZtWy
Z⊤W yobs
ZtWX
Z⊤W X
XtWX
X⊤W X
XtWy
X⊤W yobs
Table 6: Constant symbols involved in penalized least squares.
Name/description
Pseudocode
Math
Type
Relative covariance factor
lambda
Λθ (Equation 4)
double
sparse
lower-
triangular matrix
Random-eﬀects Cholesky
factor
L
Lθ (Equation 18)
double sparse triangu-
lar matrix
Intermediate vector in the
solution of the normal
equations
cu
cu (Equation 48)
double vector
Block in the full Cholesky
factor
RZX
RZX (Equation 18)
double dense matrix
Cross-product of the
ﬁxed-eﬀects Cholesky factor
RXtRX
R⊤
XRX (Equation 50)
double dense matrix
Fixed-eﬀects coeﬃcients
beta
β (Equation 2)
double vector
Spherical conditional modes
u
u (Section 3.1)
double vector
Non-spherical conditional
modes
b
b (Equation 2)
double vector
Linear predictor
mu
µY|U=u (Equation 13)
double vector
Weighted residuals
wtres
W 1/2(yobs −µ)
double vector
Penalized weighted residual
sum-of-squares
pwrss
r2(θ) (Equation 19)
double
Twice the log determinant
random-eﬀects Cholesky
factor
logDet
log |Lθ|2
double
Table 7: Quantities updated during an evaluation of the linear mixed model objective function.
eﬀects Cholesky factor, Lθ (Equation 18). The mapping from the covariance parameters to
the relative covariance factor can take many forms, but in general involves a function that
takes θ into the values of the nonzero elements of Λθ.
If Λθ is stored as an object of class ‘dgCMatrix’ from the Matrix package for R, then we may
update Λθ from θ by,
R> Lambdat@x[] <- mapping(theta)
where mapping is an R function that both accepts and returns a numeric vector. The nonzero
elements of sparse matrix classes in Matrix are stored in a slot called x.
In the current version of lme4 (1.1-10) the mapping from θ to Λθ is represented as an R
integer vector, Lind, of indices, so that

<!-- p.21 -->
Journal of Statistical Software
21
R> mapping <- function(theta) theta[Lind]
The index vector Lind is computed during the model setup and stored in the function’s
environment. Continuing the example from Section 2.3, consider a new value for theta,
R> thetanew <- c(1, -0.1, 2, 0.1, -0.2, 3)
To put these values in the appropriate elements in Lambdati, we use mapping,
R> Lambdati@x[] <- mapping(thetanew)
R> Lambdati
6 x 6 sparse Matrix of class "dgTMatrix"
[1,] 1 -0.1
2.0 .
.
.
[2,] .
0.1 -0.2 .
.
.
[3,] .
.
3.0 .
.
.
[4,] .
.
.
1 -0.1
2.0
[5,] .
.
.
.
0.1 -0.2
[6,] .
.
.
.
.
3.0
This Lind approach can be useful for extending the capabilities of lme4 by using the modular
approach to ﬁtting mixed models. For example, Appendix A.1 shows how to use Lind to ﬁt
a model where two random slopes are uncorrelated, but both slopes are correlated with an
intercept.
The mapping from the covariance parameters to the relative covariance factor is treated
diﬀerently in other implementations of the lme4 approach to linear mixed models. At the other
extreme, the ﬂexLambda branch of lme4 and the lme4pureR package provide the capabilities
for a completely general mapping. This added ﬂexibility has the advantage of allowing a
much wider variety of models (e.g., compound symmetry, auto-regression).
However, the
disadvantage of this approach is that it becomes possible to ﬁt a much wider variety of ill-
posed models. Finally, if one would like such added ﬂexibility with the current stable version
of lme4, it is always possible to use the modular approach to wrap the Lind-based deviance
function in a general mapping function taking a parameter to be optimized, say φ, into θ.
However, this approach is likely to be ineﬃcient in many cases.
The update method from the Matrix package eﬃciently updates the random-eﬀects Cholesky
factor, Lθ, from a new value of θ and the updated Λθ.
R> L <- update(L, Lambdat %*% ZtW, mult = 1)
The mult = 1 argument corresponds to the addition of the identity matrix to the upper-left
block on the left-hand-side of Equation 18.
PLS step II: Solve normal equations
With the new covariance parameters installed in Λθ, the next step is to solve the normal
equations (Equation 17) for the current estimate of the ﬁxed-eﬀects coeﬃcients, bβθ, and the

<!-- p.22 -->
22
Linear Mixed Models with lme4
conditional mode, µU|Y=yobs. We solve these equations using a sparse Cholesky factorization
(Equation 18). In a complex model ﬁt to a large data set, the dominant calculation in the
evaluation of the proﬁled deviance (Equation 34) or REML criterion (Equation 41) is this
sparse Cholesky factorization (Equation 18). The factorization is performed in two phases: a
symbolic phase and a numeric phase. The symbolic phase, in which the ﬁll-reducing permu-
tation P is determined along with the positions of the nonzeros in Lθ, does not depend on
the value of θ. It only depends on the positions of the nonzeros in ZΛθ. The numeric phase
uses θ to determine the numeric values of the nonzeros in Lθ. Using this factorization, the
solution proceeds by the following steps,
Lθcu = P Λ⊤
θ Z⊤W y
(48)
LθRZX = P Λ⊤
θ Z⊤W X
(49)
R⊤
XRX = X⊤W X −R⊤
ZXRZX
(50)

R⊤
XRX

bβθ = X⊤W y −RZXcu
(51)
L⊤
θ P u = cu −RZX bβθ
(52)
which can be solved using the Matrix package with,
R> cu[] <- as.vector(solve(L, solve(L, Lambdat %*% ZtWy, system = "P"),
+
system = "L"))
R> RZX[] <- as.vector(solve(L, solve(L, Lambdat %*% ZtWX, system = "P"),
+
system = "L"))
R> RXtRX <- as(XtWX - crossprod(RZX), "dpoMatrix")
R> beta[] <- as.vector(solve(RXtRX, XtWy - crossprod(RZX, cu)))
R> u[] <- as.vector(solve(L, solve(L, cu - RZX %*% beta,
+
system = "Lt"), system = "Pt"))
Notice the nested calls to solve.
The inner calls of the ﬁrst two assignments determine
and apply the permutation matrix (system = "P"), whereas the outer calls actually solve
the equation (system = "L"). In the assignment to u[], the nesting is reversed in order to
return to the original permutation.
PLS step III: Update linear predictor and residuals
The next step is to compute the linear predictor, µY|U (Equation 13), and the weighted resid-
uals with new values for bβθ and µB|Y=yobs. In lme4pureR these quantities can be computed
as
R> b[] <- as.vector(crossprod(Lambdat, u))
R> mu[] <- as.vector(crossprod(Zt, b) + X %*% beta + offset)
R> wtres <- sqrtW * (y - mu)
where b represents the current estimate of µB|Y=yobs.
PLS step IV: Compute proﬁled deviance
Finally, the updated linear predictor and weighted residuals can be used to compute the
proﬁled deviance (or REML criterion), which in lme4pureR proceeds as

<!-- p.23 -->
Journal of Statistical Software
23
R> pwrss <- sum(wtres^2) + sum(u^2)
R> logDet <- 2 * determinant(L, logarithm = TRUE)$modulus
R> if (REML) logDet <- logDet + determinant(RXtRX, logarithm = TRUE)$modulus
R> attributes(logDet) <- NULL
R> profDev <- logDet + degFree * (1 + log(2 * pi * pwrss) - log(degFree))
The proﬁled deviance consists of three components: (1) log-determinant(s) of Cholesky factor-
ization (logDet), (2) the degrees of freedom (degFree), and the penalized weighted residual
sum-of-squares (pwrss).
3.7. Sparse matrix methods
In ﬁtting linear mixed models, an instance of the PLS problem (17) must be solved at each
evaluation of the objective function during the optimization (Section 4) with respect to θ.
Because this operation must be performed many times it is worthwhile considering how to
provide eﬀective evaluation methods for objects and calculations involving the sparse matrices
associated with random-eﬀects terms (Sections 2.3).
The CHOLMOD library of C functions (Chen, Davis, Hager, and Rajamanickam 2008), on
which the sparse matrix capabilities of the Matrix package for R and the sparse Cholesky
factorization in Julia are based, allows for separation of the symbolic and numeric phases.
Thus we perform the symbolic phase as part of establishing the structure representing the
model (Section 2). Furthermore, because CHOLMOD functions allow for updating Lθ directly
from the matrix Λ⊤
θ Z⊤without actually forming Λ⊤
θ Z⊤ZΛθ + I we generate and store Z⊤
instead of Z (note that we have ignored the weights matrix, W , for simplicity). We can
update Λ⊤
θ Z⊤directly from θ without forming Λθ and multiplying two sparse matrices.
Although such a direct approach is used in the MixedModels package for Julia, in lme4 we
ﬁrst update Λ⊤
θ then form the sparse product Λ⊤
θ Z⊤. A third alternative, which we employ
in lme4pureR, is to compute and save the cross-products of the model matrices, X and Z,
and the response, y, before starting the iterations. To allow for case weights, we save the
products X⊤W X, X⊤W y, Z⊤W X, Z⊤W y and Z⊤W Z (see Table 6).
We wish to use structures and algorithms that allow us to take a new value of θ and evaluate
the Lθ (Equation 18) eﬃciently. The key to doing so is the special structure of Λ⊤
θ Z⊤W 1/2.
To understand why this matrix, and not its transpose, is of interest we describe the sparse
matrix structures used in Julia and in the Matrix package for R.
Dense matrices are stored in R and in Julia as a one-dimensional array of contiguous storage
locations addressed in column-major order. This means that elements in the same column
are in adjacent storage locations whereas elements in the same row can be widely separated
in memory. For this reason, algorithms that work column-wise are preferred to those that
work row-wise.
Although a sparse matrix can be stored in a triplet format, where the row position, column
position and element value of the nonzeros are recorded as triplets, the preferred storage
forms for actual computation with sparse matrices are compressed sparse column (CSC) or
compressed sparse row (CSR, Davis 2006, Chapter 2). The CHOLMOD (and, more generally,
the SuiteSparse package of C libraries; Davis et al. 2015) uses the CSC storage format. In
this format the nonzero elements in a column are in adjacent storage locations and access to
all the elements in a column is much easier than access to those in a row (similar to dense

<!-- p.24 -->
24
Linear Mixed Models with lme4
matrices stored in column-major order).
The matrices Z and ZΛθ have the property that the number of nonzeros in each row, Pk
i=1 pi,
is constant. For CSC matrices we want consistency in the columns rather than the rows, which
is why we work with Z⊤and Λ⊤
θ Z⊤rather than their transposes.
An arbitrary m×n sparse matrix in CSC format is expressed as two vectors of indices, the row
indices and the column pointers, and a numeric vector of the nonzero values. The elements
of the row indices and the nonzeros are aligned and are ordered ﬁrst by increasing column
number then by increasing row number within column. The column pointers are a vector of
size n + 1 giving the location of the start of each column in the vectors of row indices and
nonzeros.
4. Nonlinear optimization module
The objective function module produces a function which implements the penalized least
squares algorithm for a particular mixed model. The next step is to optimize this function
over the covariance parameters, θ, which is a nonlinear optimization problem.
The lme4
package separates the eﬃcient computational linear algebra required to compute proﬁled
likelihoods and deviances for a given value of θ from the nonlinear optimization algorithms,
which use general-purpose nonlinear optimizers.
One beneﬁt of this separation is that it allows for experimentation with diﬀerent nonlinear
optimizers. Throughout the development of lme4, the default optimizers and control param-
eters have changed in response to feedback from users about both eﬃciency and convergence
properties. lme4 incorporates two built-in optimization choices, an implementation of the
Nelder-Mead simplex algorithm adapted from Steven Johnson’s NLopt C library (Johnson
2014) and a wrapper for Powell’s BOBYQA algorithm, implemented in the minqa package
(Bates, Mullen, Nash, and Varadhan 2014) as a wrapper around Powell’s original Fortran
code (Powell 2009). More generally, lme4 allows any user-speciﬁed optimizer that (1) can
work with an objective function (i.e., does not require a gradient function to be speciﬁed),
(2) allows box constraints on the parameters, and (3) conforms to some simple rules about
argument names and structure of the output. An internal wrapper allows the use of the op-
timx package (Nash and Varadhan 2011), although the only optimizers provided via optimx
that satisfy the constraints above are the nlminb and L-BFGS-B algorithms that are them-
selves wrappers around the versions provided in base R. Several other algorithms from Steven
Johnson’s NLopt package are also available via the nloptr wrapper package (e.g., alternate
implementations of Nelder-Mead and BOBYQA, and Powell’s COBYLA algorithm).
This ﬂexibility assists with diagnosing convergence problems – it is easy to switch among
several algorithms to determine whether the problem lies in a failure of the nonlinear opti-
mization stage, as opposed to a case of model misspeciﬁcation or unidentiﬁability or a problem
with the underlying PLS algorithm. To date we have only observed PLS failures, which arise
if X⊤W X −R⊤
ZXRZX becomes singular during an evaluation of the objective function, with
badly scaled problems (i.e., problems with continuous predictors that take a very large or
very small numerical range of values).
The requirement for optimizers that can handle box constraints stems from our decision to
parameterize the variance-covariance matrix in a constrained space, in order to allow for
singular ﬁts. In contrast to the approach taken in the nlme package (Pinheiro et al. 2015),
