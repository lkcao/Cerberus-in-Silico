# (whole document) (part 3/4)

Source: Kennedy (2022) Semiparametric doubly robust targeted double machine learning: a review, arXiv:2203.06469. PDF pages 21-30. Cite as [DRReview/002_whole_document_part_3_4.md p.N].

<!-- p.21 -->
the nonparametric eﬃency bound of Theorem 2) boils down to understanding the behavior of
the empirical process term T1 and bias term T2.
In particular, when the T1 and T2 terms are of the order oP(1/√n), then the sample average
term S∗dominates the decomposition, and so
√n( bψ −ψ) = √nS∗+ oP(1) ⇝N

0, var{ϕ(Z; P)}

by the central limit theorem and Slutsky’s theorem. Such a conclusion would yield several
crucial insights, including:
1. bψ is root-n consistent,
2. bψ is asymptotically normal, with asymptotically valid 95% conﬁdence intervals for ψ
given by the closed-form expression bψ ± 1.96
q
c
var{ϕ(Z; bP)}/n,
3. bψ is eﬃcient in the local asymptotic minimax sense of Theorem 2.
The next two subsections detail conditions under which the terms T1 and T2 can be negli-
gible relative to S∗, even in large nonparametric models where one only assumes some smooth-
ness or sparsity, for example.
4.2
Empirical Process Term T1
There are two main approaches for arguing that the empirical process term
T1 = (Pn −P){ϕ(Z; bP) −ϕ(Z; P)}
is of the order oP(1/√n): one is based on assuming the function class {ϕ(z; P) : P ∈P} and
corresponding estimators are not too complex (e.g., Donsker), and the other is to use sample
splitting. Both approaches can be viewed as ways to avoid a certain kind of overﬁtting, as will
be discussed in detail shortly.
Regardless of which of these two approaches is used, at minimum it is generally also
required that ϕ(Z; bP) be converging to ϕ(Z; P) in L2(P) norm, i.e., that
∥ϕ(; bP) −ϕ(; P)∥2 ≡
Z n
ϕ(z; bP) −ϕ(z; P)
o2
dP(z) = oP(1).
(11)
Some intuition for this latter requirement is that if ϕ(Z; bP) is converging to ϕ(Z; P), then T1 is
a sample average of a quantity tending to zero, and so would not only be bounded after scaling
by √n (i.e., of order OP(1/√n)), but tending to zero in probability (i.e., of order oP(1/√n)).
In general this would be satisﬁed if bP converges to P (or for relevant estimated components
appearing in ϕ) and if ϕ(; P) is smooth in P. The next example illustrates with the average
treatment eﬀect functional.
21

<!-- p.22 -->
Example 2 (continued). For the average treatment eﬀect functional ψ = E{E(Y | X, A = 1)}
the one-step estimator is given by
bψ = Pn

bµ(X) + A{Y −bµ(X)}
bπ(X)

and we have
T1 = (Pn −P)

bµ(X) + A{Y −bµ(X)}
bπ(X)
−µ(X) −A{Y −µ(X)}
π(X)

≡(Pn −P){ bf(Z) −f(Z)}
since (Pn −P)( bψ −ψ) = ( bψ −ψ)(Pn −P)(1) = 0. Now note that
bf −f =

1 −A
π

(bµ −µ) + A(Y −bµ)
bππ
(π −bπ)
and so one set of simple suﬃcient conditions for (11) to hold for ( bf −f) is that
1. π(x) ≥ǫ and bπ(x) ≥ǫ with probability one, for some ǫ > 0,
2. |Y −bµ| ≤C with probability one, for some C < ∞, and
3. ∥bµ −µ∥= oP(1) and ∥bπ −π∥= oP(1),
since under these conditions it follows that
∥bf −f∥≤

1 + 1
ǫ

∥bµ −µ∥+
C
ǫ2

