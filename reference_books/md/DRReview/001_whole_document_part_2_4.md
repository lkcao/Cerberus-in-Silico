# (whole document) (part 2/4)

Source: Kennedy (2022) Semiparametric doubly robust targeted double machine learning: a review, arXiv:2203.06469. PDF pages 11-20. Cite as [DRReview/001_whole_document_part_2_4.md p.N].

<!-- p.11 -->
Remark 3. Recall in this review we are mostly focusing on proper nonparametric models,
where the tangent space is the whole Hilbert space of mean-zero, ﬁnite-variance functions (see
Theorem 4.4 of Tsiatis [2006]); in that case (5) only holds for at most one inﬂuence curve ϕ,
which must also be a valid score. However, in proper semiparametric models with a restricted
tangent space, the expansion (5) can hold for potentially many inﬂuence curves ϕ, and then
the one that is also a valid score is called the eﬃcient inﬂuence function. In contrast, in
nonparametric models, there is only one inﬂuence curve, and that inﬂuence curve is also the
eﬃcient inﬂuence function.
Therefore the variance of the eﬃcient inﬂuence function
var{ϕ(Z; P)}
(7)
acts as a nonparametric analog of the Cramer-Rao bound. This is critically important, as
it implies no estimator can have smaller mean squared error than (7), in a local asymptotic
minimax sense. In particular, if we can show for a particular estimator bψ that
√n( bψ −ψ) ⇝N

0, var{ϕ(Z)}

then we can say the estimator attains the nonparametric eﬃciency bound. This local asymp-
totic minimaxity can be formalized as in the following result, for example.
Theorem 2 (Corollary 2.6, van der Vaart [2002]). Let ψ : P 7→R be pathwise diﬀerentiable
with eﬃcient inﬂuence function ϕ. Assume the model is nonparametric or the tangent space
is a convex cone. Then
inf
δ>0 lim inf
n→∞
sup
TV(P,Q)<δ
n EQ
h
{ bψ −ψ(Q)}2i
≥var{ϕ(Z; P)}
for any estimator sequence bψ = bψn.
3.4
Deriving Inﬂuence Functions
In the previous section we showed the crucial importance of the von Mises expansion (5), whose
derivative term (i.e., inﬂuence curve) is the eﬃcient inﬂuence function in nonparametric mod-
els, and thus the key component of local minimax lower bounds for functional estimation.
Further, the eﬃcient inﬂuence function not only yields eﬃciency bounds, but also indicates
how to construct eﬃcient estimators and sheds light on the conditions required for such es-
timators to be eﬃcient (these latter points will be discussed shortly, in the next section). In
the last subsection we gave some examples of functionals for which the expansion holds, with
particular inﬂuence curves and remainder terms, but it may not be clear how to derive these
expansions from scratch. This is the main topic of this subsection.
There are several ways to derive inﬂuence curves. The most general approach is to ex-
plicitly compute the pathwise derivative ψ′(Pǫ) for appropriate submodels, set this equal to
the right-hand-side of the pathwise diﬀerentiability equation (6), and solve for the inﬂuence
curve ϕ. In the following example we show how this works in two simple cases, for regression
functions with discrete X and the expected density.
11

<!-- p.12 -->
Example 1 (continued). Consider the regression function E(Y | X = x). Here we will show
that
ϕ(z; P) = 1(X = x)
P(X = x)
n
Y −EP (Y | X = x)
o
is the eﬃcient inﬂuence function when X is discrete, by showing that (6) holds for this choice
of ϕ. Let sǫ(z) = ∂
∂ǫ log dPǫ(z)|ǫ=0 denote the submodel score, and note
E{s(Z) | X = x} =
Z
∂
∂ǫ log dPǫ(z)

ǫ=0 dP(y | x)
=
Z
∂
∂ǫ log
n
Pǫ(X = x)dPǫ(y | x)
o 
ǫ=0 dP(y | x)
=
Z  ∂
∂ǫ log Pǫ(X = x)

ǫ=0 + ∂
∂ǫ log dPǫ(y | x)

ǫ=0

dP(y | x)
= ∂
∂ǫ log Pǫ(X = x)

