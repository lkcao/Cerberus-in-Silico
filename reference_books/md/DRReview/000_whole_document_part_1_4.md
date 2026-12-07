# (whole document) (part 1/4)

Source: Kennedy (2022) Semiparametric doubly robust targeted double machine learning: a review, arXiv:2203.06469. PDF pages 1-10. Cite as [DRReview/000_whole_document_part_1_4.md p.N].

<!-- p.1 -->
arXiv:2203.06469v2  [stat.ME]  26 Jan 2023
Semiparametric Doubly Robust Targeted
Double Machine Learning: A Review ∗†
Edward H. Kennedy
Department of Statistics & Data Science
Carnegie Mellon University
edward@stat.cmu.edu
Contents
1
Introduction
2
1.1
Notation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
2
2
Setup: Target Parameters & Model Assumptions
3
2.1
Examples of Functionals . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
2.2
Model Assumptions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
6
3
Benchmarks: Nonparametric Eﬃciency Bounds
6
3.1
Parametric Submodels . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
7
3.2
Pathwise Diﬀerentiability
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
8
3.3
The Best Lower Bound & Eﬃcient Inﬂuence Function
. . . . . . . . . . . . . .
10
3.4
Deriving Inﬂuence Functions . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
3.4.1
Two Simple Strategies . . . . . . . . . . . . . . . . . . . . . . . . . . . .
13
3.4.2
Strategy 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
3.4.3
Strategy 2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
15
4
Methods: Inﬂuence Function-Based Estimators
17
4.1
Using IFs to Correct Plug-In Estimators . . . . . . . . . . . . . . . . . . . . . .
17
4.2
Empirical Process Term T1
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
21
4.3
Remainder Bias Term T2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25
5
Some Extensions & Open Problems
27
5.1
New Functionals
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
27
5.2
High Complexity Regimes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28
5.3
Non-Pathwise Diﬀerentiable Functionals . . . . . . . . . . . . . . . . . . . . . .
28
A Appendix
34
A.1 Two Derivations of the Inﬂuence Function of the ATE
. . . . . . . . . . . . . .
34
A.1.1
Integral Equation Approach . . . . . . . . . . . . . . . . . . . . . . . . .
34
A.1.2
Gateaux Derivative Approach . . . . . . . . . . . . . . . . . . . . . . . .
36
∗The title is somewhat tongue-in-cheek, reﬂecting a lack of uniﬁed terminology in this area.
†This review largely follows material from a workshop I started giving in 2016 (the ﬁrst was in March 2016
for the UNC Causal Inference Research Group). Slides can be found here.