∥π −bπ∥.
Note boundedness of |Y −bµ| could be relaxed to bounded moment conditions, as usual (e.g.,
using Holder’s inequality).
Remark 5. For so-called doubly robust inﬂuence functions, it can in some cases be enough to
argue T 1 = oP(1/√n) for T 1 = (Pn −P){ϕ(Z; bP) −ϕ(Z; P)}, where only some components
of P equal P, while others can merely be set to whatever corresponding estimators converge
to. For the average treatment eﬀect functional, for example, one may only have consistency
of bπ but not bµ, in which case one could deﬁne ϕ(Z; P) = µ(X) + A{Y −µ(X)}
π(X)
, where µ̸ = µ
is deﬁned as the misspeciﬁed limit of bµ. However, in this case the inﬂuence function ϕ(Z; P)
would not be the eﬃcient one, and in general the T2 term would be too large to be of order
oP(1/√n), and so would contribute to the limiting distribution. If bπ and bµ were estimated
with parametric models, the contribution from the T2 term could behave like a sample average
asymptotically, but for nonparametric estimators this would not hold in general, and so there
the rate of convergence would in general degrade from 1/√n to something slower, depending
on the rate at which π was estimated.
Now we brieﬂy describe a ﬁrst approach for analyzing the empirical process term T1 in
nonparametric models, which is based on assuming the function class {ϕ(z; P) : P ∈P} and
corresponding estimators are not too complex (e.g., Donsker). We only brieﬂy describe this
approach for two primary reasons: (i) as the more classical approach, there are already widely
available references [Andrews, 1994, Kennedy, 2016, Kosorok, 2008, van der Vaart, 2000, 2002,
van der Vaart and Wellner, 1996], (ii) the second way to control the term T1, using sample
22

<!-- p.23 -->
splitting, is much simpler and requires weaker assumptions. Nonetheless we give some intu-
ition for the main idea here.
Intuitively, when not using sample splitting (i.e., when bP is estimated on the same sample
on which Pn operates), the bias correction in the one-step estimator (9) is using the same
data twice, for two diﬀerent tasks, in a kind of “double-dipping”. One task is to construct
relevant nuisance components in bP, and the other to estimate the bias term Pn{ϕ(Z; bP)}. This
double-dipping introduces a threat of overﬁtting. A nice illustration of this overﬁtting can be
found in Figure 2 of Chernozhukov et al. [2018], and the surrounding discussion. One natural
way to avoid overﬁtting in general is to not ﬁt overly complex models; this is precisely what a
Donsker-type assumption on the complexity of P and bP achieves. In particular, Donsker classes
include smooth parametric models, but also bounded monotone functions, smooth functions
with bounded partial derivatives, Sobolev classes, functions with bounded sectional variation,
etc. (van der Vaart [2000] has a nice review in Chapter 19).
However, Donsker assumptions can still be restrictive, as noted for example by Robins et al.
[2008] (Remark 2.8), Zheng and van der Laan [2010], and Chernozhukov et al. [2018], and may
require avoiding commonly used methods such as lasso or random forests. Chernozhukov et al.
[2018] points out how high-dimensional models can fail to be Donsker, and more generally have
large entropy unless one imposes potentially overly strict sparsity assumptions.
Luckily, there is a straightforward alternative to employing Donsker-type conditions, which
is simpler to analyze despite requiring weaker assumptions: sample-splitting (and its swapped
analog, now commonly referred to as cross-ﬁtting).
Sample-splitting allows one to com-
pletely avoid complexity restrictions (only requiring consistency (11)), but also greatly sim-
pliﬁes proofs. The latter advantage seems to have driven its initial use in functional estima-
tion problems, as in, e.g., Hasminskii and Ibragimov [1978], Pfanzagl [1982], Schick [1986],
Bickel and Ritov [1988], etc. It is important to note that although using sample-splitting and
cross-ﬁtting for handling terms like T1 has become popular recently, it does have a long history,
going back nearly half a century, at least.
Using sample splitting has some straightforward and simple intuition in this context: to
avoid the overﬁtting that can come with the aforementioned “double-dipping” (i.e., using the
data twice, once to estimate bP and again to estimate the mean Pn{ϕ(Z; bP)}), just formally
separate these two estimation tasks, performing them on diﬀerent independent samples.
More speciﬁcally, cross-ﬁtting works as follows. First randomly split observations Zn =
(Z1, ..., Zn) into K disjoint folds. This can be formalized notationally via n realizations of a
random variable F ∈{1, ..., K}, drawn independently of the data Zn, where Fi = k means
subject i is assigned to fold k. Then we can let bP−k denote an estimator of P (or its relevant
components appearing in the inﬂuence curve ϕ) that only uses observations Fi̸ = k, i.e.,
excludes fold k. Note that there will be K diﬀerent such estimators, since there are K folds.
Then, rather than constructing the estimator in (9), where bP and Pn are built from and
operator on the same sample, instead one constructs the estimator
bψ =
K
X
k=1
Nk
n

