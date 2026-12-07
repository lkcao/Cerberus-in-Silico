# Simulating random networks from an ERGM

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 18-21. Cite as [JSSergm/005_simulating_random_networks_from_an_ergm.md p.N].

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

<!-- p.19 -->
Journal of Statistical Software
19
more broadly throughout Y. Thus, if q(y1, y2) denotes the probability that Yproposed = y1
given that Ycurrent = y2 under this auxiliary distribution, then the probability (12) is replaced
by
min

1, Pθ0,Y(Y = yproposed)
Pθ0,Y(Y = ycurrent)
q(ycurrent, yproposed)
q(yproposed, ycurrent)

.
(13)
Thus, the Metropolis algorithm of Equation 12 may be viewed as a special case in which the
auxiliary distribution is symmetric in the sense that q(y1, y2) = q(y2, y1).
What makes Metropolis and Metropolis-Hastings algorithms (which include Gibbs sampling
as a special case) so appealing is that the normalizing constants (2) disappear from the ratio
of ERGM probabilities seen in Expressions (12) and (13); indeed, this ratio is simply
Pθ0,Y(Y = yproposed)
Pθ0,Y(Y = ycurrent) = exp {θ0 [g(yproposed) −g(ycurrent)]} .
(14)
In fact, if yproposed diﬀers from ycurrent by exactly a single edge toggle, replacing yij by
1 −yij, then g(yproposed) −g(ycurrent) is just ±δg(y)ij. On the other hand, if yproposed diﬀers
substantially from ycurrent for a particular type of Metropolis-Hastings proposal, then the
ratio of Equation 14 can be calculated by considering a sequence of networks, each with one
dyad diﬀerent from the last, starting from the current network and ending at the proposed
network. At each step, the ratio is a simple function of the change statistic vector.
6.2. Modifying the Metropolis-Hastings algorithm
Metropolis-Hastings algorithms can converge more eﬃciently than Gibbs sampling to the
target distribution when the proposal density q(·, ·) is well-chosen. The behavior of MCMC
algorithms is also very dependent on the choice of statistics g(y). Snijders (2002) reports
on some odd convergence properties of the MCMC algorithms described here for particular
choices of an ERGM and a parameter vector. In some cases, the sequences of realizations
transition quickly between very diﬀerent networks after periods of minor variation that can
be extremely long. Other studies using MCMC algorithms to simulate social network models
have reported diﬃculties in obtaining convergence to realistic distributions (Crouch et al.
1998; Corander et al. 1998). A typical occurrence in such cases is for the algorithm to produce
networks that are complete, empty, or otherwise extreme in some way. Such behavior is a
byproduct of the models themselves, rather than the MCMC algorithms used to simulate
from them (Handcock 2003a,b).
Corander et al. (1998) considered algorithms that hold the number of edges in the network
ﬁxed, which avoids the problem of full or empty graphs. However, in most circumstances
the density of the network is a product of the social process that produced it and cannot be
assumed to be known in advance. Nonetheless, the ergm package supports many diﬀerent
Metropolis-Hastings constraints that hold various network statistics, such as the overall den-
sity, the degree distribution, or the degree of each node, constant. These constraints amount
to restricting the class Y of networks that are considered to be possible under model (1).
The possible constraints available in the ergm package, along with a couple examples of their
use, are described in Section 3 of Morris et al. (2008). Possible modiﬁcations to the q(y1, y2)
proposal distribution are discussed in Section 4 of Morris et al. (2008).

<!-- p.20 -->
20
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
6.3. Example: Simulating a network using MCMC
Recall that model2 of Section 4.2, based on a simpliﬁed version of Equation 5, stipulates that
for an 18-node directed network Y,
P(Y = y) ∝exp{−2.51 × edges(y) + · · · + 3.68 × mutual edges(y)}.
Suppose we wish to use an MCMC idea such as the one described above to simulate a random
network according to this model. Here are two equivalent ways to do this using the simulate
command:
R> net1 <- simulate(model2, verbose = TRUE, seed = 678)
R> net1 <- simulate(samplike ~ edges + sender + receiver + mutual,
+
theta0 = model2$coef, verbose = TRUE, seed = 678)
Note that the second of these commands, using a formula along with the theta0 argument,
gives quite a bit of ﬂexibility. For instance, one might wish to ﬁt model2 and then examine
the eﬀects of small changes to one of the parameters in the ﬁtted model. To do this, one
could make a copy of these ﬁtted coeﬃcients — say, by typing the command mycopy <-
model2$coef — then make the small changes to this copy and use the altered copy as the
parameter values by substituting theta0 = mycopy into the above expression.
After simulating net1, we may plot it using a command similar to the one used to produce
Figure 1, but with net1 in place of samplike; see Appendix A for details. The result of one
such experiment is depicted in Figure 3.
Note in particular that the clustering of nodes by (colored) group is no longer evident. This
is due to the fact that the ERGM used to generate this simulated network has no terms
that represent the eﬀects of the nodal “group” covariate. Since group membership was an
endogenous property of the original network, rather than an exogenously deﬁned measure,
the inclusion of such terms would raise some interesting theoretical issues that lie outside the
scope of this paper. While we cannot use this model to try to reproduce the group membership
of speciﬁc nodes, we can use it to try to reproduce a network that is isomorphic with respect
to the aggregate pattern of clustering. This structural isomorphism is closely related to the
concept of “regular equivalence” in the social network literature (Borgatti and Everett 1992).
For a quantitative comparison of the structural similarities in the randomly generated network
and the original samplike dataset, we may use the summary.formula capability of ergm,
which provides summary statistics for a network. For example:
R> rbind(summary(samplike ~ edges + mutual + idegree(0:3) + triangle),
+
summary(net1 ~ edges + mutual + idegree(0:3) + triangle))
edges mutual idegree0 idegree1 idegree2 idegree3 triangle
[1,]
88
28
0
0
3
5
193
[2,]
63
20
1
3
2
5
73
The idegree term above refers to in-degree, and in an ergm formula, idegree(0:3) adds
four statistics to the g(y) vector: The number of nodes with 0, 1, 2, and 3 in-edges in y,
respectively. Morris et al. (2008) give a list of the various graph statistics that may be used in

<!-- p.21 -->
Journal of Statistical Software
21
Figure 3: A randomly generated network according to the ERGM with mutuality and edges
terms, ﬁtted to the samplike dataset.
an ergm or summary statement. Furthermore, both Goodreau et al. (2008a) and Morris et al.
(2008) contain additional examples of the simulate function applied to networks.
7. Goodness of ﬁt
Recent work on the quality of certain ERGMs, in particular work on degeneracy in ERGMs
(Handcock 2003a,b) underscores the following fact: A maximum likelihood estimator ˆθ, while
providing in some sense the best possible model from the particular class of models deﬁned
by Equation 1 for a particular choice of g(y), does not necessarily result in a particularly
good model in a practical sense. It is possible that the model class itself is simply incapable
of producing a probability distribution on Y such that there is a reasonable probability of
obtaining networks that resemble the data yobs.
Yet we must specify what is meant by
“resemble” in this context.
One way in which one network may “resemble” another, particularly in the context of an
ERGM with a particular vector g(y), is that their g(y) vectors may be close together. We
know from the theory of exponential family models (Brown 1986) that a particular ERGM
(1), with θ set equal to the maximum likelihood estimator ˆθ, has the property that
Eˆθg(Y) = g(yobs),
(15)
so that at least we may be assured that the probability mass of the ERGM is centered at