ǫ=0
where the last equality uses the facts that
R
dP(y | x) = 1 and that scores have mean zero,
i.e.,
Z
∂
∂ǫ log dPǫ(y | x)

ǫ=0 dP(y | x) =
Z
∂
∂ǫdPǫ(y | x) |ǫ=0
dP(y | x)
dP(y | x)
=
Z
∂
∂ǫdPǫ(y | x)

ǫ=0= ∂
∂ǫ
Z
dPǫ(y | x)

ǫ=0= 0
where the ﬁrst equality used the fact that
∂
∂ǫ log dPǫ(y | x) = ∂
∂ǫdPǫ(y | x)/dPǫ(y | x). Thus in
this case the pathwise derivative on the left-hand side of (6) is
∂
∂ǫ
Z
y dPǫ(y | x)

ǫ=0 =
Z
y
 ∂
∂ǫ log dPǫ(y | x)
 
ǫ=0 dP(y | x)
=
Z
y
 ∂
∂ǫ log
dPǫ(z)
Pǫ(X = x)
 
ǫ=0 dP(y | x)
=
Z
y
 ∂
∂ǫ log dPǫ(z) −∂
∂ǫ log Pǫ(X = x)
 
ǫ=0 dPǫ(y | x)
= E{Y sǫ(Z) | X = x} −E{sǫ(Z) | X = x}E(Y | X = x).
where the ﬁrst equality holds as long as we can exchange integrals and derivatives and since
Pǫ=0 = P. Now for the right-hand side of (6) we have
Z
ϕ(z; P)sǫ(z) dP(z) = E
1(X = x)
P(X = x)
n
Y −E(Y | X = x)
o
sǫ(Z)

= E{Y sǫ(Z) | X = x} −E{sǫ(Z) | X = x}E(Y | X = x)
by iterated expectation. This yields the result.
12

<!-- p.13 -->
Example 10 (continued). Let p0 denote the density of P. Under regularity conditions, the
pathwise derivative for the expected density functional is given by
∂
∂ǫ
Z
pǫ(z)2 dz

ǫ=0 =
Z
∂
∂ǫpǫ(z)2 dz

ǫ=0
=
Z
2pǫ(z) ∂
∂ǫpǫ(z) dz

ǫ=0
=
Z
2pǫ(z)
 ∂
∂ǫ log pǫ(z)

pǫ(z) dz

ǫ=0
=
Z
2
n
p0(z) −ψ(P)
o  ∂
∂ǫ log pǫ(z)
 
ǫ=0 p0(z) dz
where the ﬁrst equality holds as long as we can exchange integrals and derivatives, the second
by the chain rule, the third since
∂
∂ǫ log pǫ(z) =
∂
∂ǫpǫ(z)/pǫ(z), and the last since the score
function sǫ(z) = ∂
∂ǫ log pǫ(z)|ǫ=0 has mean zero so that subtracting ψ times the mean does not
change the expression. Now equating the above with the right-hand side of (6) shows that
2{p(z) −ψ} is the eﬃcient inﬂuence function for the expected density.
3.4.1
Two Simple Strategies
As was seen above, even for two very simple functionals, the previously described general
approach is somewhat indirect and non-constructive. For the mean we had a putative eﬃcient
inﬂuence function at our disposal, which may not always be the case, and for the expected
density we had to solve an integral equation (which was straightforward in that case, but
can be complicated in general). Luckily there are some tricks for making inﬂuence function
derivations easier and less time-consuming. We will give two strategies that build oﬀof each
other and can both be useful:
1. Compute Gateaux derivatives assuming data are discrete.
2. Use derivative rules with simple inﬂuence functions as building blocks.
The ﬁrst strategy is somewhat commonplace and has been used and detailed for example in
Kandasamy et al. [2015] and Hines et al. [2022], for example. We have not seen the second
strategy described in the literature.
The ﬁrst step in both strategies is to initially pretend that the data are discrete. This eases
calculations and allows for direct computation rather than solving integral equations, while
typically still leading to inﬂuence functions that are valid in the general continuous or mixed
case. The latter can always be veriﬁed by checking the general integral version of the pathwise
diﬀerentiability condition (6), for a putative inﬂuence function computed by potentially ad hoc
means. Ichimura and Newey [2022] show that similar calculations can be used in the general
case by replacing indicators with kernels indexed by a bandwidth converging to zero; however,
dealing with indicators eases notation so we use that approach here.
13

