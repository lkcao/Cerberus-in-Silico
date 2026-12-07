# Statistical inference for ERGMs

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 14-18. Cite as [JSSergm/004_statistical_inference_for_ergms.md p.N].

<!-- p.14 -->
14
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
R> model4 <- ergm(faux.mesa.high ~ edges + nodematch("Grade") +
+
gwesp(0.5, fixed = TRUE), verbose = TRUE, seed = 789)
R> summary(model4)
...
Monte Carlo MLE Results:
Estimate Std. Error MCMC s.e. p-value
edges
-6.1369
0.2518
0.038
<1e-04 ***
nodematch.Grade
1.8993
0.4140
0.061
<1e-04 ***
gwesp.fixed.0.5
1.2277
0.1837
0.020
<1e-04 ***
...
To ﬁt model4a, in which verbose = TRUE, we will use verbose = FALSE (the default setting)
because verbose = TRUE generates a lot of output in the case of a curved exponential family
like this one. However, interested readers may wish to see what happens with verbose=TRUE.
R> model4a <- ergm(faux.mesa.high ~ edges + nodematch("Grade") +
+
gwesp(0.5, fixed=FALSE), verbose=FALSE, seed=789)
R> summary(model4a)
...
Monte Carlo MLE Results:
Estimate Std. Error MCMC s.e.
p-value
edges
-6.3478
0.4467
0.076
< 1e-04 ***
nodematch.Grade
2.0886
0.4845
0.145
< 1e-04 ***
gwesp
1.3703
0.3603
0.061 0.000143 ***
gwesp.alpha
0.2257
0.2044
0.057 0.269438
...
Note: If check.degeneracy is set to TRUE (the default if FALSE), the degeneracy diagnos-
tic suggests that both model4 and model4a may be degenerate models. These models are
given here only to illustrate the diﬀerence between fixed = TRUE and fixed = FALSE, not
to suggest that they ﬁt these data well.
5. Statistical inference for ERGMs
5.1. Approximating an MLE
From Equation 1, we obtain the loglikelihood function
ℓ(θ) = θ⊤g(yobs) −log κ(θ, Y),
(9)
where yobs denotes the observed network. It is possible to redeﬁne the g(y) vector by sub-
tracting from it the constant vector g(yobs), thus simplifying expression (9) without changing
the model at all. Indeed, this simpliﬁcation is used by the ergm function. However, we will
use expression (9) throughout this article.

<!-- p.15 -->
Journal of Statistical Software
15
Rather than maximize ℓ(θ) directly, we will consider instead the log-ratio of likelihood values
ℓ(θ) −ℓ(θ0) = (θ −θ0)⊤g(yobs) −log
 κ(θ, Y)
κ(θ0, Y)

,
(10)
where θ0 is an arbitrarily chosen parameter vector. [Note: Previously in this article, we have
tended to use the term “coeﬃcient” in situations in which either “coeﬃcient” or “parameter”
would technically be correct. To be precise, a coeﬃcient in this context is a speciﬁc kind
of parameter, namely, one that is multiplied by a statistic as in this case or in the case
of regression generally. In this section, we may use the terms “parameter” and “coeﬃcient”
interchangeably.]
The approximation of ratios of normalizing constants such as the one in expression (10) is
a diﬃcult but well-studied problem (Meng and Wong 1996; Gelman and Meng 1998). The
main idea we exploit in the ergm function is due to Geyer and Thompson (1992) and may be
described as follows: Starting from Equations 1 and 2, a bit of algebra reveals that
κ(θ, Y)
κ(θ0, Y) = Eθ0 exp
n
(θ −θ0)⊤g(Y)
o
,
where Eθ0 denotes the expectation assuming that Y has distribution given by Pθ0,Y. There-
fore, we may exploit the law of large numbers and approximate the log-ratio by
ℓ(θ) −ℓ(θ0) ≈(θ −θ0)⊤g(yobs) −log
"
1
m
m
X
i=1
exp
n
(θ −θ0)⊤g(Yi)
o#
,
(11)
where Y1, . . . , Ym is a random sample from the distribution deﬁned by Pθ0,Y, simulated using
an MCMC routine as described in Section 6.
The stochastic estimation technique described above requires one to select a parameter value
θ0. While the approximation of Equation 11 may in theory be made arbitrarily precise by
choosing the MCMC sample size m to be large enough, in practice it is extremely diﬃcult to
use this approximation technique unless the value θ0 is chosen carefully—namely, θ0 should
be “close enough” to the true maximum likelihood estimator ˆθ or Equation 11 will fail.
To see why this is so in a simple example, consider model1 from earlier, in which g(y)
is just the number of edges in y and for the samplike dataset we found ˆθ = −0.9072.
Suppose that we wanted to use the approximation (11) for ℓ(θ) −ℓ(θ0), where in this case
we take θ0 = 1 for purposes of illustration.
[Note: both g(y) and θ are scalars in this
example, so we do not use bold type to write them.] Since θ0 = 1 corresponds to a network
in which each of the 18 × 17 = 306 possible edges occurs independently with probability
exp{1}/(1 + exp{1}) = 0.731, we may easily obtain a random sample g(Y1), . . . , g(Ym)
by simulating m draws from a binomial distribution with parameters (306, .731).
In this
simulation, the probability of obtaining a network with g(Y) < g(yobs) = 88 is extremely
small, roughly 2.3 × 10−59. For all practical purposes, such an event will never happen in
a simulation even for very large m.
Yet a simple derivation shows that the right side of
Equation 11 cannot have a maximizer if there is no Yi with g(Yi) < g(yobs), a fact that
also follows from standard exponential-family theory (Barndorﬀ-Nielsen 1978). Therefore, we
conclude that the stochastic algorithm for approximating the MLE will fail if we select θ0 = 1
since g(Yi) < g(yobs) is an extraordinarily rare event in this case. On the other hand, with
θ0 = −1, it is straightforward to obtain an approximate MLE through simulation. These two
cases are illustrated by Figure 2.