bψk
(12)
23

<!-- p.24 -->
where Nk = P
i 1(Fi = k) is the number of observations in the kth fold and
bψk = ψ(bP−k) + Pk
n
n
ϕ(Z; bP−k)
o
(13)
is the usual one-step estimator in the kth fold, with Pk
nf(Z) = N −1
k
P
Fi=k f(Zi) the empirical
measure over the kth fold. Then for each bψk the decomposition (10) becomes
bψk −ψ = ψ(bP−k) + Pk
n
n
ϕ(Z; bP−k)
o
−ψ(P)
= (Pk
n −P){ϕ(Z; bP−k)} + R2(bP−k, P)
= (Pk
n −P){ϕ(Z; P)} + (Pk
n −P){ϕ(Z; bP−k) −ϕ(Z; P)} + R2(bP−k, P)
≡S∗
k + T1k + T2k
(14)
by the exact same logic as before, and similarly
bψ −ψ = S∗+
K
X
k=1
Nk
n
 
T1k + T2k

≡S∗+ T1 + T2
which follows since PK
k=1

Nk
n

S∗
k = (Pn −P){ϕ(Z; P)} = S∗. If the number of folds K is
ﬁnite, then the order of the terms PK
k=1(Nk/n)(T1k + T2k) is the same as maxk(T1k + T2k),
and one can just focus on T1k and T2k separately. Note the number of folds K would not be
ﬁnite if it scaled with n, as in leave-one-out cross-validation, which requires a diﬀerent analysis.
Remark 6. Typically one uses equally sized folds so that Nk = n/K, at least approximately,
in which case bψ is just an average of the fold-speciﬁc estimators bψk, and similarly T1 and T2
are averages of the T1k and T2k terms, respectively.
Here we assume a ﬁxed number of folds K, and so can analyze the terms T1k and T2k on
their own (the former here, and the latter in the next subsection). By virtue of the sample
splitting, somewhat remarkably, a simple bias-variance analysis combined with Chebyshev’s
inequality is enough to control the T1k terms. This is illustrated in the following lemma from
Kennedy et al. [2020], though the same ideas are found in aforementioned earlier work using
sample splitting as well.
Lemma 1 (Kennedy et al. [2020]). Let bf(z) be a function estimated from a sample ZN =
(Zn+1, . . . , ZN), and let Pn denote the empirical measure over (Z1, . . . , Zn), which is indepen-
dent of ZN. Then
(Pn −P)( bf −f) = OP
 
∥bf −f∥
√n
!
.
Proof. First note that, conditional on ZN, the term in question has mean zero since
E
n
Pn( bf −f)
 ZNo
= E( bf −f | ZN) = P( bf −f).
The conditional variance is
var
n
(Pn −P)( bf −f)
 ZNo
= var
n
Pn( bf −f)
 ZNo
= 1
nvar( bf −f | ZN) ≤∥bf −f∥2/n.
24

<!-- p.25 -->
Therefore by iterated expectation and Chebyshev’s inequality we have
P
(
|(Pn −P)( bf −f)|
∥bf −f∥/√n
≥t
)
= E
"
P
(
|(Pn −P)( bf −f)|
∥bf −f∥/√n
≥t
 ZN
)#
≤1
t2 .
Thus for any ǫ > 0 we can pick t = 1/√ǫ so that the probability above is no more than ǫ,
which yields the result.
Thus the above lemma shows how, as long as ϕ(z; bP) is consistent for ϕ(z; P) in L2(P)
norm, and there are ﬁnitely many folds K, then sample-splitting/cross-ﬁtting ensures that
T1 = P
k(Nk/n)T1k = oP(1/√n), which is asymptotically negligible relative to the sample
average term S∗. Importantly, no complexity-restricting conditions using Donsker classes or
entropy bounds are required, which means arbitarily ﬂexible methods can be accomodated
(e.g., lasso, random forests), as long as they are consistent. Due to its simplicity, the sample-
splitting-based approach is arguably also more transparent, as it only requires reasoning about
means and variances, rather than Donsker classes and empirical processes.
We summarize the above results in the following proposition.
Proposition 1. Let bψ denote the cross-ﬁt estimator in (12). Assume K ≤C < ∞is ﬁnite,
and that ∥ϕ(z; bP−k) −ϕ(z; P)∥= oP(1) for each k. Then
bψ −ψ = (Pn −P){ϕ(Z; P)} + T2 + oP(1/√n)
for T2 = PK
k=1