<!-- p.14 -->
3.4.2
Strategy 1
After reducing to discrete data, the ﬁrst strategy is to compute the Gateax derivative of the
parameter in the direction of a point mass contamination. Speciﬁcally, letting δz = 1(Z = z)
denote the Dirac measure at Z = z, one computes the Gateaux derivative
∂
∂ǫψ{(1 −ǫ)dP(z) + ǫδz′}

ǫ=0
which equals the inﬂuence function ϕ(z′; P). This approach is based on computing the path-
wise derivative described in the previous section, but at a special submodel of the form
(1−ǫ)dP(z)+ǫδz′, for which the right-hand side of (6) happens to equal the inﬂuence function
itself, rather than its covariance with the score. The reason the latter is true is because the
score for this submodel is
∂
∂ǫ log
n
(1 −ǫ)dP(z) + ǫδz′
o 
ǫ=0=
δz′ −dP(z)
(1 −ǫ)dP(z) + ǫδz′

ǫ=0=
δz′
dP(z) −1
which implies
Z
ϕ(z; P)sǫ(z) dP(z) = ϕ(z′; P).
Therefore this strategy can be described as choosing a clever submodel, so that the path-
wise derivative immediately returns the inﬂuence function itself, at least in discrete models.
(Though again, one can either use the approach of Ichimura and Newey [2022] to generalize,
or else check that the pathwise diﬀerentiability condition (6) holds in the general case for the
putative inﬂuence function that is derived.)
In what follows we show an example of using this strategy for the regression function pa-
rameter in the discrete case. We refer to Hines et al. [2022] for more examples, including the
expected density and average treatment eﬀect.
Example 1 (continued). Now we compute the inﬂuence function for E(Y | X = x) in the
discrete case, using Strategy 1 via the Gateaux derivative. Let δz be the Dirac measure at
Z = z, and note that for the submodel Pǫ(Z = z) = (1 −ǫ)P(Z = z) + ǫδz′ we have
Pǫ(Y = y | X = x) = Pǫ(Z = z)
Pǫ(X = x) = (1 −ǫ)P(Z = z) + ǫ1(z = z′)
(1 −ǫ)P(X = x) + ǫ1(x = x′).
Therefore the Gateaux derivative is
d
dǫψ{(1 −ǫ)P(z) + ǫδz′}

ǫ=0= d
dǫ
X
y
y (1 −ǫ)P(Z = z) + ǫ1(z = z′)
(1 −ǫ)P(X = x) + ǫ1(x = x′)

ǫ=0
=
X
y
y{1(z = z′) −P(Z = z)}P(X = x) −{1(x = x′) −P(X = x)}P(Z = z)
P(X = x)2
=
X
y
y
1(z = z′) −P(Z = z)
P(X = x)
−1(x = x′) −P(X = x)
P(X = x)
P(Y = y | X = x)

=
X
y
y
1(z = z′) −1(x = x′)P(Y = y | X = x)
P(X = x)

= y′1(x = x′)
P(X = x) −1(x = x′)E(Y | X = x)
P(X = x)
= ϕ(z′; P)
14