<!-- p.2 -->
1
Introduction
In this review we cover the basics of eﬃcient nonparametric parameter estimation (also called
functional estimation), with a focus on parameters that arise in causal inference problems.
We review both eﬃciency bounds (i.e., what is the best possible performance for estimating
a given parameter?) and the analysis of particular estimators (i.e., what is this estimator’s
error, and does it attain the eﬃciency bound?) under weak assumptions.
We consider the standard setup for functional estimation problems. Namely, we suppose
we observe a sample of independent observations (Z1, ..., Zn) all identically distributed accord-
ing to some unknown probability distribution P, which is assumed to lie in some model (i.e.,
set of distributions) P. Importantly, the goal is not to estimate all of P, or even an individual
component of P such as a regression or density function. Instead the goal is to estimate some
structured combination of components, called a target parameter or functional ψ : P 7→Rq. A
functional can be viewed as a map from the model to some space, which we take as the reals
for simplicity (we will often focus on q = 1, since extensions to the multivariate q ≥2 setup
are typically straightforward).
We will see throughout this review that the special structure of functionals, being combi-
nations of components of P, endows this estimation problem with many interesting nuances.
For example, fast √n rates of convergence can be achieved in nonparametric models, in stark
contrast to the problems of nonparametric regression or density estimation.
By now, there are many reviews and resources available on the topic of parameter es-
timation in modern ﬂexible nonparametric models, e.g., Bickel et al. [1993], van der Vaart
[2000], van der Vaart [2002], van der Laan and Robins [2003], Tsiatis [2006], Kosorok [2008],
van der Laan and Rose [2011], Petersen and van der Laan [2014], Kennedy [2016], Chernozhukov et al.
[2018], Kennedy [2018], Díaz [2020], and Hines et al. [2022], among others. In this review, we
put special emphasis on minimax-style eﬃciency bounds, worked examples, and practical
shortcuts for easing derivations. We gloss over most technical details, in the interest of high-
lighting important concepts and providing intuition for main ideas.
1.1
Notation
We write counterfactual outcomes as Y a, i.e., the value of Y that would have been observed
had we set A = a. At times we subscript expectations and other quantities with the distribu-
tion under which they are taken, i.e., EP(Y | X = x) for an expectation under distribution
P. When the distribution is clear from context, we sometimes omit subscripts; in general,
quantities without subscripts are meant to be taken under some generic P in the model, or
else under the true distribution P. We denote convergence in distribution by ⇝and conver-
gence in probability by
p→. We use standard big-oh and little-oh notation, i.e., Xn = OP(rn)
means Xn/rn is bounded in probability and Xn = oP(rn) means Xn/rn
p→0. To ease notation
we sometimes omit arguments for functions of multiple arguments, e.g., ϕ = ϕ(z; P) when
the arguments are clear or secondary to the discussion. We use Pn to denote the empirical
measure so that sample averages are written as Pn(f) = Pn{f(Z)} =
1
n
P
i f(Zi).
For a
possibly random function bf, we similarly write P( bf) = P{ bf(Z)} =
R bf(z) dP(z), and we let
∥bf∥2 =
R bf(z)2 dP(z) denote the squared L2(P) norm.
2

<!-- p.3 -->
2
Setup: Target Parameters & Model Assumptions
2.1
Examples of Functionals
Here we give a list of examples of functionals, some of which arise from causal inference prob-
lems, and some of which do not. Many (but certainly not all) functionals in causal inference
and missing data take the form of regression functions averaged over covariate distributions.
Example 1. (Regression function) Suppose Z = (X, Y ). The regression of Y on X is given
by ψ = ψ(x) = E(Y | X = x).
Example 2. (Average treatment eﬀect) Suppose Z = (X, A, Y ) for confounders X, treatment
A, and outcome Y . Then under causal positivity, consistency, and no unmeasured confounding
assumptions, the mean outcome if all in the population were treated at level A = a is identiﬁed
as the expected regression function
ψ = E(Y a) = E{E(Y | X, A = a)},
where we use the convention E(Y | X, A = a) ≡µa(X) for µa(x) = E(Y | X = x, A = a),
so the outer expectation in the above is over the marginal distribution of X. Corresponding
contrasts are identiﬁed as E(Y 1 −Y 0) = E{E(Y | X, A = 1) −E(Y | X, A = 0)}, for example.
Remark 1 (Identifying Assumptions). Since the focus of this work is on statistical estimation
and inference, rather than identiﬁcation, we only brieﬂy mention causal identifying assump-
tions, as in the previous example. The discussion in subsequent sections holds for the parame-
ters of interest deﬁned purely in statistical terms, regardless of whether the causal assumptions
hold (excepting statistical assumptions like positivity, which we also mostly gloss over).
Example 3. (Mean missing outcome) Suppose Z = (X, A, AY ) for covariates X, missing
indicator A, and outcome Y (which is only observed when A = 1). Then under positivity
and missing at random assumptions, the mean outcome in the population is identiﬁed as the
expected regression function
ψ = E(Y ) = E{E(Y | X, A = 1)}.
This is mathematically equivalent to the mean outcome if all were treated at level A = 1 from
the previous example, and so statistical methods are identical.
Example 4. (Variance-weighted treatment eﬀect) Suppose Z = (X, A, Y ) for confounders X,
treatment A, and outcome Y . Then under causal positivity, consistency, and no unmeasured
confounding assumptions, a variance-weighted average treatment eﬀect is identiﬁed as
ψ = E{w(X)E(Y 1 −Y 0 | X)} = E{cov(A, Y | X)}
E{var(A | X)}
for weights w(X) = var(A | X)/E{var(A | X)} [Li et al., 2011, Robins et al., 2008].
3

