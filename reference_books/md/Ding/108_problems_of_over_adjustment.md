# IV Difficulties and challenges of observational studies > Difficulties of Unconfoundedness in Observational Studies for Causal Effects > Problems of over-adjustment

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 249-254. Cite as [Ding/108_problems_of_over_adjustment.md p.N].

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

<!-- p.250 -->
22416 Difficulties of Unconfoundedness in Observational Studies for Causal Effects
diagram, X is observed, but U1 and U2 are unobserved. If we change the value
of Z, the value of Y will not change at all. So the true causal effect of Z on
Y must be 0. From the data-generating equations, we can read that Z
Y , so
the association between Z and Y is 0, and, in particular,
τPF = E(Y | Z = 1) −E(Y | Z = 0) = 0.
This means that without adjusting for the covariate X, the simple estimator
is unbiased for the true parameter.
However, if we condition on X, then U1/ U2 | X, and consequently, Z / Y |
X and
Z
{E(Y | Z = 1, X = x) −E(Y | Z = 0, X = x)}f(x)dx ̸= 0
in general. To gain intuition, we consider the case with Normal linear models1:





X = aU1 + bU2 + εX,
Z = cU1 + εZ,
Y = Y (z) = dU2 + εY ,
where (U1, U2, εX, εZ, εY )
IID
∼N(0, 1). We have
cov(Z, Y ) = cov(cU1 + εZ, dU2 + εY ) = 0,
but by the result in Problem 1.3, the partial correlation coefficient between Z
and Y given X is2
ρZY |X
=
ρZY −ρZXρY X
p
1 −ρ2
ZX
p
1 −ρ2
Y X
∝
−ρZXρY X
∝
−cov(Z, X)cov(Y, X)
=
−abcd,
the product of the coefficients on the path from Z to Y . So the unadjusted
estimator is unbiased but the adjusted estimator has a bias proportional to
abcd.
The following simple example illustrates M-bias.
> ## M bias with
large
sample
size
> n
= 10^6
> U1 = rnorm(n)
> U2 = rnorm(n)
1It is not ideal for our discussion of binary Z, but it simplifies the derivations. Ding and
Miratrix (2015) gave a detailed discussion with more natural models for binary Z.
2The notation ∝reads as “proportional to” and allows us to drop some unimportant
constants.

<!-- p.251 -->
16.3 Problems of over-adjustment
225
> X
= U1 + U2 + rnorm(n)
> Y
= U2 + rnorm(n)
> ## with a continuous
treatment Z
> Z
= U1 + rnorm(n)
> round(summary(lm(Y ~ Z))$coef[2, 1], 3)
[1] 0
> round(summary(lm(Y ~ Z + X))$coef[2, 1], 3)
[1]
-0.2
>
> ## with a binary
treatment Z
> Z
= (Z >= 0)
> round(summary(lm(Y ~ Z))$coef[2, 1], 3)
[1] 0.002
> round(summary(lm(Y ~ Z + X))$coef[2, 1], 3)
[1]
-0.42
16.3.2
Z-bias
Consider the following causal diagram:
U
b

c

