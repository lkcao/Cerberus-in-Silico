# III Observational studies > Observational Studies, Selection Bias, and Nonparametric Identification of Causal Effects > Sufficient conditions for nonparametric identification of causal effects

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 168-172. Cite as [Ding/072_sufficient_conditions_for_nonparametric_identifi.md p.N].

<!-- p.168 -->
142
10 Observational Studies
is generally biased for the causal effects defined above. For example,
τPF −τT = E{Y (0) | Z = 1} −E{Y (0) | Z = 0}
and
τPF −τC = E{Y (1) | Z = 1} −E{Y (1) | Z = 0}
are not zero in general, and they quantify the selection bias. They measure
the differences in the means of the potential outcomes across the treatment
and control groups.
Why is randomization so important? Rubin (1978) first used potential
outcomes to quantify the benefit of randomization. We have used the fact in
Chapter 9 that
Z
{Y (1), Y (0)}
(10.1)
in the CRE, which implies that the selection bias terms are both zero:
τPF −τT = E{Y (0) | Z = 1} −E{Y (0) | Z = 0} = 0
and
τPF −τC = E{Y (1) | Z = 1} −E{Y (1) | Z = 0} = 0.
So under the CRE in (10.1), we have
τ = τT = τC = τPF.
(10.2)
From the above discussion, the fundamental benefit of randomization is to
balance the distributions of the potential outcomes across the treatment and
control groups. This is a much stronger guarantee than balancing the distri-
butions of the observed covariates.
Without randomization, the selection bias terms can be arbitrarily large,
especially for unbounded outcomes. This highlights the fundamental difficulty
of causal inference with observational studies.
10.3
Sufficient conditions for nonparametric identifica-
tion of causal effects
10.3.1
Identification
Causal inference with observational studies is challenging. It relies on strong
assumptions. A strategy is to use the information from the pretreatment co-
variates and assume that conditioning on the observed covariates X, the se-
lection bias terms are zero, that is,
E{Y (0) | Z = 1, X}
=
E{Y (0) | Z = 0, X},
(10.3)
E{Y (1) | Z = 1, X}
=
E{Y (1) | Z = 0, X}.
(10.4)

<!-- p.169 -->
10.3 Sufficient conditions for nonparametric identification of causal effects 143
The assumptions in (10.3) and (10.4) state that the differences in the means of
the potential outcomes across the treatment and control groups are entirely
due to the difference in the observed covariates. So given the same value
of the covariates, the potential outcomes have the same means across the
treatment and control groups. Mathematically, (10.3) and (10.4) ensure that
the conditional versions of the effects in (10.2) are identical:
τ(X) = τT(X) = τC(X) = τPF(X),
where
τ(X)
=
E{Y (1) −Y (0) | X},
τT(X)
=
E{Y (1) −Y (0) | Z = 1, X},
τC(X)
=
E{Y (1) −Y (0) | Z = 0, X},
τPF(X)
=
E(Y | Z = 1, X) −E(Y | Z = 0, X).
In particular, τ(X) is often called the conditional average causal effect
(CATE).
A key result in this chapter is that the average causal effect τ is non-
parametrically identifiable under (10.3) and (10.4). The notion of nonpara-
metrically identifiability does not appear frequently in classic statistics, but
it is key to causal inference with observational studies. I first give an abstract
definition below.
Definition 10.1 (identification) A parameter θ is identifiable if it can be
written as a function of the distribution of the observed data under certain
model assumptions. A parameter θ is nonparametrically identifiable if it can
be written as a function of the distribution of the observed data without any
parametric model assumptions.
Definition 10.1 is too abstract at the moment. I will use more concrete
examples in later chapters to illustrate its meaning. It is often neglected in
classic statistics problems. For instance, the mean θ = E(Y ) is nonpara-
metrically identifiable if we have IID draws of Yi’s; the Pearson correlation
coefficient θ = ρY X is nonparametrically identifiable if we have IID draws of
the pairs (Xi, Yi)’s. In those examples, the parameters are nonparametrically
identifiable automatically. However, Definition 10.1 is fundamental in causal
inference with observational studies. In particular, the parameter of interest
τ = E{Y (1) −Y (0)} depends on some unobserved random variables, so it is
unclear whether it is nonparametrically identifiable based on observed data.
Under the assumptions in (10.3) and (10.4), it is nonparametrically identifi-
able, with details below.
Because τPF(X) depends only on the observables, it is nonparametrically
identified by definition. Moreover, (10.3) and (10.4) ensure that the three
causal effects are the same as τPF(X), so τ(X), τT(X) and τC(X) are all
nonparametrically identified. Consequently, the unconditional versions are also