<!-- p.4 -->
Example 5. (Stochastic intervention eﬀect) Suppose Z = (X, A, Y ) for confounders X, treat-
ment A, and outcome Y . Then under positivity, consistency, and no unmeasured confounding
assumptions, the mean outcome if treatments were sampled as A ∼dG(a | x) for everyone in
the population is identiﬁed as
ψ = E{E(Y | X, A∗)} =
Z Z
E(Y | X = x, A = a) dG(a | x) dP(x).
We refer to Díaz and van der Laan [2012], Haneuse and Rotnitzky [2013], Young et al. [2014],
and Kennedy [2019] for further discussion.
Example 6. (Instrumental variable eﬀects) Suppose Z = (X, R, A, Y ) for confounders X,
instrumental variable (IV) R, treatment A, and outcome Y . Then under positivity, consistency,
IV-unconfoundedness, exclusion, instrumentation, and monotonicity assumptions, the average
treatment eﬀect among compliers with Ar=1 > Ar=0 is given by
ψ = E(Y a=1 −Y a=0 | Ar=1 > Ar=0) = E{E(Y | X, R = 1) −E(Y | X, R = 0)}
E{E(A | X, R = 1) −E(A | X, R = 0)} .
Replacing monotonicity with an eﬀect homogeneity assumption, the same statistical functional
instead represents an eﬀect on the treated [Ogburn et al., 2015].
Under a diﬀerent eﬀect
homogeneity assumption, the related but diﬀerent ratio estimand
ψ = E
E(Y | X, R = 1) −E(Y | X, R = 0)
E(A | X, R = 1) −E(A | X, R = 0)

identiﬁes the average treatment eﬀect [Wang and Tchetgen Tchetgen, 2018].
Example 7. (Time-varying treatment eﬀects) Suppose Z = (X1, A1, ..., Xt, At, ..., XT , AT , Y )
for time-varying confounders Xt, treatments At, and ﬁnal outcome Y . Then under consistency,
with sequential versions of positivity and no unmeasured confounding assumptions, the mean
outcome if all in the population followed treatment sequence aT = (a1, ..., aT ) is identiﬁed as
ψ = E(Y aT ) =
Z
· · ·
Z
E(Y | XT = xT , AT = aT )
T
Y
t=1
dP(xt | xt−1, at−1).
This is known as Robins’ g-formula [Robins, 1986, Robins and Hernán, 2009, van der Laan and Robins,
2003]. The projection of this quantity (as a function of aT ) onto an approximating marginal
structural model g(aT ; β) is given by
ψ = arg min
β∈Rp
Z
w(aT )
n
E(Y aT ) −g(aT ; β)
o2
dν(aT )
where E(Y aT ) is identiﬁed via the expression above, w is a speciﬁed weight function, and ν is
a dominating measure for the distribution of AT .
4