<!-- p.15 -->
where the second equality follows from the quotient rule, and the rest by rearranging. This
gives the result.
As illustrated above, the Gateaux derivative strategy is more constructive and direct, and
only requires simple derivative calculations.
3.4.3
Strategy 2
Strategy 2 is similar in spirit to Strategy 1, but allows for extra shortcuts and can bypass
unnecessary derivative calculations required in the standard Gateaux derivative approach.
The main idea consists of the following tricks:
Trick 1. Pretend the data are discrete.
Trick 2. Treat inﬂuence functions as derivatives, allowing use of diﬀerentiation rules.
Trick 3. Use inﬂuence function building blocks, e.g., that the inﬂuence function of E(Y | X = x)
is 1(X=x)
P(X=x){Y −E(Y | X = x)}.
To help make ideas concrete, we introduce an operator IF : Ψ →L2(P) that maps func-
tionals ψ : P →R to their inﬂuence functions ϕ(z) ∈L2(P) in a nonparametric model. Then
Trick 2 can for example include
Trick 2a. (product rule) IF(ψ1ψ2) = IF(ψ1)ψ2 + ψ1IF(ψ2)
Trick 2b. (chain rule) IF(f(ψ)) = f ′(ψ)IF(ψ)
and Trick 3 can be written as IF(E(Y | X = x)) = 1(X=x)
P(X=x){Y −E(Y | X = x)}.
For comparison, we include derivations of the inﬂuence function for the average treatment
eﬀect using the general indirect approach and the Gateaux approach of Strategy 1 in the Ap-
pendix. The former requires about two pages of calculations, and the latter about one page.
Contrast this with the following calculations, which only comprise four lines (in addition to
not requiring explicit submodels or complicated derivative calculations).
Example 2 (continued). Let µ(x) = E(Y | X = x, A = 1), π(x) = P(A = 1 | X = x),
and p(x) = P(X = x), and let ψ = E{E(Y | X, A = 1)} denote the average treatment eﬀect
functional. Then the inﬂuence function is given by
IF(ψ) = IF
(X
x
µ(x)p(x)
)
=
X
x
h
IF{µ(x)}p(x) + µ(x)IF{p(x)}
i
=
X
x
1(X = x, A = 1)
p(1, x)
n
Y −µ(x)
o
p(x) + µ(x){1(x = X) −p(x)}
i
=
A
π(X)
n
Y −µ(X)
o
+ µ(X) −ψ
where the ﬁrst equality follows by Trick 1, the second by Trick 2a, the third by Trick 3, and
the fourth by rearranging.
15

<!-- p.16 -->
Example 5 (continued). Let ψ =
R R
µ(x, a)dG(a | x) dP(x) denote the stochastic interven-
tion eﬀect, where µ(x, a) = E(Y | X = x, A = a) and π(a | x) = P(A = a | X = x) as usual.
Then
IF(ψ) = IF
(X
x,a
µ(x, a)g(a | x)p(x)
)
=
X
x,a
h
IF{µ(x, a)}g(a | x)p(x) + µ(x, a)g(a | x)IF{p(x)}
i
=
X
x,a
1(A = a, X = x)
π(a | x)p(x)
n
Y −µ(x, a)
o
g(a | x)p(x) + µ(x, a)g(a | x)
n
1(X = x) −p(x)
o
= g(A | X)
π(A | X)
n
Y −µ(X, A)
o
+
X
a
µ(X, a)g(a | X) −ψ
where the ﬁrst equality follows by Trick 1, the second by Trick 2a, the third by Trick 3, and
the fourth rearranging. In general when A∗∼dG(a | x) this inﬂuence function would be
g(A | X)
π(A | X)
n
Y −µ(X, A)
o
+
Z
µ(X, a) dG(a | X) −ψ.
Example 6 (continued). Let ψ =
E{E(Y |X,R=1)−E(Y |X,R=0)}
E{E(A|X,R=1)−E(A|X,R=0)} ≡
E{µ(X,1)−µ(X,0)}
E{η(X,1)−η(X,0)} denote the
local average treatment eﬀect with instrument R. First note that ψ = ψiv,num/ψiv,den where
ψiv,num = E(Y R=1 −Y R=0) and ψiv,den = E(AR=1 −AR=0), so that
ϕiv,num ≡IF(ψiv,num) =
2R −1̟
(R | X)
n
Y −µ(X, R)
o
+ µ(X, 1) −µ(X, 0) −ψiv,num
ϕiv,den ≡IF(ψiv,den) =
2R −1̟
(R | X)
n
A −η(X, R)
o
+ η(X, 1) −η(X, 0) −ψiv,den
for̟
(r | x) = P(R = r | X = x). Therefore
IF(ψ) = IF
ψiv,num
ψiv,den

= IF(ψiv,num)
ψiv,den
−
ψiv,num
ψiv,den
 IF(ψiv,den)
ψiv,den
=
1
ψiv,den
 2Z −1̟