X
a
/ Z
τ
/ Y
with the data generating process3
(
Z = aX + bU + εZ,
Y (z) = τz + cU + εY ,
where (U, X, εZ, εY ) are IID N(0, 1). In this data-generating process, we have
X
U, X / Z, and X affects Y only through Z.
The unadjusted estimator is
τunadj
=
cov(Z, Y )
var(Z)
=
cov(Z, τZ + cU)
var(Z)
=
τ + ccov(aX + bU, U)
var(Z)
=
τ +
cb
a2 + b2 + 1,
3Again, we generate continuous Z from a linear model to simplify the derivations. Ding
et al. (2017b) extended the theory to more general causal models, especially for binary Z.

<!-- p.252 -->
22616 Difficulties of Unconfoundedness in Observational Studies for Causal Effects
which has bias bc/(a2 + b2 + 1). The adjusted estimator from the OLS of Y
on (Z, X) satisfies
(
E{Z(Y −τadjZ −αX)} = 0,
E{X(Y −τadjZ −αX)} = 0.
Solve the above linear system of (τadj, α) to obtain the formula of τadj:
τadj = τ +
bc
b2 + 1,
(16.1)
which has bias bc/(b2 + 1). I relegate the details for solving the linear system
of (τadj, α) as Problem 16.1.
So the unadjusted estimator has a smaller bias than the adjusted estimator.
More interestingly, the stronger the association between X and Z is (measured
by a), the larger the bias of the adjusted estimator is.
The mathematical derivation is not extremely hard. But this type of bias
seems rather mysterious. Here is the intuition. The treatment is a function of
X, U, and other random errors. If we condition on X, it is merely a function
of U and other random errors. Therefore, conditioning on X makes Z less
random, and more critically, makes the unmeasured confounder U play a more
important role in Z. Consequently, the confounding bias due to U is amplified
by conditioning on X. This idealized example illustrates the danger of over-
adjusting for some covariates.
Heckman and Navarro-Lozano (2004) observed this phenomenon in simu-
lation studies. Wooldridge (2016, technical report in 2006) verified it in linear
models. Pearl (2010a, 2011) explained it using causal diagrams. Ding et al.
(2017b) provided a more general theory as well as some intuition for this phe-
nomenon. This type of bias is called Z-bias because, in Pearl’s original papers,
he used the symbol Z for our variable X. Throughout the book, however, Z
is used for the treatment variable. In Part V of this book, we will call Z an
instrumental variable if it satisfies the causal diagram presented in this sub-
section. This justifies the instrumental variable bias as another name for this
type of bias.
The following simple example illustrates Z-bias.
> ## Z bias with
large
sample
size
> n
= 10^6
> X = rnorm(n)
> U = rnorm(n)
> Z = X + U + rnorm(n)
> Y = U + rnorm(n)
>
> round(summary(lm(Y ~ Z))$coef[2, 1], 3)
[1] 0.333
> round(summary(lm(Y ~ Z + X))$coef[2, 1], 3)
[1] 0.501
>

<!-- p.253 -->
16.3 Problems of over-adjustment
227
> ## stronger
association
between X and Z
> Z = 2*X + U + rnorm(n)
> round(summary(lm(Y ~ Z))$coef[2, 1], 3)
[1] 0.167
> round(summary(lm(Y ~ Z + X))$coef[2, 1], 3)
[1] 0.501
>
> ## even
stronger
association
between X and Z
> Z = 10*X + U + rnorm(n)
> round(summary(lm(Y ~ Z))$coef[2, 1], 3)
[1] 0.01
> round(summary(lm(Y ~ Z + X))$coef[2, 1], 3)
[1] 0.5
16.3.3
What covariates should we adjust for in observational
studies?
We never know the true underlying data-generating process which can be
quite complicated. However, the following causal diagram helps to clarify many
ideas. It already rules out the possibility of M-bias discussed in Section 16.3.1.
XR
XZ

X


XY

Z
/

Y

XI
The covariates above have different features:
1.
X affects both the treatment and the outcome. Conditioning on X
ensures the unconfoundedness assumption, so we should control for
X.
2.
XR is pure random noise not affecting either the treatment or the
outcome. Including it in the analysis does not bias the estimate but
introduces unnecessary variability in finite samples.

<!-- p.254 -->
22816 Difficulties of Unconfoundedness in Observational Studies for Causal Effects
3.
XZ is an instrumental variable that affects the outcome only
through the treatment. In the diagram above, including it in the
analysis does not bias the estimate but increases the variability of
the estimate. However, with unmeasured confounding, including it
in the analysis amplifies the bias as shown in Section 16.3.1.
4.
XY affects the outcome only but not the treatment. Without con-
ditioning on it, the unconfoundedness assumption still holds. Since
they are predictive of the outcome, including them in analysis often
improves precision.
5.
XI is affected by the treatment and outcome. It is a post-treatment
variable, not a pretreatment covariate. We should not include it if
the goal is to infer the effect of the treatment on the outcome. We
will discuss issues with post-treatment variables in causal inference
in Part VI of this book.
If we believe the above causal diagram, we should adjust for at least X to
remove bias and more ideally, further adjust for XY to reduce variance.
16.4
Homework Problems
16.1
More details for the formula of Z-bias
Verify (16.1).
16.2
Cochran’s formula or the omitted variable bias formula
Sir David Cox calls the following result Cochran’s formula (Cochran, 1938;
Cox, 2007) and econometricians call it the omitted variable bias formula (An-
grist and Pischke, 2008). A special case appeared in Fisher (1925). It is also
a counterpart of the Frisch–Waugh–Lovell theorem in Chapter B.3.
The formula has two versions. All vectors below are column vectors.
1. (Population version) Assume (yi, x1i, x2i)n
i=1 are IID, where yi is a
scalar, xi1 has dimension K, and xi2 has dimension L.
We have the following OLS decompositions of random variables
yi
=
βT
1xi1 + βT
2x2i + εi,
(16.2)
yi
=
γTxi1 + ei,
(16.3)
xi2
=
δTxi1 + vi.
(16.4)
Equation (16.2) is called the long regression, and Equation (16.3) is
called the short regression. In Equation (16.4), δ is a matrix because