Nk
n

R2(bP−k, P) and R2(P, P) = ψ(P) −ψ(P) +
R
ϕ(z; P ) dP(z).
4.3
Remainder Bias Term T2
We are now a step closer to obtaining estimators that are: (i) root-n consistent, (ii) asymp-
totically normal, and (iii) eﬃcient in the local asymptotic minimax sense of Theorem 2. The
last step is to analyze the bias term T2, which typically needs to be studied on a case-by-case
basis. This T2 term is what makes bias-corrected estimators like (9) and (12) special, e.g.,
allows them to be asymptotically unaﬀected by nuisance estimation.
For example, simple
plug-in estimators would have similar decompositions as in Proposition 1, with similarly small
T1 terms, but the analog of the T2 term would in general never be oP(1/√n). In contrast, for
inﬂuence function-based estimators given above, the T2 term just equals
T2 = R2(bP, P)
for R2(P, P) = ψ(P) −ψ(P) +
R
ϕ(z; P) dP(z) the remainder of the distributional Taylor
expansion (5) (or T2 = PK
k=1(Nk
n )R2(bP−k, P) in the cross-ﬁtting case, which is basically the
same, as we assume K is ﬁnite throughout). Therefore the bias term T2 is essentially a byprod-
uct of deriving and verifying the expansion (5), and in such cases will involve second-order
products of diﬀerences between bP and P. Thus if each such error is of the order n−1/4, the
product of will be of the order 1/√n. In what follows we illustrate with several examples.
25

<!-- p.26 -->
Example 2 (continued). For the average treatment eﬀect or missing outcome functional
ψ(P) = EP {EP(Y | X, A = 1)}
the remainder in (5) is given by
R2(P, P) =
Z 
1
π(x) −
1
π(x)
 n
µ(x) −µ(x)
o
π(x) dP(x)
where π(x) = P(A = 1 | X = x) and π(x) = P(A = 1 | X = x), and similarly for
µ(x) = EP(Y | X = x, A = 1). Therefore if bπ(x) ≥ǫ with probability one we have
|R2(bP, P)| ≤
1
ǫ
 Z
|π(x) −bπ(x)||µ(x) −bµ(x)| dP(x) ≤
1
ǫ

∥bπ −π∥∥bµ −µ∥
by Cauchy-Schwarz. Thus if ∥bπ −π∥= oP(n−1/4) and ∥bµ −µ∥= oP(n−1/4), for example, then
T2 = oP(1/√n), as desired (though note that π and µ do not have to be estimated at the same
rates for T2 = oP(1/√n) to hold: any such combination whose product is oP(1/√n) would
suﬃce). Conditions under which L2(P) errors satisfy, e.g., ∥bπ −π∥= oP(n−1/4) are available
for many popular estimators. For example, if π is s-smooth (i.e., contained in a Hölder class
with index s, so that all partial derivatives up to order s −1 are bounded and the highest
order are continuous), and bπ is a minimax optimal estimator (e.g., using local polynomials)
then with appropriate tuning
∥bπ −π∥= OP

n−
1
2+d/s

[Györﬁet al., 2002, Tsybakov, 2009], and so for example the rate would be oP(n−1/4) if d/s < 2,
i.e., the smoothness was more than half the dimension. Similarly, if π is s-sparse and estimated
say via lasso at a rate like
∥bπ −π∥= OP
 r
