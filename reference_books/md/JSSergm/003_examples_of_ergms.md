# Examples of ERGMs

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 6-14. Cite as [JSSergm/003_examples_of_ergms.md p.N].

<!-- p.6 -->
6
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
The speciﬁc statistics that may be included in the g(y) vector in the ergm package are listed
and described in Morris, Handcock, and Hunter (2008). In the next section, we illustrate
the use of only a small fraction of the available terms on the samplike and faux.mesa.high
datasets. It is important to remember that because samplike is directed and faux.mesa.high
is undirected, there are certain types of model terms that may not be used with one or the other
of these datasets. A summary of these restrictions may be found in the table in Appendix A
of Morris et al. (2008).
4. Examples of ERGMs
Here, we oﬀer a brief glimpse at some important categories of ERGMs. We also give numerous
references for readers interested in delving more deeply into the intricacies of building ERGMs,
which is a subject that we cannot adequately cover given the limited space available and the
limited scope of this article.
4.1. Bernoulli and Erd˝os-R´enyi models
In the remainder of this article, we take
Ω= {θ ∈Rq : κ(θ, Y) < ∞}
to be the parameter space.
The dimension q of Ωis at most N −1 (for the “saturated”
model), although it is typically much smaller than this. For example, if the dyads Yij = Yji
of an undirected network are mutually independent and Y consists of the set of all possible
undirected networks, the model can be written
log [Pθ,Y(Y = y)] =
X X
i<j
θijyij −log κ(θ, Y),
y ∈Y,
(4)
where θij = logit [Pθ,Y(Yij = 1)] is the log-odds of a tie in the (i, j) dyad and
log κ(θ, Y) =
X X
i<j
log[1 + exp{θij}].
[Recall that the logit, or log-odds, function is deﬁned by logit p = log p −log(1 −p).] Thus,
for model (4), q = n(n −1)/2 and the elements of the vector g(y) are just yij. This model is
often called a Bernoulli network. The special case where the dyads have a common probability
implies that q = 1, g(y) = P P
i<j yij is the number of partnerships in the network, and the
single coeﬃcient θ can be interpreted as the common log-odds of partnership formation within
any dyad. The mathematical properties of this homogeneous Bernoulli network model, also
known as the Erd˝os-R´enyi model, have been extensively studied—see Albert and Barab´asi
(2002) and the many references therein—but the simplicity and homogeneity that make it
tractable also make it less useful as a realistic model for social phenomena.
Consider the samplike dataset, which is contained in the ergm package and which may be
accessed, once ergm is loaded, by typing
R> data("sampson")

<!-- p.7 -->
Journal of Statistical Software
7
Some information about the dataset may be obtained by typing help("sampson") or
help("samplike"). To obtain summary statistical information, we may type either samplike
or summary(samplike):
R> samplike
Network attributes:
vertices = 18
directed = TRUE
hyper = FALSE
loops = FALSE
multiple = FALSE
total edges= 88
...
A directed network with eighteen vertices (nodes) could have up to 18 × 17 = 306 edges.
Since this network has 88, we should expect the maximum likelihood estimator for θ in an
Erd˝os-R´enyi model to equal logit (88/306) = −.90716. To verify this fact using the ergm
package, we may use the following commands:
R> model1 <- ergm(samplike ~ edges)
R> model1$coef
edges
-0.9071582
Note that the ergm command requires the formula format in R, much like other regression-
like functions such as lm for linear regression or glm for generalized linear models. For ergm,
the formula should be of the form
network object ~ <model term 1> + <model term 2> + ...
where the model terms determine the elements of the g(y) vector. The ergm function allows
many possible model terms other than edges; a complete catalog is given in Morris et al.
(2008).
4.2. The p1 model
Holland and Leinhardt (1981) appear to be the ﬁrst to propose log-linear models for social
networks. Suppose that we take Y to be the set of all directed graphs, with independent
dyads [i.e., the pairs (Yij, Yji) are independent for diﬀerent choices of {i, j}] and the following
model for tie probabilities:
Pθ,Y(Yij = x, Yji = y) =



mij
if x = y = 1
aij
if x = 1, y = 0
nij
if x = y = 0.