<!-- p.5 -->
Example 8. (Mediation eﬀects) Suppose Z = (X, A, M, Y ) for confounders X, treatment
A, mediator M, and outcome Y .
Then under positivity, consistency, and no unmeasured
confounding assumptions for (A, M), the controlled direct eﬀect of treatment A, keeping the
mediator ﬁxed at M = m, is identiﬁed by
E(Y a,m −Y a′,m) = E{E(Y | X, A = a, M = m) −E(Y | X, A = a′, M = m)}.
Indirect eﬀects can be identiﬁed analogously [Imai et al., 2010, Pearl, 2009, Tchetgen Tchetgen and Shpitser,
2012]. The natural direct eﬀect of treatment, when the mediator is set to what it would have
been under A = a, is identiﬁed by
E(Y a,Ma −Y a′,Ma) = E{E(Y | X, A = a)} −E
Z
E(Y | X, A = a′, M = m) dP(m | X, A = a).
with indirect eﬀects again identiﬁed similarly. Natural mediation eﬀects require weaker posi-
tivity assumptions than controlled eﬀects.
Example 9. (Treatment eﬀect bounds) Suppose Z = (X, A, Y ) for confounders X, treatment
A, and outcome Y . Then under consistency and positivity assumptions, the average treatment
eﬀect is bounded within
ψ = [ψℓ, ψu] = E{E(Y | X, A = a)} ± δP(A̸ = a)
as long as |E(Y a | X, A = a)−E(Y a | X, A̸ = a)| ≤δ (note this is weaker than no unmeasured
confounding, which implies δ = 0) [Luedtke et al., 2015, Richardson et al., 2014].
Example 10. (Expected density) Let Z have density p. Then the expected density is
ψ = E{p(Z)} =
Z
p(z)2 dz.
This functional is a staple of the classical functional estimation literature and arises in tuning
parameter selection in density estimation [Bickel and Ritov, 1988, Birgé and Massart, 1995].
Example 11. (Entropy) Let Z have density p. Then the entropy is
ψ = −
Z
p(z) log p(z) dz = −E{log p(Z)}.
Example 12. (f-divergence) Let Z = (A, Y ) for A ∈{0, 1} a group indicator and Y a
random variable with conditional density p(y | a). Then the f-divergence of p(y | a = 1) from
p(y | a = 0) is
ψ =
Z
f
p(y | a = 1)
p(y | a = 0)

p(y | a = 0) dy
for a known function f. Particular choices of f yield Kullback-Leibler, Hellinger, total varia-
tion, and χ2 distances, for example [Kandasamy et al., 2015].
5

<!-- p.6 -->
2.2
Model Assumptions
Recall from Section 1 that the distribution P from which we sample is assumed to lie in a
model, i.e., set of distributions P. In this review we focus on nonparametric models; in Sec-
tion 3 we typically take P to be the simplest nonparametric model, consisting of all probability
distributions on the sample space, while in Section 4 we introduce models with smoothness or
sparsity. We focus on nonparametric rather than semiparametric models mostly for simplicity;
many ideas extend to the more restricted semiparametric case, and we refer to Bickel et al.
[1993], van der Laan and Robins [2003], and Tsiatis [2006] for more details there. As noted
in Remark 1, we only brieﬂy mention identifying assumptions, despite their importance, since
the focus of this review is on the statistical aspects of causal inference, post-identiﬁcation.
3
Benchmarks: Nonparametric Eﬃciency Bounds
After having selected an appropriate target parameter ψ matching the scientiﬁc question of
interest, identifying (or bounding) it under appropriate causal or other assumptions, and lay-
ing out a statistical model P (which in our case will be nonparametric), a next line of business
is to understand lower bounds or benchmarks for estimation error. In other words, how well
can we possibly hope to estimate the parameter ψ over the model P? This is important both
theoretically, as a fundamental measure of the statistical diﬃculty of estimating ψ, as well as
practically, since it helps tell us whether a particular method is optimally eﬃcient, making
the best use of the data (if not, one may need to search for better, more eﬃcient methods).
Note there are two parts to showing optimality: (i) that no estimator can do better than some
benchmark, and (ii) that a particular estimator does in fact attain that benchmark. Part (i)
is discussed in this section, and part (ii) in the next section.
A classic benchmarking or lower bound result for smooth parametric models is the Cramer-
Rao bound [Casella and Berger, 2001, van der Vaart, 2002]. In its simplest form, this result
states that for smooth parametric models P = {Pθ : θ ∈R} and smooth functionals (i.e., with
Pθ and ψ(θ) diﬀerentiable in θ), the variance of any unbiased estimator bψ must satisfy
varθ( bψ) ≥
ψ′(θ)2
varθ{sθ(Z)},
(1)
where sθ(z) =
∂
∂θ log pθ(z) is the score function, i.e., no unbiased estimator can have smaller
variance than the above ratio. A standard way to benchmark estimation error more generally
is through minimax lower bounds of the form
inf
bψ
sup
P ∈P
EP
h
{ bψ −ψ(P)}2i
≥Rn.
(2)
These kinds of lower bounds say that the risk for estimating ψ (in this case, in terms of worst-
case mean squared error), over the model P, cannot be smaller than Rn. For example, when
ψ(P) is a density or regression function, and P is the class of all s-smooth Hölder densities,
then Rn = Cn−1/(1+d/2s) [Tsybakov, 2009].
Indeed the Cramer-Rao bound (1) also acts as a benchmark in a more general minimax
sense. In fact, for smooth parametric models, one can go beyond global lower bounds of the
6

