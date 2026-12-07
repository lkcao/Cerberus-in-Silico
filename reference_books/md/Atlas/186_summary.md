# VII Link prediction > For Multilayer Graphs > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 354-355. Cite as [Atlas/186_summary.md p.N].

<!-- p.354 -->
354
the atlas for the aspiring network scientist
NetSci
Figure 24.10: Some examples of
metapaths in a heterogeneous
network with multiple node
types, in a scientific publication
scenario. From top to bottom,
connecting authors because:
they co-author a paper (both
nodes of type authors are con-
nected to the same node of type
paper); they cite each other (a
node of type author connects
to a node of type paper citing
another paper-type node); or
they publish in the same venue.
25 Yizhou Sun, Jiawei Han, Charu C
Aggarwal, and Nitesh V Chawla. When
will it happen?: relationship prediction
in heterogeneous information networks.
In Proceedings of the fifth ACM interna-
tional conference on Web search and data
mining, pages 663–672. ACM, 2012
26 Caterina De Bacco, Eleanor A Power,
Daniel B Larremore, and Cristopher
Moore. Community detection, link
prediction, and layer interdependence
in multilayer networks. Physical Review
E, 95(4):042317, 2017
27 A. Roxana Pamfil, Sam D. Howison,
and Mason A. Porter. Edge correlations
in multilayer networks. arXiv preprint
arXiv:1908.03875, 2019
28 Yizhou Sun and Jiawei Han. Mining
heterogeneous information networks: a
structural analysis approach. Acm Sigkdd
Explorations Newsletter, 14(2):20–28, 2013
efforts to create models generating multilayer networks than can
then be applied to predict new links on already existing real-world
multilayer networks26,27.
In this chapter, as in all chapters of this book, I presented only
the most prominent methods to tackle the issue at hand, and the
ones I’m most familiar with. The study of a deeper review work28
is necessary if you want to make a living off solving multilayer link
prediction.
24.3
Summary
1. In multilayer link prediction, besides predicting the appearance of
a new edge, you also need to guess in which layer the new edge
will appear. It’s not only about whether two nodes will connect, it’s
also about how they will connect.
2. A simplified version of multilayer link prediction involve signed
networks. In this case, real world networks have a preference for
balanced structures, which you can use to predict the sign of the
relationship.
3. An alternative approach is by using status theory. Whether you
should use social balance or social status depends on what your
network represents, for instance trust would follow balance, while
voting would follow status.
4. For generalized multilayer link prediction the common approach
is to create multilayer generalizations of single layer predictors,
with some strategy to aggregate multilayer information.

<!-- p.355 -->
for multilayer graphs
355
5. Other approaches rely on multilayer extensions of graph mining
and on the use of metapaths: paths connecting nodes across layers.
24.4
Exercises
1. You’re given the undirected signed network at http://www.
networkatlas.eu/exercises/24/1/data.txt. Count the number of
triangles of the four possible types.
2. You’re given the directed signed network at http://www.networkatlas.
eu/exercises/24/2/data.txt. Does this network follow social bal-
ance or social status? (Consider only reciprocal edges. For social
balance, the reciprocal edges should have the same sign. For social
status they should have opposite signs)
3. Consider the multilayer network at at http://www.networkatlas.
eu/exercises/24/3/data.txt. Calculate the Pearson correlation
between layers (each layer is a vector with an entry per edge. The
entry is 1 if the edge is present in the layer, 0 otherwise). What
does this tell you about multilayer link prediction? Should you
assume layers are independent and therefore apply a single layer
link prediction to each layer?
