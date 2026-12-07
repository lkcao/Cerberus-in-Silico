# Nonlinear optimization module

Source: Bates, Machler, Bolker & Walker (2015) Fitting Linear Mixed-Effects Models Using lme4, Journal of Statistical Software 67(1). PDF pages 24-25. Cite as [JSSlme4/003_nonlinear_optimization_module.md p.N].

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

<!-- p.25 -->
Journal of Statistical Software
25
which goes to some lengths to use an unconstrained variance-covariance parameterization
(the log-Cholesky parameterization; Pinheiro and Bates 1996), we instead use the Cholesky
parameterization but require the elements of θ corresponding to the diagonal elements of the
Cholesky factor to be non-negative. With these constraints, the variance-covariance matrix is
singular if and only if any of the diagonal elements is exactly zero. Singular ﬁts are common
in practical data-analysis situations, especially with small- to medium-sized data sets and
complex variance-covariance models, so being able to ﬁt a singular model is an advantage:
when the best ﬁtting model lies on the boundary of a constrained space, approaches that try
to remove the constraints by ﬁtting parameters on a transformed scale will often give rise
to convergence warnings as the algorithm tries to ﬁnd a maximum on an asymptotically ﬂat
surface (Bolker et al. 2013).
In principle the likelihood surfaces we are trying to optimize over are smooth, but in practice
using gradient information in optimization may or may not be worth the eﬀort. In special
cases, we have a closed-form solution for the gradients (Equations 45–47), but in general
we will have to approximate them by ﬁnite diﬀerences, which is expensive and has limited
accuracy. (We have considered using automatic diﬀerentiation approaches to compute the
gradients more eﬃciently, but this strategy requires a great deal of additional machinery, and
would have drawbacks in terms of memory requirements for large problems.) This is the
primary reason for our switching to derivative-free optimizers such as BOBYQA and Nelder-
Mead in the current version of lme4, although as discussed above derivative-based optimizers
based on ﬁnite diﬀerencing are available as an alternative.
There is most likely further room for improvement in the nonlinear optimization module; for
example, some speed-up could be gained by using parallel implementations of derivative-free
optimizers that evaluated several trial points at once (Klein and Neira 2013). In practice
users most often have optimization diﬃculties with poorly scaled or centered data – we are
working to implement appropriate diagnostic tests and warnings to detect these situations.
5. Output module
Here we describe some of the methods in lme4 for exploring ﬁtted linear mixed models (Ta-
ble 8), which are represented as objects of the S4 class ‘lmerMod’. We begin by describing the
theory underlying these methods (Section 5.1) and then continue the sleepstudy example
introduced in Section 1.2 to illustrate these ideas in practice.
5.1. Theory underlying the output module
Covariance matrix of the ﬁxed-eﬀect coeﬃcients
In the lm function, the variance-covariance matrix of the coeﬃcients is the inverse of the
cross-product of the model matrix, times the residual variance (Chambers 1993). The inverse
cross-product matrix is computed by ﬁrst inverting the upper triangular matrix resulting from
the QR decomposition of the model matrix, and then taking its cross-product,
Varθ,σ
 "
µU|Y=yobs
ˆβ
#!
= σ2
"
L⊤
θ
RZX
0
RX
#−1 "
Lθ
0
R⊤
ZX
R⊤
X
#−1
.
(53)