<!-- p.7 -->
form (2) and say something about more nuanced local minimax behavior. This is illustrated
in the following theorem.
Theorem 1 (Theorem 8.11, van der Vaart [2000]). Assume Pθ is diﬀerentiable in quadratic
mean at θ with nonsingular Fisher information Iθ = varθ{sθ(Z)}. If ψ(θ) is diﬀerentiable at
θ, with ψ′(θ) = ∂
∂θψ(θ), then for any estimator bψ it follows that
inf
δ>0 lim inf
n→∞
sup
∥θ′−θ∥<δ
n Eθ′
h
{ bψ −ψ(θ′)}2i
≥ψ′(θ)varθ{sθ(Z)}−1ψ′(θ)T.
Intuitively, Theorem 1 says the (asymptotic, worst-case) mean squared error cannot be
smaller than ψ′(θ)2/nvarθ{sθ(Z)}, for any estimator bψ in a smooth parametric model.
Thus optimality in the above local asymptotic minimax sense is somewhat settled for
smooth parametric models. However, what if anything does this say about larger semi- or
nonparametric models? Can the above Cramer-Rao bounds be exploited to construct lower
bound benchmarks there as well? These questions will be answered in the following subsection.
3.1
Parametric Submodels
The standard way to connect classic Cramer-Rao bounds for parametric models to larger
more complicated nonparametric models is through a technical device called the parametric
submodel [Stein, 1956]. We ﬁrst give a deﬁnition, then describe high-level ideas and give some
examples.
Deﬁnition 1. A parametric submodel is a smooth parametric model Pǫ = {Pǫ : ǫ ∈R} that
satisﬁes (i) Pǫ ⊆P, and (ii) Pǫ=0 = P.
Thus, in words, a parametric submodel is a parametric model that (i) is contained in the
larger model P of interest, and (ii) equals the true distribution at ǫ = 0, i.e., contains the
truth P. It is important to recognize that a parametric submodel is a technical device used
to extend theory from parametric to nonparametric nodels, and not a tool for data analysis
[Tsiatis, 2006]; in particular, to ensure that property (ii) Pǫ=0 = P holds, parametric submod-
els must depend on the true distribution P, which is of course unknown.
The high-level idea behind using submodels is that it is never harder to estimate a param-
eter over a smaller model, relative to a larger one in which the smaller model is contained.
So any lower bound for a submodel will also be a valid lower bound for the larger model P.
Of course, valid but vacuous lower bounds are easy to construct (e.g., the mean squared error
can be no less than zero), so in the next section we will also have to show that these bounds
are relevant, in the sense that they can actually be attained under some plausible conditions.
It turns out that, for the purposes of constructing lower bound benchmarks for functional
estimation, it often suﬃces to use one-dimensional parametric submodels. A common choice
of submodel for nonparametric P is, for some mean-zero function h : Z →R,
pǫ(z) = dP(z){1 + ǫh(z)}
(3)
7