s log d
n
!
[Bradic et al., 2019b, Chernozhukov et al., 2018, Farrell, 2015], then the rate would be oP(n−1/4)
if s = o(√n/ log d), i.e., the sparsity s scales slower than √n up to log factors. Similar re-
sults can be obtained for random forests, neural networks, etc., under appropriate conditions
[Farrell et al., 2021].
Example 4 (continued). For the expected conditional covariance functional
ψ(P) = EP{covP (A, Y | X)}
the remainder in (5) is given by
R2(P, P) =
Z n
π(x) −π(x)
on
µ(x) −µ(x)
o
dP(x)
where π(x) = EP (A | X = x) and µ(x) = EP (Y | X = x). Therefore
|R2(bP, P)| ≤∥bπ −π∥∥bµ −µ∥
by Cauchy-Schwarz, and so this functional has the same kind of double robustness properties
as the average treatment eﬀect function in Example 2.
26

<!-- p.27 -->
Example 10 (continued). For the expected density functional
ψ(P) = EP{p(Z)} =
Z
p(z)2 dz
the remainder in (5) is given by R2(P, P) = −
R
{p(z) −p(z)}2 dz, so that
|R2(bP, P)| = ∥bp −p∥2
where in a slight abuse of notation ∥· ∥above denotes the L2(ν) norm for ν the uniform
measure. Thus for the expected density, the standard one-step estimator is not doubly robust,
but still has nuisance errors that consist of a second-order product; therefore this estimator
will still be root-n consistent, asymptotically normal, and eﬃcient as long as the density is
estimated at faster than n−1/4 rates.
The above examples illustrate the kinds of arguments one can use to show the bias term T2
is of order oP(1/√n). For some functionals, the remainder term in the expansion (5) can take
multiple possible forms, some of which may be more or less useful depending on context (e.g.,
consider the expected conditional covariance in Example 4 and note that µ = πµ1 + (1 −π)µ0
for µa(x) = E(Y | X = x, A = a)), and in some cases the remainder terms can be quite
complicated to derive (e.g., for longitudinal causal eﬀects like Example 7 when there are more
than two timepoints).
We summarize the above results in the following proposition.
Proposition 2. Let bψ denote the cross-ﬁt estimator in (12). Assume K ≤C < ∞is ﬁnite,
∥ϕ(z; bP−k) −ϕ(z; P)∥= oP(1) for each k, and that T2 ≡PK
k=1

Nk
n