<!-- p.8 -->
8
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
In this speciﬁcation, each dyad has its own probability distribution. This model can represent
arbitrary nodal indegree and outdegree marginal distributions and strength of reciprocity (or
mutuality) within dyads. It can be written in log-linear form as
log [Pθ,Y(Y = y)] =
X X
i<j
ρijyijyji +
X X
i̸=j
φijyij −log κ(ρ, φ, Y),
y ∈Y,
(5)
which is a special case of Equation 1 with q = 3n(n −1)/2. Holland and Leinhardt (1981)
refer to this as the p1 model, though they point out that it has too many coeﬃcients to be
useful statistically and instead consider a simpliﬁed version of model (5) in which all of the
ρij are equal (to ρ) and φij = θ + αi + βj. In this model, ρ may be considered the mutuality
eﬀect; αi and βj are the sender and receiver eﬀects, respectively, of the ith and jth nodes;
and θ is the overall edge eﬀect, analogous to the intercept in a linear regression. We may
ﬁt this model using maximum likelihood estimation as follows (because ergm uses a complex
algorithm to ﬁt this model, as described in Section 5.1, the ergm command may take a few
minutes):
R> model2 <- ergm(samplike ~ edges + sender + receiver + mutual,
+
seed = 2345, verbose = TRUE)
R> summary(model2)
==========================
Summary of model fit
==========================
Formula:
samplike ~ edges + sender + receiver + mutual
Newton-Raphson iterations:
88
MCMC sample of size 10000
Monte Carlo MLE Results:
Estimate Std. Error MCMC s.e.
p-value
edges
-2.54244
0.14724
0.011
< 1e-04 ***
sender2
-0.85810
0.72326
0.032 0.236495
sender3
-0.29592
0.72313
0.017 0.682705
...
<output edited for length>
receiver17 -1.45863
0.34780
0.005
< 1e-04 ***
receiver18 -1.17712
0.32407
0.005 0.000336 ***
mutual
3.71983
0.12621
0.002
< 1e-04 ***
---
Signif. codes:
0 `***' 0.001 `**' 0.01 `*' 0.05 `.' 0.1 ` ' 1
Null
Deviance: 424.21
on 306
degrees of freedom
Residual Deviance: 224.11
on 270
degrees of freedom
Deviance: 200.09
on
36
degrees of freedom
AIC: 296.11
BIC: 430.16

<!-- p.9 -->
Journal of Statistical Software
9
The seed argument is used here and elsewhere in the article to make the output exactly
reproducible, since the ﬁtting algorithm is random; however, we have noticed that there exist
some diﬀerences among the output produced by some platforms for some of the examples
nonetheless. We obtained these results using R version 2.6.2 on a Windows machine using
ergm version 2.1 and network version 1.3. The verbose = TRUE argument results in a lot
of output as the algorithm proceeds. The control = control.ergm(check.degeneracy =
TRUE) option would have invoked a check for degeneracy that takes quite a bit of time for
this particular model due to the fact that it contains 36 parameters. Model degeneracy is
discussed brieﬂy by Handcock et al. (2008) in this volume, and in more detail by Handcock
(2003b,a).
Note that summary(model1) produced a lot of information besides the coeﬃcient estimates.
The standard errors and loglikelihood values on which the deviance, AIC and BIC values
are based use stochastic approximations discussed in Hunter and Handcock (2006). Also note
that there are only 17 sender eﬀects (sender2 through sender18) and 17 receiver eﬀects, even
though there are 18 nodes. This is because inclusion of all 18 eﬀects would result in a linear
dependency among the statistics of g(y), which should be avoided here, as in all statistical
models.
The estimates above are approximate maximum likelihood estimates obtained using a stochas-
tic algorithm based on Markov Chain Monte Carlo (MCMC); hence, the results will not be
exactly the same for all runs. However, if exact reproducibility of coeﬃcient estimates is
important, it is possible to seed the random number generator manually using the seed argu-
ment to the ergm function; type ?ergm for more details. In this particular case, the formula in
Equation 1 simpliﬁes considerably and it is possible using numerical methods to ﬁnd the exact
maximum likelihood estimator, i.e., without resorting to a stochastic MCMC-based algorithm.
Holland and Leinhardt (1981) do this, but unfortunately it is not possible to compare their
results directly with ours because they use a slightly diﬀerent dataset.
These early simple ERGMs, which have no exogeneous covariates and assume independence
across dyads, have been substantially extended and generalized in subsequent social network
literature. Based on developments in spatial statistics (Besag 1974), Frank and Strauss (1986)
introduce forms of dependence with Markov structure. Wasserman and Pattison (1996) incor-
porate exogeneous and endogenous nodal attributes (Pattison and Wasserman 1999) and make
a distinction between explanatory and response variables (Robins, Pattison, and Wasserman
1999), resulting in social inﬂuence (Robins, Pattison, and Elliott 2001b) and social selection
(Robins, Elliott, and Pattison 2001a) models. These generalizations essentially allow anal-
ysis of networks with “colors” on the nodes, where “color” is used to indicate the attribute
values conceptually as Figure 1 does literally. Recent developments include new forms of de-
pendency structures, to take into account more general neighborhood eﬀects. These models
relax the one-step Markovian dependence assumptions, allowing investigation of longer range
conﬁgurations, such as longer paths in the network or larger cycles (Pattison and Robins
2002). Models for bipartite (Faust and Skvoretz 1999) and tripartite (Mische and Robins
2000) network structures have also been developed.
4.3. Exogenous covariates and dyadic independence
Attribute information is easily incorporated into an ERGM (Fienberg and Wasserman 1981).
Suppose we wish to examine the impact of p exogenous attributes represented by an n ×