<!-- p.8 -->
where ∥h∥∞≤M < ∞and ǫ < 1/M so that pǫ(z) ≥0. Note for this submodel the score
function is
∂
∂ǫ log pǫ(z)|ǫ=0 =
∂
∂ǫ log{1 + ǫh(z)}|ǫ=0 = h(z). Therefore the Cramer-Rao lower
bound for some Pǫ in the example one-dimensional submodel Pǫ above is given by
ψ′(Pǫ)2
varPǫ{sǫ(Z)} =
 ∂
∂ǫψ(Pǫ)|ǫ=0
	2
EPǫ{h(Z)2}
.
Other examples of submodels can be found in Section 4.2 of Tsiatis [2006], for example.
Since any lower bound for the submodel Pǫ is also a lower bound for P, the best and
most informative is the greatest such lower bound. Can we say anything about the best such
lower bound for generic functionals and/or submodels? The next two subsections consider this
question.
3.2
Pathwise Diﬀerentiability
Recall the Cramer-Rao bound
 ∂
∂ǫψ(Pǫ)|ǫ=0
	2
EPǫ{sǫ(Z)2}
(4)
for submodel Pǫ described in the previous subsection. To ﬁnd the best such lower bound,
we would like to optimize the above over all Pǫ in some submodel. It is not a priori clear
how generally this can be accomplished, since diﬀerent functionals ψ could yield very diﬀer-
ent numerators. Therefore let us ﬁrst consider what we can say about the derivative in the
numerator of (4), for a large class of pathwise diﬀerentiable functionals.
Namely, suppose the functional ψ : P 7→R is smooth, as a map from distributions to the
reals, in the sense that it admits a kind of distributional Taylor expansion
ψ(P) −ψ(P) =
Z
ϕ(z; P ) d(P −P)(z) + R2(P, P)
(5)
for distributions P and P, often called a von Mises expansion, where ϕ(z; P) is a mean-
zero, ﬁnite-variance function satisfying
R
ϕ(z; P) dP(z) = 0 and
R
ϕ(z; P)2 dP(z) < ∞, and
R2(P, P) is a second-order remainder term (which means it only depends on products or
squares of diﬀerences between P and P).
Intuitively, the von Mises expansion above is just an inﬁnite-dimensional or distributional
analog of a Taylor expansion, with ϕ(z; Q) acting as a usual derivative term; it describes how
the functional ψ changes locally when the distribution changes from P to P. For example,
when Z ∈{1, ..., k} is discrete and so P and P have k countable components, the von Mises
expansion reduces to a standard multivariate Taylor expansion with
R2(P, P) = ψ(p1, ..., pk) −ψ(p1, ..., pk) −
X
j
∂
∂tj
ψ(t1, ..., tk)

t=p (pj −pj).
We refer to Fisher and Kennedy [2021] for more intuition and visual illustrations.
8