R2(bP−k, P) = oP(1/√n),
where R2(P, P) = ψ(P) −ψ(P) +
R
ϕ(z; P) dP(z). Then
bψ −ψ = (Pn −P){ϕ(Z; P)} + oP(1/√n)
and so bψ is root-n consistent, asymptotically normal, and minimax optimal in the local asymp-
totic sense of Theorem 2 if ϕ is the eﬃcient inﬂuence function.
5
Some Extensions & Open Problems
Although the theory sketched in previous sections has by now a relatively long history and is
quite well-developed, there are many extensions and open problems still remaining, which will
be important to further develop in coming years. Here we brieﬂy detail some recent examples.
5.1
New Functionals
First, every functional has a somewhat unique remainder term R2 in the expansion (5), leading
to corresponding unique bias term T2 in the decomposition (10) (though see Rotnitzky et al.
[2019] for some unifying properties). Thus, as new parameters are developed in causal infer-
ence and other ﬁelds, for example for newly deﬁned causal eﬀects (e.g., Díaz and van der Laan
27

<!-- p.28 -->
[2012], Haneuse and Rotnitzky [2013], Kennedy [2019], Young et al. [2014] for stochastic inter-
vention eﬀects), or with new data structures (e.g., Ogburn et al. [2017], Tchetgen Tchetgen and VanderWeele
[2012], van der Laan [2014] for network data), or under new identifying assumptions (e.g.,
Tchetgen Tchetgen et al. [2020]), it will be crucial to understand the operating characteristics
of these new quantities. This includes understanding terms like R2 in (5) and T2 in (10), even
if this uses some already well-developed theoretical tools or arguments. One of the fascinating
aspects of causal inference is that there are many diﬀerent ways to characterize causal eﬀects,
each with its own nuances and subtleties.
5.2
High Complexity Regimes
In this review we focused on discussing conditions under which estimators are root-n consistent
and asymptotically normal. However, when underlying nuisance functions are not smooth or
sparse enough relative to the dimension, root-n consistency will be impossible to attain. For
example, if a regression function is s-smooth with s = 5, but the dimension of the covariates
is 50, then the minimax rate is n−1/12, much slower than the n−1/4 rates discussed in the
previous section. This opens up several questions not addressed in this review: When inﬂuence
function-based estimators like (9) and (12) are not root-n consistent, can any other estimator
be? When are root-n rates achievable? What is the best possible rate that can be achieved
when root-n rates are not achievable? Important progress along these lines has been made for
complex causal eﬀect-style functionals in the last decade by Robins et al. [2008, 2009, 2017],
but many open problems remain, including: (i) minimax rates for other functionals beyond
the average treatment eﬀect and expected conditional covariance, and (ii) minimax rates for
models with nuisances in non-Hölder function spaces [Bradic et al., 2019a].
5.3
Non-Pathwise Diﬀerentiable Functionals
Throughout this review we have considered functionals that satisfy the von Mises / distri-
butional Taylor expansion (5).
As explained and illustrated throughout, many important
parameters in causal inference and other ﬁelds do satisfy this expansion; however, there are
also many parameters that do not. These parameters are often referred to as non-pathwise
diﬀerentiable.
Non-pathwise diﬀerentiability arises in at least two prominent settings: (i)
non-smooth ﬁnite-dimensional parameters, and (ii) inﬁnite-dimensional parameters. By non-
smooth ﬁnite-dimensional parameters, we mean parameters that resemble those studied in
this review (e.g., take values in R and, e.g., can be represented as expectations over nuisance
functions), but involve non-diﬀerentiable functions of nuisance quantities, such as indicators,
maximums, absolute values, etc. These arise often, e.g., in the optimal treatment regime liter-
ature [Hirano and Porter, 2012, Laber et al., 2014, Luedtke and van der Laan, 2016, Murphy,
2003]. For example, under standard no unmeasured confounding and other assumptions, the
value of the mean-optimal treatment regime is given by
E
h
µ1(X)1{µ1(X) ≥µ0(X)} + µ0(X)1{µ1(X) < µ0(X)}
i
where µa(x) = E(Y | X = x, A = a). Since the nuisance functions µa appear inside non-
smooth indicator functions, many arguments from the previous sections cannot be applied
directly. Interestingly, though, it can be shown that the inﬂuence function for the value still
exists under a margin condition [Luedtke and van der Laan, 2016, van der Laan, 2013], but in
28

<!-- p.29 -->
general this is not the case.
A second place where pathwise diﬀerentiability fails is for parameters that are not simple
expectations, but are instead given by inﬁnite-dimensional curves or functions, like regression
and density functions. These arise in many important and common settings in causal inference,
for example: eﬀects of continuous treatments [Díaz and van der Laan, 2013, Kennedy et al.,
2017, Rubin and van der Laan, 2006], counterfactual density estimation [Kennedy et al., 2021,
Kim et al., 2018, Robins and Rotnitzky, 2001, Westling and Carone, 2020], heterogeneous ef-
fect estimation [Foster and Syrgkanis, 2019, Kennedy, 2020, Kennedy et al., 2022, Nie and Wager,
2021, Semenova and Chernozhukov, 2017], etc. Interestingly, although these quantities take
values in inﬁnite-dimensional function spaces like densities or regressions, they also involve
structured combinations of nuisance quantities, and so are really regression/functional hy-
brids; it turns out that tools and concepts from standard functional estimation can therefore
be adapted to these settings. For example, consider the conditional average treatment eﬀect
parameter
τ(x) = E(Y | X = x, A = 1) −E(Y | X = x, A = 0);
the function τ(x) can be very smooth or sparse, even when the individual regression func-
tions it diﬀerences are not. Exploiting such smoothness or sparsity when it exists requires
adapting ideas described in this review to the inﬁnite-dimensional context.
We refer to
Foster and Syrgkanis [2019], Kennedy [2020], Kennedy et al. [2022], Nie and Wager [2021],
Semenova and Chernozhukov [2017] for some examples of such adaptation.
Acknowledgements
EK gratefully acknowledges support from NSF Grants DMS1810979 and CAREER Award
2047444, and NIH R01 Grant LM013361-01A1.
References
D. W. Andrews. Empirical process methods in econometrics. Handbook of Econometrics, 4:
2247–2294, 1994.
P. J. Bickel and Y. Ritov. Estimating integrated squared density derivatives: sharp best order
of convergence estimates. Sankhy¯a, pages 381–393, 1988.
P. J. Bickel, C. A. Klaassen, Y. Ritov, and J. A. Wellner. Eﬃcient and Adaptive Estimation
for Semiparametric Models. Baltimore: Johns Hopkins University Press, 1993.
L. Birgé and P. Massart.
Estimation of integral functionals of a density.
The Annals of
Statistics, 23(1):11–29, 1995.
J. Bradic, V. Chernozhukov, W. K. Newey, and Y. Zhu. Minimax semiparametric learning
with approximate sparsity. arXiv preprint arXiv:1912.12213, 2019a.
J. Bradic, S. Wager, and Y. Zhu. Sparsity double robust inference of average treatment eﬀects.
arXiv preprint arXiv:1905.00744, 2019b.
G. Casella and R. L. Berger. Statistical Inference. Duxbury Press, 2001.
29