(Z | X)
n
Y −µ(X, Z)
o
+ µ(X, 1) −µ(X, 0)
−ψ
 2Z −1̟
(Z | X)
n
A −η(X, Z)
o
+ η(X, 1) −η(X, 0)
 
where the second equality follows by Trick 2a, and the third by Trick 3.
Example 7 (continued). Let µ11(x2, x1) = E(Y | A2 = 1, X2 = x2, A1 = 1, X1 = x1),
πt(ht) = P(At = 1 | Ht = ht) for Ht = (Xt, At−1), and let
ψ ≡E(Y 11) =
Z Z
E(Y | A2 = 1, X2, A1 = 1, X1) dP(X2 | A1 = 1, X1) dP(X1)
16

<!-- p.17 -->
denote the g-formula functional. Then using the same logic as in previous examples, we have
IF(ψ) = IF
( X
x1,x2
E(Y | A2 = 1, X2 = x2, A1 = 1, X1 = x1)p(x2 | a1 = 1, x1)p(x1)
)
=
X
x1,x2

IF
n
E(Y | A2 = 1, X2 = x2, A1 = 1, X1 = x1)
o
p(x2 | a1 = 1, x1)p(x1)
+ E(Y | A2 = 1, X2 = x2, A1 = 1, X1 = x1)IF
n
p(x2 | a1 = 1, x1)
o
p(x1)
+ E(Y | A2 = 1, X2 = x2, A1 = 1, X1 = x1)p(x2 | a1 = 1, x1)IF
n
p(x1)
o
=
X
x1,x2
A2A11(X2 = x2, X1 = x1)
π2(h2)π1(h1)
n
Y −µ11(x2, x1)
o
+ µ11(x2, x1)A11(X1 = x1)
π1(h1)
n
1(X2 = x2) −p(x2 | a1 = 1, x1)
o
+ µ11(x2, x1)p(x2 | a1 = 1, x1)
n
1(X1 = x1) −p(x1)
o
=
A2A1
π2(H2)π1(H1)
n
Y −µ11(X2, X1)
o
+
A1
π1(H1)
h
µ11(X2, X1) −E{µ(X2, X1) | A1 = 1, X1}
i
+ E{µ(X2, X1) | A1 = 1, X1} −ψ.
Example 10 (continued). For ψ = E{p(Z)} the expected density functional we have
IF(ψ) = IF
(X
x
p(x)2
)
=
X
x
2p(x)IF{p(x)}
=
X
x
2p(x)
n
1(X = x) −p(x)
o
= 2
n
p(X) −ψ
o
where the ﬁrst equality follows by Trick 1, the second by Trick 2b, and the third by Trick 3.
4
Methods: Inﬂuence Function-Based Estimators
We now have a generic minimax lower bound, i.e., benchmark for eﬃcient estimation, in non-
parametric models (e.g., Theorem 2). Further we have some simple practical tools for deriving
eﬃcient inﬂuence functions, which are the key components in these minimax lower bounds.
However at this point nothing has been said about whether these bounds are actually attain-
able in any generality with real estimators. This is the goal of the present section.
4.1
Using IFs to Correct Plug-In Estimators
Recall the von Mises (i.e., distributional Taylor) expansion (5), in which the functional ψ :
P 7→R satisﬁes
ψ(P) −ψ(P) =
Z
ϕ(z; P ) d(P −P)(z) + R2(P, P)
(8)
17