<!-- p.16 -->
16
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
−3
−2
−1
0
1
2
3
−600
−200
0
200
400
600
800
η
Equation (11)
Figure 2:
For a simplistic model with g(y) equal to the number of edges, the dotted curves
show ℓ(θ) −ℓ(θ0) for two diﬀerent values of θ0, namely θ0 = 1 (upper curve) and θ0 = −1
(lower curve). The solid curves are the corresponding approximations using Equation 11. The
true MLE, ˆθ = −0.9072, is easily derived in this case. Note that θ0 = −1 appears to give a
good approximation to the loglikelihood near ˆθ, whereas θ0 = 1 gives an approximation that
cannot even be maximized.
5.2. Pseudolikelihood
The default method used by ergm to choose θ0 is pseudolikelihood estimation, originally mo-
tivated by, and developed for, spatial models (Besag 1974). The idea is to use an alternative
local approximation to the likelihood function referred to as the pseudolikelihood. The pseu-
dolikelihood for model (1) is identical to the likelihood for a logistic regression model in which
the (binary) response data consist of the oﬀ-diagonal elements of yobs and the predictor vec-
tors are given by the change statistics δg(yobs)ij of Equation 3. Indeed, this is exactly the
likelihood that is obtained if one starts with Equation 3 and then assumes in addition that
the Yij are mutually independent, so that
Pθ,Y(Yij = 1|Yc
ij = yc
ij) = Pθ,Y(Yij = 1).
The maximum pseudolikelihood estimator (MPLE) for an ERGM, the maximizer of the pseu-
dolikelihood, may thus easily be found (at least in principle) by using logistic regression as a
computational device. As the discussion in Section 4.3 shows, when the ERGM is a dyadic
independence model not containing the mutual or asymmetric terms, the true likelihood and
the pseudolikelihood are the same, which is to say that the true maximum likelihood estimator
may be found via an MPLE computation.
When the ERGM in question is not a dyadic independence model, the statistical properties
of pseudolikelihood estimators for social networks are not well understood.
Recent work

