# Network datasets in ergm

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 3-4. Cite as [JSSergm/001_network_datasets_in_ergm.md p.N].

<!-- p.3 -->
Journal of Statistical Software
3
(a)
(b)
7
8
9
10
11
12
Figure 1: The (a) samplike and (b) faux.mesa.high networks described in Section 2. The
values of nodal covariates may be indicated using various colors, shapes, and labels of nodes.
for producing approximate maximum likelihood estimates used by the ergm package, while
Sections 6 and 7 describe the simulation and goodness-of-ﬁt capabilities, respectively, of the
package. The focus of this article is restricted to the technical aspects of modeling using
ERGMs, so it does not provide a proper discussion of the purpose of ERGMs nor how best
to construct ERGMs in practice. There is a large body of literature on these topics, and
the interested reader might turn to the special issue of Social Networks (Robins and Morris
2007), which contains several related articles and which provides extensive lists of references.
Additional aid on the practical use of the statnet suite of packages is given by Goodreau et al.
(2008a) in the form of a short tutorial.
2. Network datasets in ergm
Several network datasets are included with the ergm package. To see a list of them, type:
R> data(package = "ergm")
In this article, we use the samplike and faux.mesa.high networks, depicted in Figure 1,
to illustrate various aspects of the ergm package functionality. To learn more about these
particular datasets, or any of the datasets included with the ergm package, it is possible to
view their corresponding documentation ﬁles by using the help function, or, equivalently, the
question mark, as follows:
R> help("samplike")
R> ? "faux.mesa.high"
In the samplike dataset of Figure 1(a), each node represents a monk within a particular
monastery and a directed edge from one to another indicates that the ﬁrst named the second
as one of the three monks he likes the most, at any of the three distinct time points when the
survey was administered; type help("sampson") for more details. Three groups, identiﬁed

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