<!-- p.18 -->
for distributions P and P, where ϕ(z; P) is a mean-zero, ﬁnite-variance function satisfying
R
ϕ(z; P) dP(z) = 0 and
R
ϕ(z; P)2 dP(z) < ∞, and R2(P, P) is a second-order remainder
term (which means it only depends on products or squares of diﬀerences between P and P).
This expansion suggests that generic plug-in estimators of the form bψpi = ψ(bP) have a ﬁrst-
order bias, since evaluating the expansion at (bP, P) gives
ψ(bP) −ψ(P) = −
Z
ϕ(z; bP) dP(z) + R2(bP, P)
after noting that
R
ϕ(z; bP) dbP(z) = 0 since the inﬂuence curve ϕ has mean zero. The following
example illustrates with the average treatment eﬀect parameter.
Example 2 (continued). A plug-in estimator for the average treatment eﬀect functional ψ =
E{E(Y | X, A = 1)} is given by bψpi = Pn{bµ(X)}, for bµ(x) an estimator of µ(x) = E(Y | X =
x, A = 1). Suppose for simplicity that bµ is estimated on a separate sample independent of the
sample on which Pn operates. Then the bias of this plug-in estimator is given by
E( bψpi −ψ) =
Z
E{bµ(x) −µ(x)} dP(x),
which is just the integrated bias of the regression estimator bµ itself. For generic estimators bµ
this integrated bias would be expected to be of the same order as the say pointwise bias itself,
and so in large nonparametric models with standard tuning (e.g., via cross-validation) would be
larger than 1/√n. Intuitively, this plug-in estimator (if used without special tuning) essentially
makes the problem of parameter estimation as hard as regression estimation, whereas the
results of the previous section suggest the former should be easier (e.g., in terms of smaller
mean squared errors, of the order 1/√n, being achievable).
Crucially, the expansion (5) also suggests how to correct or de-bias generic plug-in estima-
tors, namely by estimating the bias term −
R
ϕ(z; bP) dP(z) and subtracting it oﬀ. Since this
expression is just a mean, a natural estimator is given by the corresponding sample average
−Pn{ϕ(Z; bP)}, leading to the bias-corrected estimator
bψ = ψ(bP) + Pn{ϕ(Z; bP)}.
(9)
This estimator is also often called a one-step estimator, and can be viewed as a generaliza-
tion of Newton methods for mimicking maximum likelihood estimators in parametric models
[Bickel et al., 1993, Pfanzagl, 1982].
Example 2 (continued). The one-step estimator for the average treatment eﬀect functional
ψ = E{E(Y | X, A = 1)} is
bψ = Pn

bµ(X) + A{Y −bµ(X)}
bπ(X)

where bµ and bπ are estimators of µ(x) = E(Y | X = x, A = 1) and π(x) = P(A = 1 | X = x).
18

<!-- p.19 -->
Example 5 (continued). Let ψ =
R R
µ(x, a)dG(a | x) dP(x) denote the stochastic interven-
tion eﬀect, where µ(x, a) = E(Y | X = x, A = a) and π(a | x) = P(A = a | X = x). The
one-step estimator is given by
bψ = Pn
"X
a
bµ(X, a)g(a | X) + g(A | X)
bπ(A | X)
n
Y −bµ(X, A)
o#
.
Example 6 (continued). Let ψ =
E{E(Y |X,R=1)−E(Y |X,R=0)}
E{E(A|X,R=1)−E(A|X,R=0)} ≡
E{µ(X,1)−µ(X,0)}
E{η(X,1)−η(X,0)} denote the
local average treatment eﬀect with instrument R. The one-step estimator is given by
bψ = Pn{bµ(X, 1) −bµ(X, 0)}
Pn{bη(X, 1) −bη(X, 0)}
"
1 −
Pn{ϕden(Z; bP)}
Pn{bη(X, 1) −bη(X, 0)}
#
+
Pn{ϕnum(Z; bP)}
Pn{bη(X, 1) −bη(X, 0)}
where
ϕnum(z; P) =
2Z −1̟
(Z | X)
n
Y −µ(X, Z)
o
+ µ(X, 1) −µ(X, 0)
ϕden(z; P) =
2Z −1̟
(Z | X)
n
A −η(X, Z)
o
+ η(X, 1) −η(X, 0).
Alternatively one could use the one-step estimators for the numerator and denominator sepa-
rately, yielding bψ = Pn{ϕnum(Z; bP)}/Pn{ϕden(Z; bP)}.
Example 7 (continued). Let µ11(x2, x1) = E(Y | A2 = 1, X2 = x2, A1 = 1, X1 = x1),
πt(ht) = P(At = 1 | Ht = ht) for Ht = (Xt, At−1), and let
ψ ≡E(Y 11) =
Z Z
E(Y | A2 = 1, X2, A1 = 1, X1) dP(X2 | A1 = 1, X1) dP(X1)
denote the g-formula functional. The one-step estimator is given by
bψ = Pn