<!-- p.17 -->
Journal of Statistical Software
17
(van Duijn, Gile, and Handcock 2007) recommends strongly against their use as estimators.
Nonetheless, it is sometimes helpful to be able to check the value of an MPLE. The ergm
function may be used to return an MPLE by setting MPLEonly = TRUE. For instance, we may
check that the MLE for the dyadic independence ERGM called model3 ﬁtted earlier coincides
with its MPLE by verifying that the diﬀerence in their coeﬃcient estimates equals the zero
vector:
R> model3a <- ergm(faux.mesa.high ~ edges + nodematch("Grade", diff = TRUE) +
+
nodefactor("Sex"), MPLEonly = TRUE)
R> model3$coef - model3a$coef
edges
nodematch.Grade.7
nodematch.Grade.8
0
0
0
nodematch.Grade.9 nodematch.Grade.10 nodematch.Grade.11
0
0
0
nodematch.Grade.12
nodefactor.Sex.2
0
0
5.3. Proﬁle likelihood computations
It may sometimes be desirable to ﬁx the values of certain parameters in the model at known
constants and then maximize the likelihood as a function of the remaining parameters. The
resulting maximized value of the likelihood is called the proﬁle likelihood and it is a function
of only the parameters that were ﬁxed. In this way, for instance, it is possible to examine a
proﬁle likelihood surface for one of more of the parameters. Note that maximizing the proﬁle
likelihood function for a subset of the parameters yields the overall MLE.
To achieve this type of proﬁling using statnet, use offset in an ergm formula. For example,
suppose we wish to modify model3, seen previously in this section, so that the edges coeﬃcient
is ﬁxed at −6.0 instead of its unconstrained MLE value of −6.248. Then, we would like to
maximize the likelihood (i.e., estimate the other coeﬃcients) subject to this constraint. Even
though model3 is a dyadic independence model, to carry out this constrained maximization
would require a specially modiﬁed logistic regression routine that is part of neither ergm nor
R; therefore, we will force the ergm function to generate an approximate maximum likelihood
estimate using an MCMC algorithm, as follows.
The idea is to start with the maximum
likelihood found earlier (model3$coef), modify only the “edges” coeﬃcient, and then hold
that coeﬃcient constant at -6.0:
R> theta0 <- model3$coef
R> theta0[1] <- -6.0
R> model3b <- ergm(faux.mesa.high ~ offset(edges) +
+
nodematch("Grade", diff = TRUE) + nodefactor("Sex"),
+
theta0 = theta0, control = control.ergm(force.mcmc = TRUE),
+
seed = 456, verbose = TRUE)
R> model3b$coef
edges
nodematch.Grade.7
nodematch.Grade.8
-6.0000000
3.0389517
3.2183996

<!-- p.18 -->
18
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
nodematch.Grade.9 nodematch.Grade.10 nodematch.Grade.11
2.6489700
2.8761216
3.5878954
nodematch.Grade.12
nodefactor.Sex.M
3.8633896
-0.2854673
Note that we had to explicitly state a starting θ0 value, theta0, for the entire parameter vector
(not merely the edges term). Also, the force.mcmc = TRUE option to the control.ergm
function is used to force ergm to use a stochastic approximation algorithm to ﬁnd the MLE,
even in the case of a dyadic independence model.
6. Simulating random networks from an ERGM
The form of model (1) allows networks to be generated from it using Markov Chain Monte
Carlo (MCMC) algorithms. MCMC algorithms have been much studied and are a natural way
to simulate social networks (Gilks, Richardson, and Spiegelhalter 1996; Newman and Barkema
1999). The goal is to construct a Markov Chain on Y with Pθ0,Y(Y = y) as the equilibrium
distribution. This is operationalized by starting from a network in Y and then making a
large number of appropriately sampled Markov transitions until approximate convergence
to Pθ0,Y(Y = y) is reached. Subsequent transitions are sampled and form a (sequentially
dependent) sample from the desired model. For details on the general MCMC approach, see
the extensive literature cited in the above books.
Many chains of networks are possible for a given ERGM, with vastly diﬀerent mixing prop-
erties. However, convergence is ensured under fairly mild conditions (irreducibility and ape-
riodicity) on the Markov Chain in the limit as the number of transitions approaches inﬁnity.
For the social network representation (1), this process has been studied by Crouch, Wasser-
man, and Trachtenberg (1998), Corander, Dahmstr¨om, and Dahmstr¨om (1998), and Snijders
(2002).
6.1. Diﬀerent types of Markov chains
A full-conditional MCMC method has a simple form: At each iteration, for some choice of
(i, j), Yij is set to zero or one according to the conditional probabilities Pθ0,Y(Yij = 1|Yc
ij =
yc
ij) and Pθ0,Y(Yij = 0|Yc
ij = yc
ij) implied by Equation 3. This so-called “Gibbs sampling”
or “heat bath” algorithm chooses the pairs (i, j) uniformly at random, sequentially, or using
some mixture of the two. Each update requires the change statistics δg(y)ij of Equation 3
to be determined. The speed of the calculation of δg(y)ij (or δg(y, X)ij if covariates are
involved) is an important factor in the computational quality of the algorithm (i.e., speed of
convergence to equilibrium).
As an alternative to Gibbs sampling, Metropolis algorithms propose transitions from ycurrent
to yproposed, where at each step of the chain, the algorithm makes a random choice of whether
to remain at ycurrent for an additional step or change to yproposed, the latter choice occurring
with probability
min

1, Pθ0,Y(Y = yproposed)
Pθ0,Y(Y = ycurrent)

.
(12)
Still more general, Metropolis-Hastings algorithms choose yproposed from an auxiliary distribu-
tion dependent on ycurrent and are aimed at either focusing the transitions or spreading them