<!-- p.30 -->
V. Chernozhukov, D. Chetverikov, M. Demirer, E. Duﬂo, C. Hansen, W. Newey, and J. M.
Robins. Double/debiased machine learning for treatment and structural parameters. The
Econometrics Journal, 21(1):C1–C68, 2018.
I. Díaz. Machine learning in the estimation of causal eﬀects: targeted minimum loss-based
estimation and double/debiased machine learning. Biostatistics, 21(2):353–358, 2020.
I. Díaz and M. J. van der Laan. Population intervention causal eﬀects based on stochastic
interventions. Biometrics, 68(2):541–549, 2012.
I. Díaz and M. J. van der Laan. Targeted data adaptive estimation of the causal dose-response
curve. Journal of Causal Inference, 1(2):171–192, 2013.
M. H. Farrell. Robust inference on average treatment eﬀects with possibly more covariates
than observations. Journal of Econometrics, 189(1):1–23, 2015.
M. H. Farrell, T. Liang, and S. Misra. Deep neural networks for estimation and inference.
Econometrica, 89(1):181–213, 2021.
L. T. Fernholz. Von Mises calculus for statistical functionals, volume 19. Springer Science &
Business Media, 1983.
A. Fisher and E. H. Kennedy. Visually communicating and teaching intuition for inﬂuence
functions. The American Statistician, 75(2):162–172, 2021.
D.
J.
Foster
and
V.
Syrgkanis.
Orthogonal
statistical
learning.
arXiv preprint
arXiv:1901.09036, 2019.
L. Györﬁ, M. Kohler, A. Krzykaz, and H. Walk. A Distribution-Free Theory of Nonparametric
Regression. Springer, 2002.
S. Haneuse and A. Rotnitzky. Estimation of the eﬀect of interventions that modify the received
treatment. Statistics in Medicine, 32(30):5260–5277, 2013.
R. Z. Hasminskii and I. A. Ibragimov. On the nonparametric estimation of functionals. Pro-
ceedings of the 2nd Prague Symposium on Asymptotic Statistics, pages 41–51, 1978.
O. Hines, O. Dukes, K. Diaz-Ordaz, and S. Vansteelandt. Demystifying statistical learning
based on eﬃcient inﬂuence functions. The American Statistician, (just-accepted):1–48, 2022.
K. Hirano and J. R. Porter. Impossibility results for nondiﬀerentiable functionals. Economet-
rica, 80(4):1769–1790, 2012.
H. Ichimura and W. K. Newey. The inﬂuence function of semiparametric estimators. Quanti-
tative Economics, 13(1):29–61, 2022.
K. Imai, L. Keele, and T. Yamamoto. Identiﬁcation, inference and sensitivity analysis for
causal mediation eﬀects. Statistical science, pages 51–71, 2010.
K. Kandasamy, A. Krishnamurthy, B. Poczos, L. Wasserman, and J. M. Robins. Nonpara-
metric von mises estimators for entropies, divergences and mutual informations. Advances
in Neural Information Processing Systems, 28, 2015.
30