<!-- p.170 -->
144
10 Observational Studies
nonparametrically identified under (10.3) and (10.4) due to the law of total
expectation:
τ = E{τ(X)},
τT = E{τT(X) | Z = 1},
τC = E{τC(X) | Z = 0}.
From now on, I will focus on τ unless stated otherwise (Chapter 13 will be an
exception). The following theorem summarizes the identification formulas of
τ.
Theorem 10.1 Under (10.3) and (10.4), the average causal effect τ is iden-
tified by
τ
=
E{τ(X)}
(10.5)
=
E{E(Y | Z = 1, X) −E(Y | Z = 0, X)}
(10.6)
=
Z
{E(Y | Z = 1, X = x) −E(Y | Z = 0, X = x)}f(x)dx. (10.7)
The formula (10.6) was formally established by Rosenbaum and Rubin
(1983b), which is also called the g-formula by Robins (see Hern´an and Robins,
2020).
With a discrete covariate, we can write the identification formula in The-
orem 10.1 as
τ
=
X
x
E(Y | Z = 1, X = x)pr(X = x)
−
X
x
E(Y | Z = 0, X = x)pr(X = x),
(10.8)
and also the simple difference in means as
τPF
=
X
x
E(Y | Z = 1, X = x)pr(X = x | Z = 1)
−
X
x
E(Y | Z = 0, X = x)pr(X = x | Z = 0)
(10.9)
by the law of total probability. Comparing (10.8) and (10.9), we can see that al-
though both formulas compare the conditional expectations E(Y | Z = 1, X =
x) and E(Y | Z = 0, X = x), they average over different distributions of the
covariates. The causal parameter τ averages the conditional expectations over
the common distribution of the covariates, but the difference in means τPF
averages the conditional expectations over two different distributions of the
covariates in the treated and control groups.
Usually, we impose a stronger assumption.
Assumption 10.1 (ignorability) We have
Y (z)
Z | X
(z = 0, 1).
(10.10)

<!-- p.171 -->
10.3 Sufficient conditions for nonparametric identification of causal effects 145
Assumption 10.1 has many names:
1.
ignorability due to Rubin (1978)3;
2.
unconfoundedness which is popular among epidemiologists;
3.
selection on observables which is popular among social scientists;
4.
conditional independence which is merely a description of the nota-
tion
in the assumption.
Sometimes, we impose an even stronger assumption.
Assumption 10.2 (strong ignorability) We have
{Y (1), Y (0)}
Z | X.
(10.11)
Assumption 10.2 is called strong ignorability (Rubin, 1978; Rosenbaum and
Rubin, 1983b). If the parameter of interest is τ, then the stronger Assump-
tions 10.1 and 10.2 are just imposed for notational simplicity thanks to the
conditional independence notation
. They are not necessary for identifying
τ. However, they can not be relaxed if the parameter of interest is the causal
effects on other scales (for example, distribution, quantile, or some transfor-
mation of the outcome). The strong ignorability assumption requires that the
potential outcomes vector be independent of the treatment given the covari-
ates, but the ignorability assumption only requires each potential outcome be
independent of the treatment given covariates. The former is stronger than
the latter. However, their difference is rather technical and of pure theoretical
interests; see Problem 10.5. In most reasonable statistical models, they both
hold; see Section 10.3.2 below. We will not distinguish them in this book and
will simply use ignorability to refer to both.
10.3.2
Plausibility of the ignorability assumption
A fundamental problem of causal inference with observational studies is the
plausibility of the ignorability assumption. The discussion in Chapter 10.3.1
may seem too mathematical in the sense that the ignorability assumption
serves as a sufficient condition to ensure the nonparametric identification of the
average causal effect. What is its scientific meaning? Intuitively, it rules out all
unmeasured covariates that affect the treatment and outcome simultaneously.
Those “common causes” of the treatment and outcome are called confounders.
That is why the ignorability assumption is also called the unconfoundedness
assumption. More transparently, we can interpret the ignorability assumption
3The reason for using this name is unclear based on the discussion in this book. In fact,
it is from the Bayesian perspective of causal inference. It is beyond the scope of this book.

<!-- p.172 -->
146
10 Observational Studies
based on the outcome data-generating process. If
Y (1)
=
g1(X, V1),
Y (0)
=
g0(X, V0),
Z
=
1{g(X, V ) ≥0}
with (V1, V0)
V , then both Assumptions 10.1 and 10.2 hold. In the above
data-generating process, the “common causes” X of the treatment and the
outcome are all observed, and the remaining random components are inde-
pendent. If the data-generating process changes to
Y (1)
=
g1(X, U, V1),
Y (0)
=
g0(X, U, V0),
Z
=
1{g(X, U, V ) ≥0}
with (V1, V0)
V , then Assumptions 10.1 and 10.2 do not hold in general. The
unmeasured “common cause” U induces dependence between the treatment
and the potential outcomes even conditional on the observed covariates X. If
we do not have access to U and analyze the data based only on (Z, X, Y ), the
final estimator will be biased for the causal parameter in general. This type
of bias is called the omitted variable bias in econometrics; see Problem 16.2 in
a later chapter.
The ignorability assumption can be reasonable if we observe a rich set
of covariates X that affect the treatment and the outcome simultaneously. I
start with this assumption to discuss identification and estimation strategies
in Part III of this book. However, it is fundamentally untestable. We may
justify it based on the scientific background knowledge, but we are often not
sure whether it holds or not. Parts IV and V of this book will discuss other
strategies when the ignorability assumption is not plausible.
10.4
Two simple estimation strategies and their limita-
tions
10.4.1
Stratification or standardization based on discrete co-
variates
If the covariate Xi ∈{1, . . . , K} is discrete, then ignorability (10.10) reads as
Y (z)
Z | X = k
(z = 0, 1; k = 1, . . . , K),
which essentially assumes that the observational study is an SRE under the
superpopulation framework in Chapter 9. Therefore, we can use the estimator
ˆτ =
K
X
k=1
π[k]
n ˆ¯Y[k](1) −ˆ¯Y[k](0)
o
,