A2A1
bπ2(H2)bπ1(H1)
n
Y −bµ11(X2, X1)
o
+
A1
bπ1(H1)
h
bµ11(X2, X1) −bE{bµ(X2, X1) | A1 = 1, X1}
i
+ bE{bµ(X2, X1) | A1 = 1, X1}

.
Example 10 (continued). The one-step estimator for the expected density functional ψ =
E{p(Z)} is
bψ = 2Pn{bp(Z)} −
Z
bp(z)2 dz.
The one-step estimator (9) can be analyzed in some generality, as it is a simple average of
an estimated function. By deﬁnition we have the important decomposition
bψ −ψ = ψ(bP) + Pn{ϕ(Z; bP)} −ψ(P)
= (Pn −P){ϕ(Z; bP)} + R2(bP, P)
= (Pn −P){ϕ(Z; P)} + (Pn −P){ϕ(Z; bP) −ϕ(Z; P)} + R2(bP, P)
≡S∗+ T1 + T2
(10)
19

<!-- p.20 -->
where the ﬁrst line follows by deﬁnition of the one-step estimator bψ, the second by the expan-
sion (5), and the third after adding and subtracting (Pn −P){ϕ(Z; P)}. The ﬁrst term
S∗= (Pn −P){ϕ(Z; P)}
is a simple sample average of a ﬁxed function, and so by the central limit theorem, for example,
it behaves as a normally distributed random variable with variance var(ϕ)/n, up to error
oP(1/√n). The second term
T1 = (Pn −P){ϕ(Z; bP) −ϕ(Z; P)}
is often called an empirical process term, and is typically of smallest order since it is a sample
average of a term with shrinking variance (as long as ϕ(z; bP) converges to ϕ(z; P) in a sense
to be made formal shortly). The third term
T2 = R2(bP, P) = ψ(bP) −ψ(P) +
Z
ϕ(z; bP) dP(z)
is the really crucial one. For non-bias-corrected plug-in estimators, this term will generally
dominate, but for one-step estimators it will generally involve second-order products of errors,
which can be negligible under nonparametric conditions (such as sparsity or smoothness).
Remark 4 (Alternatives to One-Step Correction). Although the above one-step estimator is
intuitive and relatively straightforward to analyze, it is not the only way to construct eﬃcient
estimators of pathwise diﬀerentiable functionals in nonparametric models. For example, one
alternative (which sometimes reduces to one-step estimation) is to solve an estimating equation
of the form
Pn{ϕ(z; bP, ψ)} = 0
in ψ, where we write the inﬂuence curve as ϕ(z; bP) = ϕ(z; bP, ψ) to stress that in general it
depends on the parameter of interest ψ. Of course if the inﬂuence curve is linear in the pa-
rameter, i.e., taking the form ϕ(z; P) = φ(z; P)−ψ(P), then the estimating equation approach
is equivalent to the one-step correction; however in the general nonlinear case these could lead
to distinct estimators. Another alternative to one-step correction is to use targeted maximum
likelihood estimation (TMLE) [van der Laan and Rose, 2011, van der Laan and Rubin, 2006].
TMLE does not correct bias on the parameter scale by adding an estimate of bias to the
plug-in estimator; instead, it aims to correct bias on the distributional scale, by constructing
a ﬂuctuated estimate bP∗for which Pn{ϕ(Z; bP∗)} ≈0, so that
ψ(bP∗) ≈ψ(bP∗) + Pn{ϕ(Z; bP∗)},
i.e., a plug-in estimator based on the ﬂuctuated distribution bP∗solves the eﬃcient inﬂuence
curve estimating equation and behaves like a one-step estimator asymptotically. Despite its
asymptotic equivalence to the one-step estimator, an argument for using TMLE is that it could
give better ﬁnite-sample properties, for example if ψ(P) and ψ(bP∗) are bounded, e.g., in [0, 1].
A simple one-step estimator can potentially lie outside such bounds on the parameter space
depending on the behavior of the correction term Pn{ϕ(z; bP)}.
Based on the decomposition (10), the task of analyzing the one-step estimator bψ (e.g., de-
riving its rate of convergence and limiting distribution, and determining if and when it attains
20