<!-- p.10 -->
10
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
n × p array, X, whose ijkth element is the value of the kth attribute for the potential edge
represented by the Bernoulli random variable Yij.
Note that this construction allows the
attributes to be functions of nodal covariates.
For instance, Xijk might be the absolute
diﬀerence in ages between nodes i and j, say, |agei −agej|. As a practical matter, note in this
example that it is not actually necessary to store the entire X array; it is much simpler to
store only the vector giving the age of each node along with a rule for how to calculate Xijk
when needed.
To modify the ERGM of Equation 1 to allow X to inﬂuence the probability distribution of Y,
we replace g(y) by g(y, X), indicating that the statistics depend on the attribute information
in addition to the relationship information. As an example, suppose that g(y, X) includes the
following terms (where the equivalent ergm-package codings are given in square brackets):
 # of edges in y [ergm code: edges]
 # of edges between students of the same grade, counted separately for each possible
grade [nodematch("Grade", diff = TRUE)]
 # of edges involving males, with male-male edges counted twice [nodefactor("Sex")]
We might say that this model contains terms for the overall number of edges, a diﬀerential
homophily eﬀect for grade, and a main eﬀect for sex.
We may ﬁt this model using the
faux.mesa.high dataset as follows:
R> data("faux.mesa.high")
R> model3 <- ergm(faux.mesa.high ~ edges + nodematch("Grade", diff = TRUE) +
+
nodefactor("Sex"))
R> summary(model3)
...
estimate s.e.
p-value
MCMC s.e.
edges
-5.6784
0.1820
< 1e-04
NA
nodematch.Grade.7
2.7869
0.1981
< 1e-04
NA
nodematch.Grade.8
2.9969
0.2395
< 1e-04
NA
nodematch.Grade.9
2.4074
0.2643
< 1e-04
NA
nodematch.Grade.10
2.6208
0.3744
< 1e-04
NA
nodematch.Grade.11
3.3627
0.2971
< 1e-04
NA
nodematch.Grade.12
3.6628
0.4578
< 1e-04
NA
nodefactor.Sex.M
-0.3743
0.1047
0.000351 NA
...
We see that in each grade, students are more likely to make friends with those in their own
grade than those in other grades. Furthermore, girls are more likely than boys to make friends
in this network. These coeﬃcients may be interpreted as described in Section 3.2, and these
interpretations will be familiar to practitioners of logistic regression. For instance, we can say
that if all other covariate values are the same, then an individual female’s odds of forming
a tie with a particular student are exp{0.3743} = 1.454 times those of an individual male,
conditional on the rest of the network. See Goodreau et al. (2008a) for further interpretation
of output such as this.

