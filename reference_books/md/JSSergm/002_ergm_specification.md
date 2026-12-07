# ERGM specification

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 4-6. Cite as [JSSergm/002_ergm_specification.md p.N].

<!-- p.4 -->
4
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
by Sampson (1968) after analyzing the trends in the pattern of ties over time, are indicated by
the three diﬀerent shapes and colors of nodes. Note that the deﬁnition of group membership
in this case is endogenous: membership is not a measured attribute of the node, like age,
that is independent of the relational structure, but instead a latent cluster deﬁned by the
structure of relations. The default behavior of the plotting function for a directed network
like samplike is to place arrows at one end of each line segment, indicating the direction of
each edge.
In the faux.mesa.high dataset of Figure 1(b), each node represents a student in grades seven
through twelve at a hypothetical yet realistic school (or middle school-high school pair) in
the United States, and each edge indicates a mutual friendship in which each node named
the other as one of his or her top ﬁve male or top ﬁve female friends; see the appendix in
Goodreau et al. (2008a) for the origin of this data set. Boys are depicted by square nodes and
girls by many-sided polygons that appear circular; the label for each node indicates the grade
in school (seventh through twelfth). In contrast to the samplike network, the nodal attributes
in this case, grade and sex, are exogeneous. This diﬀerence means they can serve as predictors
in a generative model for the friendships. Since the edges indicate mutual friendships, this is
an undirected network.
In both ﬁgures 1(a) and 1(b), it is evident that the colors used for displaying the nodes
are related to the clustering of the nodes. However, the plotting function does not consider
these colors in any way when positioning the nodes; it only considers the pattern of edges
and non-edges that exist in the network. Since the colors in the samplike are derived from
the pattern of edges, the clustering by color is tautological. The fact that the nodes from
faux.mesa.high cluster by grades, however, is diﬀerent. In this case the clustering reveals
a qualitative fact about this network, and the ergm package allows us to analyze properties
like this quantitatively. The exact R code used to produce both of these plots is given in
Appendix A—note that, because the algorithm used for the plots has a random element, this
code will not produce exactly the same layouts as in Figure 1.
3. ERGM speciﬁcation
Let the random matrix Y represent the adjacency matrix of an unvalued (binary) network
and let Y denote the support of Y. Then we may think of Y as the set of all obtainable
networks. Typically, as in this article, one ﬁxes the number n of individuals, so that Y is
a subset of all n × n matrices whose entries are all zero or one and whose diagonal entries
are all zero—since the (i, j) entry indicates an edge from i to j, forcing the diagonal to be
zero means that self-partnerships are disallowed. In the undirected case, Y contains only
symmetric matrices.
3.1. The model
The distribution of Y can be parameterized in the form
Pθ,Y(Y = y) = exp{θ⊤g(y)}
κ(θ, Y)
,
y ∈Y,
(1)
where θ ∈Ω⊂Rq is the vector of model coeﬃcients and g(y) is a q-vector of statistics
based on the adjacency matrix y (Frank and Strauss 1986; Wasserman and Pattison 1996).

<!-- p.5 -->
Journal of Statistical Software
5
Model (1) may be expanded by replacing g(y) with g(y, X) to allow for additional covariate
information X about the network, as described in Section 4.3. The denominator,
κ(θ, Y) =
X
z∈Y
exp{θTg(z)},
(2)
is the normalizing factor that ensures that Equation 1 is a legitimate probability distribution.
Speciﬁcation of Y, including the number of nodes, n, is an important yet often overlooked
aspect of model (1). If, for instance, an edge denotes a heterosexual sexual relationship, then
each element of Y should contain certain structural zeros, namely, all Yij for which both i and j
represent nodes of the same sex. At its largest, for a ﬁxed n, Y may contain up to N = 2n(n−1)
networks, a very large number even for moderate-sized n, which makes calculation of κ(θ, Y)
the primary barrier to inference using this model.
3.2. Change statistics
An alternative speciﬁcation of the model (1) clariﬁes the interpretation of the θ coeﬃcients.
To articulate this alternative, we ﬁrst introduce the notion of a vector of change statistics.
Such a vector is a function of three things: A particular choice g(·) of statistics deﬁned on a
network, a particular network y, and a particular pair of diﬀerent nodes (i, j) that is either
ordered or unordered, respectively, according to whether y is directed or undirected. We
deﬁne the vector of change statistics as
δg(y)ij = g(y+
ij) −g(y−
ij),
where y+
ij and y−
ij represent the networks realized by ﬁxing yij = 1 or yij = 0, respectively,
while keeping all the rest of the network exactly as in y itself. In other words, δg(y)ij is the
change in the value of the network statistic g(y) that would occur if yij were changed from 0
to 1 while leaving all of the rest of y ﬁxed.
In terms of the change statistic vector, model (1) may be shown to imply the following
distribution of the Bernoulli variable Yij, conditional on the rest of the network:
logit

Pθ,Y(Yij = 1|Yc
ij = yc
ij)

= θ⊤δg(y)ij,
(3)
where the logit function is deﬁned by logit(p) = log[p/(1 −p)] and Yc
ij represents the rest of
the network other than the single variable Yij. When the network statistics involve covariates
X in addition to y, as we will describe in Section 4.3, we may add X to the notation and
write δg(y, X)ij.
Equation 3 reveals two facts: First, the probability on the left hand side depends on yc
ij only
through the change statistics δg(y)ij, not on g(y+
ij) or g(y−
ij) themselves. In many cases, it is
much easier to calculate δg(y)ij than it is to calculate g(y+
ij) or g(y−
ij), and this fact can lead
to eﬃcient computational algorithms. As an example of this phenomenon, the Erd˝os-R´enyi
model of Section 4.1 implies that δg(y)ij = 1 for all y and for all i and j.
Second, Equation 3 says that each component of the θ vector may be interpreted as the
increase in the conditional log-odds of the network, per unit increase in the corresponding
component of g(y), resulting from switching a particular Yij from 0 to 1 while leaving the
rest of the network ﬁxed at Yc
ij. For examples of these kinds of interpretations for an actual
dataset, refer to Sections 4 and 6 of Goodreau et al. (2008a).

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