<!-- p.9 -->
Remark 2. The von Mises terminology comes from, e.g., von Mises [1947], and has been used
by Fernholz [1983], van der Vaart [2000], Robins et al. [2009], Kandasamy et al. [2015], among
others. The function ϕ(z; P) has been referred to as an inﬂuence function, pathwise derivative,
gradient, and Neyman orthogonal score [Bickel et al., 1993, Chernozhukov et al., 2018, Newey,
1994, Pfanzagl, 1982, Tsiatis, 2006, van der Laan and Robins, 2003]. However it can be impor-
tant to distinguish between the inﬂuence function for a parameter, as in (5), and the inﬂuence
function for an estimator; this point will be discussed in more detail in the next section. To
distinguish between the two, we typically refer to the inﬂuence function for a parameter as in
(5) as an inﬂuence curve. Note that for now, the expansion (5) is only a smoothness property
of the functional ψ : P 7→R, and has nothing to do yet with any data or estimation procedure.
Many important functionals satisfy the expansion (5); we detail a few in the following
examples.
Example 2 (continued). The average treatment eﬀect or missing outcome functional
ψ(P) = EP {EP(Y | X, A = 1)}
satisﬁes (5) with
ϕ(Z; P) =
1(A = 1)
P(A = 1 | X)
n
Y −EP(Y | X, A = 1)
o
+ EP(Y | X, A = 1) −ψ(P)
and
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
µ(x) = EP(Y | X = x, A = 1).
Example 4 (continued). The expected conditional covariance functional
ψ(P) = EP{covP (A, Y | X)}
satisﬁes (5) with
ϕ(Z; P) =
n
A −EP(A | X)
on
Y −EP (Y | X)
o
−ψ(P)
and
R2(P, P) =
Z n
π(x) −π(x)
on
µ(x) −µ(x)
o
dP(x)
where π(x) = EP(A | X = x) and µ(x) = EP (Y | X = x), with π and µ corresponding
versions under P.
9

<!-- p.10 -->
Example 10 (continued). The expected density functional
ψ(P) = EP{p(Z)} =
Z
p(z)2 dz
satisﬁes (5) with
ϕ(Z; P) = 2
n
p(Z) −ψ(P)
o
and
R2(P, P) = −
Z n
p(z) −p(z)
o2
dz.
A related notion of smoothness is pathwise diﬀerentiability, i.e., that
∂
∂ǫψ(Pǫ)

ǫ=0=
Z
ϕ(z; P)sǫ(z) dP(z)
(6)
for every smooth submodel Pǫ. This is implied by the von Mises expansion (5), under regularity
conditions, by taking (P, Q) = (Pǫ, P), diﬀerentiating both sides and noting that R2 being
second order means
∂
∂ǫR2(P, Pǫ)

ǫ=0= 0.
For more details, see for example Lemma 2 of Kennedy et al. [2021]; the above condition is
essentially equivalent to what Chernozhukov et al. [2018] refer to as Neyman orthogonality.
Pathwise diﬀerentiability (6), and the von Mises expansion (5) more generally, play key roles
in both deriving lower bound benchmarks (via the eﬃcient inﬂuence function) and construct-
ing estimators that attain the benchmark. We will continue exploring this ﬁrst role in the
following subsection.
3.3
The Best Lower Bound & Eﬃcient Inﬂuence Function
Armed with the smoothness of our functional ψ, as characterized by the von Mises expansion
(5) and related pathwise diﬀerentiability (6), we now have enough to characterize the greatest
lower bound for generic smooth parametric submodels.
For simplicity consider the particular submodel in (3); it turns out this class of submodel
is often suﬃcient to yield relevant (attainable) lower bounds. For this submodel, the score is
sǫ(z) = h(z) and by pathwise diﬀerentiability we have
∂
∂ǫψ(Pǫ)

ǫ=0=
Z
ϕ(z; P)h(z) dP(z).
Therefore over all Cramer-Rao bounds at ǫ = 0 we have
sup
Pǫ
ψ′(Pǫ)2
var{sǫ(Z)} = sup
h
E{ϕ(Z; P)h(Z)}2
E{h(Z)2}
≤E{ϕ(Z; P)2} = var{ϕ(Z)}
where the ﬁrst equality follows by pathwise diﬀerentiability and the form of the submodel, and
the inequality by Cauchy-Schwarz. The fact that the greatest lower bound is not just bounded
above by E(ϕ2) = var(ϕ), but that this upper bound is actually attained follows from the fact
that, for one of the submodels we can take h(z) = ϕ(z; P), as long as ϕ is in the tangent space
(i.e., closure of submodel score space). We refer to Lemma 25.19 of van der Vaart [2000] for
more details and discussion.
10