<!-- p.11 -->
Journal of Statistical Software
11
The output above is not based on a stochastic MCMC algorithm, so the code should always
produce exactly the same values. This is not true of the stochastically obtained summary of
model2 in Section 4.2. Before explaining the diﬀerence, we emphasize that a dyad in a network
is the random variable representing the state of the relationship(s) between two given nodes.
In other words, a dyad in an undirected network is simply a single Yij, whereas a dyad in a
directed network is a pair (Yij, Yji). We now articulate the idea of dyadic independence via a
couple of deﬁnitions. To understand Deﬁnition 1, it may be helpful to review the deﬁnition
of the change statistic vector δg(y, X)ij in Section 3.2.
Deﬁnition 1 A dyadic independence term is a term in an ERGM for which the corresponding
network change statistic(s) in the δg(y, X)ij vector—or δg(y)ij if there are no covariates—
may always be calculated, regardless of the values of i and j, without knowing anything about
y except possibly (in the case of a directed network) the value of yji.
The table in Appendix A of Morris et al. (2008) indicates which of the terms currently available
in statnet are dyadic independence terms. Examples include each of the terms used in model2
and model3: edges, receiver, sender, mutual, nodematch. and nodecov.
Deﬁnition 2 A dyadic independence ERGM is an ERGM all of whose terms are dyadic in-
dependence terms.
In the case of dyadic independence models for undirected networks, the conditional probabil-
ity Pθ,Y(Yij = 1|Yc
ij = yc
ij) in Equation 3 may be replaced by the unconditional, or marginal,
probability Pθ,Y(Yij = 1). This results in an enormous simpliﬁcation of the likelihood func-
tion, as described in Section 5.2, allowing the exact calculation of the maximum likelihood
estimator. The output from ﬁtting model3 is a case in point.
The situation is almost this simple for dyadic independence ERGMs for directed networks.
However, a dyad in a directed network consists of two edges, so even in a dyadic independence
model, it is possible that Pθ,Y(Yij = 1) depends on Yji. This is exactly the situation of the
p1 model of Section 4.2, which is why ergm employs a stochastic MCMC algorithm in the
model2 example. Currently, there are only two terms in statnet—mutual and asymmetric—
that require a dyadic independence model to use MCMC. See Morris et al. (2008) or type
?ergm.terms for full descriptions of these terms.
Any dyadic independence ERGM for a
directed network not containing either of these two terms exploits the same exact maximum
likelihood calculation used for model3 above.
To conclude this section, we draw an important distinction between dyadic independence and
linear independence. It is always important to ensure that there are no linear dependencies
among the terms in an ERGM, and linear dependencies can arise with either dyadic indepen-
dence or dyadic dependence terms. For instance, it was to avoid linear dependence that the
sender1 and receiver1 statistics are eliminated from model2 of Section 4.2, even though
both sender and receiver are dyadic dependence terms, whether or not we include sender1
and receiver1 statistics in g(y). Many other statnet terms eliminate (or can be made to
eliminate) certain statistics in order to avoid linear dependencies; for examples, see all terms
that use the base argument in the summary table of Appendix A in Morris et al. (2008).

<!-- p.12 -->
12
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
4.4. Dyadic dependence models
One commonly used class of dyadic dependence models—i.e., models that do not satisfy Def-
inition 2—exhibit Markov dependence in the sense deﬁned by Frank and Strauss (1986). For
these models, dyads that do not share a node are conditionally independent, an idea analogous
to the nearest neighbor concept in spatial statistics. Sometimes, a homogeneity condition is
also added so that all isomorphic networks have the same probability under the model. Frank
and Strauss (1986) show that homogeneous Markov network models are exactly those having
the triangle parameterization, in which θ ∈Ω= Rn and
g(y) = [S1(y), . . . , Sn−1(y), T1(y)] ,
where
Sk(y) = 1
k!
X
· · ·
X
i0,...,ik
yi0i1 · · · yi0ik,
k = 1, . . . , n −1;
and
T1(y) = 1
6
n
X
i=1
n
X
j=1
n
X
k=1
yijyjkyki.
In this parameterization, Sk(y) counts the so-called k-stars for 1 ≤k ≤n −1 and T1(y) is
a count of triangles (or cyclic triads in the directed case). An equivalent form is the degree
distribution parameterization, in which
g(y) = [D1(y), . . . , Dn−1(y), T1(y)] ,
(6)
where Dk(y) equals the number of individuals with exactly k relationships, 1 ≤k ≤n −1.
The degree distribution parameterization has the advantage that the degree statistics are
directly interpretable in terms of concurrency of partnerships; i.e., Dm(y) for m > 0 counts
the number of individuals with m concurrent partners.
In practice, these models have often been simpliﬁed further, reducing the terms to edges,
two-stars and triangles, and assuming isomorphic homogeneity. Unfortunately, we now know
that such simple Markov models rarely produce reasonable networks. The reason has to do
with the problem of degeneracy (Handcock 2003a,b), which is discussed in the context of the
ergm package by Handcock et al. (2008). For a lengthy case study of degeneracy in a model
that contains the triangle term, see Section 5 of Goodreau et al. (2008a). The shortcomings
of the simpliﬁed Markov model may be addressed by allowing for some heterogeneity via the
inclusion of covariate-dependent model terms as described in Subsection 4.3, and by the use
of triad-based curved exponential family terms in place of the triangle count as described
below.
4.5. Curved exponential-family models
This section details some of the technical considerations underlying a recently-developed class
of network statistics that has been shown to work well in many social network contexts
(Snijders, Pattison, Robins, and Handcock 2006; Robins, Snijders, Wang, Handcock, and
Pattison 2007b; Goodreau, Kitts, and Morris 2008b). As an example of this type of statistic,
consider the quantity
u(y; φs) = eφs
n−1
X
i=1

1 −

1 −e−φsi
Di(y).
(7)

<!-- p.13 -->
Journal of Statistical Software
13
Evidently, u(y; φs) is a scalar for a ﬁxed network y and parameter φs, obtained by a linear
combination of the degree statistics Di(y) that depends on the tuning parameter φs (Hunter
2007). Because of the geometric series used in the linear weights, u(y; φs) is referred to as
the geometrically weighted degree (GWD) statistic.
If the edges term is also included in
g(y), then u(y; φs) may be shown to be equivalent in a certain sense to the alternating k-star
statistic of Snijders et al. (2006).
The ergm package has the capability of ﬁtting models that include the GWD statistic, via
the gwdegree term and several other related terms. In addition, two other geometrically
weighted statistics, the geometrically weighted edgewise shared partner (GWESP) and the
geometrically weighted dyadwise shared partner (GWDSP) statistics, are also supported by
ergm. The ﬁrst of these, GWESP, is equal to
v(y; φt) = eφt
n−2
X
i=1

1 −

1 −e−φti
EPi(y),
(8)
where EPi(y) is the number of edges in y between two nodes that share exactly i neighbors in
common, i.e., the number of edges that serve as the common base for exactly i distinct triangles
(Hunter 2007). The GWDSP statistic is similar, except EPi(y) is replaced by DPi(y), which
is the number of pairs (i, j) such that i and j share exactly i neighbors in common, whether
or not yij = 1.
From a modeling perspective, these geometrically weighted terms are useful because they are
not merely counts of local network conﬁgurations, like the degree of k-star statistics; instead,
they are particular linear combinations of an entire distribution of degree or shared partner
statistics. These terms appear very eﬀective at overcoming the problems of degeneracy pointed
out for the Markov network models mentioned in Section 4.4. A full discussion of the merits of
these terms is beyond the scope of this article. For information on their purpose, see Snijders
et al. (2006) and Robins et al. (2007b); for case studies that use them, see Goodreau (2007),
Hunter et al. (2008), and Goodreau et al. (2008b); and for a tutorial introduction to their use,
see Section 6 of Goodreau et al. (2008a). Here, we focus solely on the technical diﬃculties
accompanying their use in ERGMs.
If φs in Equation 7 and φt in Equation 8 are ﬁxed and known, then u(y; φs) and v(y; φt)
present no special diﬃculties; one or both may easily be included as components of g(y).
However, if φs or φt is an unknown parameter to be estimated via maximum likelihood, then
the terms introduce some formidable technical and computational challenges. In this case,
the model resulting from including u(y; φs) or v(y; φt) in g(y) is not of the standard ERGM
form (1). However, it may be shown (Hunter and Handcock 2006) that this model is in fact
an example of a curved exponential-family model in the sense of Efron (1975, 1978).
As an example, we ﬁt two diﬀerent models to the faux.mesa.high dataset, each involving
the edges term, a uniform homophily eﬀect of grade (i.e., an eﬀect of two students being in
the same grade), and a GWESP term. In model4, the φt parameter of Equation 8 is assumed
to be ﬁxed at a value of 0.5; this model is therefore a true ERGM of the form (1). The
second model, model4a, is a curved exponential family model in which the φt parameter is
to be estimated (the value 0.5 is used only as an initial value in the numerical estimation
procedure). Note the diﬀerence in output for the two models, the key being that one holds
the φt parameter ﬁxed at 0.5 and the other estimates it along with the other coeﬃcients. The
second model, model4a, may take a few minutes to run.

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
