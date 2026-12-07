# VII Link prediction > For Multilayer Graphs > Generalized Multilayer Link Prediction

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 349-354. Cite as [Atlas/185_generalized_multilayer_link_prediction.md p.N].

<!-- p.349 -->
for multilayer graphs
349
Figure 24.5: Two possible graph
association rules extracted from
a directed signed network.
a product review database. Consider the rule on the right in Figure
24.5. That is a voting pattern in Wikipedia. It makes sense from a
social status point of view: the node receiving the last negative link
should expect to receive it, because it already received one, so it
received a signal of being of low status.
But that rule makes little sense when moving to the scenario of
trusting reviews. What the negative link means here is that the origi-
nator of the edge doesn’t trust the recipient of the edge. However, we
already know that the node originating the last link disagrees with
the bottom two nodes, who trust each other. So we would expect it
to trust – to send a positive rather than a negative link – to the node
in the top right. In fact, while the pattern is widely popular in the
Wikipedia network, it doesn’t appear in the social review dataset.
24.2
Generalized Multilayer Link Prediction
So far we have only considered the case of two possible edge types.
Moreover, these two types have a clear semantic: one type is positive,
the other is negative. Both assumptions make the link prediction
problem easier: there are few degrees of freedom and we move in
a space constrained by strong priors. It is now time to drop these
assumptions and face the full problem of multilayer link prediction
as the big boys we are.
Generalized multilayer link prediction is the task of estimating
the likelihood of observing a new link in the network, given the
two nodes we want to connect and the layer we want to connect
them through. Nodes u and v might be very likely to connect in the
immediate future, but they might do so in any, some, or even just a
single layer. Thus, we extend our score function to take the layer as
an input: from score(u, v) to score(u, v, l).
Layer Independence
As you might expect, there are tons of ways to face this problem.
The most trivial way to go about it is to apply any of the single layer

<!-- p.350 -->
350
the atlas for the aspiring network scientist
10 Manisha Pujari and Rushed Kanawati.
Link prediction in multiplex networks.
NHM, 10(1):17–35, 2015
link prediction methods from Chapter 23 to each layer separately.
Then, you can create a single ranking table by merging all these
predictions10.
a
b
c
d
e
f
g
l1
l2
l3
(a)
Nodes
Layer
CNs
a, b
l2
1
a, b
l3
1
b, d
l1
2
b, d
l2
1
b, d
l3
1
a, g
l1
1
a, g
l2
1
a, g
l3
0
(b)
Figure 24.6: The easiest way
to perform multilayer link
prediction. Given the input
network, perform single layer
link prediction on each of the
layer separately. In this case, we
count the number of common
neighbors between pairs of
nodes. We then predict the one
with the overall highest score.
Figure 24.6 depicts an example for this process. Note that here
I use a rather trivial approach to aggregate, by comparing directly
the various scores. One could also apply to this problem the rank
aggregation measures presented in the previous chapter. In this way,
you could also aggregate different scores using different criteria:
common neighbors, preferential attachment, and so on.
This is practically a baseline: it will work as long as we have an
assumption of independence between the layers. As soon as having a
link in a layer changes the likelihood of connecting into another layer,
we expect to grossly underperform.
Blending Layers
A slightly more sophisticated alternative is to consider the multilayer
network as a single structure and perform the estimations on it. For
instance, consider the hitting time method. This is based on the
estimation of the number of steps required for a random walker
starting on u to visit v. We can allow the random walker to, at any
time, use the inter layer coupling links exactly as if they were normal
edges in the network. At that point, a random walker starting from
u in layer l1 can and will visit node v in layer l2. The creation of
our connection likelihood score is thus well defined for multilayer
networks. Figure 24.7 depicts an example for this process.
These paths crossing layers are often called meta-paths. The in-
formation from these meta-paths can be used directly as we just
saw, informing a multilayer hitting time. Or we can feed them to a
classifier, which is trying to put potential edges in one of two cate-

<!-- p.351 -->
for multilayer graphs
351
a
b
c
d
e
f
g
l1
l2
l3
Figure 24.7: A slightly more so-
phisticated way to perform mul-
tilayer link prediction. Given
the input network, perform the
link prediction procedure on
the full structure. In this case,
the gray arrow simulates a ran-
dom walker going from node g
in layer l3 to node a in the same
layer, passing through node
c in layer l2. The mutlilayer
random walker contributes to
the score(g, a, l3).
11 Mahdi Jalili, Yasin Orouskhani,
Milad Asgari, Nazanin Alipourfard,
and Matjaž Perc. Link prediction in
multiplex online social networks. Royal
Society open science, 4(2):160863, 2017
12 Darcy Davis, Ryan Lichtenwalter,
and Nitesh V Chawla. Multi-relational
link prediction in heterogeneous
information networks. In ASONAM,
pages 281–288. IEEE, 2011
13 Desislava Hristova, Anastasios
Noulas, Chloë Brown, Mirco Musolesi,
and Cecilia Mascolo. A multilayer
approach to multiplexity and link
prediction in online geo-social networks.
EPJ Data Science, 5(1):24, 2016
14 Kaj-Kolja Kleineberg, Marián Boguná,
M Ángeles Serrano, and Fragkiskos
Papadopoulos. Hidden geometric
correlations in real multiplex networks.
Nature Physics, 12(11):1076, 2016
15 Giulio Rossetti, Michele Berlingerio,
and Fosca Giannotti. Scalable link
prediction on multidimensional net-
works. In 2011 IEEE 11th International
Conference on Data Mining Workshops,
pages 979–986. IEEE, 2011
gories: future existing and future non-existing links. Any classifier
can perform this job once you collect the multilayer information from
the meta-path: naive Bayes, support vector machines (SVM), and
others11.
Other extensions to handle multilayer networks have been pro-
posed12. These studies show that multilayer link prediction is indeed
an interesting task, as there is a correlation between the neighbor-
hood of the same nodes in different layer. The classical case involves
the prediction of links in a social media platform using information
about the two users coming from a different platforms13. Such layer-
layer correlations are not limited to social media, but can also be
found in infrastructure networks14.
Multilayer Scores
The last mentioned strategy is better, but it still doesn’t consider
all the wealth of information a multilayer network can give you. To
see why, let’s dust off the concept of layer relevance we introduced
in Section 9.1. That is a way to tell you that a node u has a strong
tendency of connecting through a specific layer. If a layer exclusively
hosts many neighbors of u, that might mean that it is its preferred
channel of connection.
This suggests that other naive ways to estimate node-node sim-
ilarity for our score should be re-weighted using layer relevance15.
Consider Figure 24.8. We see that the two nodes have many common
neighbors in the blue layer. They only have one common neighbor
in the red layer. However the blue layer, for both nodes, has a very
low exclusive layer relevance. There is no neighbor that we can reach
using exclusively blue edges. In fact, in this case, the exclusive layer
relevance is zero.
The opposite holds for the layer represented by red edges. There
are many neighbors for which red links are the only possible choice.
In this particular case, we might rank the red layer as more likely

<!-- p.352 -->
352
the atlas for the aspiring network scientist
v
u
Figure 24.8: The multilayer
neighborhood of nodes u and v.
Edge color indicates the layer to
which the connection belongs.
16 Luca Pappalardo, Giulio Rossetti, and
Dino Pedreschi. " how well do we know
each other?" detecting tie strength in
multidimensional social networks. In
2012 IEEE/ACM International Conference
on Advances in Social Networks Analysis
and Mining, pages 1040–1045. IEEE,
2012
17 Michele Coscia and Michael Szell.
Multiplex graph association rules
for link prediction. arXiv preprint
arXiv:2008.08351, 2020
to host a connection for nodes u and v. In practice, this boils down
to multiplying the layer relevance to the common neighbor score.
Such weighting schema can be applied to most of the link prediction
strategies we saw so far.
A related approach tries to estimate not whether a link will exist
in the future, but its strength. If we have an unweighted multilayer
network, we might still be able to estimate how strong a connection
is. By looking at the various layers connecting two nodes, one could
estimate such tie strength16.
Another approach to multilayer link prediction is the usage of
tensor factorization. We briefly mentioned tensor factorization at the
end of the previous chapter, for single layer link prediction. In that
case, the third dimension of our tensor was representing time. In
this case, we can apply the same technique by changing the meaning
of this third dimension. Rather than using it to represent time, we
can use it to represent the layer in which the edge appear. The same
technique can now be applied, to discover in which layer new edges
are likely to pop up.
And, since we’re mentioning flexible methods that can be applied
in multiple scenarios, why don’t we dust off GERM again? We
already saw how graph association rules can be extracted in signed
networks without batting an eye. There is, in principle, no issue in
extending the algorithm to deal with multilayer networks17 – as long
as you can properly and efficiently solve the graph isomorphism
problem (Section 41.3) for labeled multigraphs.
Figure 24.9 shows multilayer association rules in all their glory. In
this case I encode also node attributes – because why not? – render-
ing the rules extracted by multilayer GERM extremely multifaceted.
By collecting all the rules I showed so far in this book part, you real-
ize that there are really a lot of ways to close a triangle in complex
networks!
By using the edge labels to represent the layer in which an edge
appears, we lose one of the powers of GERM. Namely, we are not

<!-- p.353 -->
for multilayer graphs
353
Rule
Conﬁdence
85%
45%
Figure 24.9: Two possible graph
association rules extracted with
the multilayer version of GERM.
Node color represents the
node’s label, while edge color
represents the edge’s layer.
18 Suhang Wang, Jiliang Tang, Charu
Aggarwal, Yi Chang, and Huan Liu.
Signed network embedding in social
media. In Proceedings of the 2017 SIAM
international conference on data mining,
pages 327–335. SIAM, 2017b
19 Antoine Bordes, Nicolas Usunier,
Alberto Garcia-Duran, Jason Weston,
and Oksana Yakhnenko. Translating
embeddings for modeling multi-
relational data. In Advances in neural
information processing systems, pages
2787–2795, 2013
20 Hongming Zhang, Liwei Qiu, Lin-
gling Yi, and Yangqiu Song. Scalable
multiplex network embedding. In IJCAI,
volume 18, pages 3082–3088, 2018a
21 Ryuta Matsuno and Tsuyoshi Murata.
Mell: effective embedding method for
multiplex networks. In Companion
Proceedings of the The Web Conference
2018, pages 1261–1268, 2018
22 Yizhou Sun, Rick Barber, Manish
Gupta, Charu C Aggarwal, and Jiawei
Han. Co-author relationship prediction
in heterogeneous bibliographic net-
works. In 2011 International Conference on
Advances in Social Networks Analysis and
Mining, pages 121–128. IEEE, 2011
23 Yuxiao Dong, Jie Tang, Sen Wu, Jilei
Tian, Nitesh V Chawla, Jinghai Rao, and
Huanhuan Cao. Link prediction and
recommendation across heterogeneous
social networks. In 2012 IEEE 12th
International conference on data mining,
pages 181–190. IEEE, 2012
24 Xiangnan Kong, Jiawei Zhang, and
Philip S Yu. Inferring anchor links
across multiple heterogeneous social
networks. In Proceedings of the 22nd ACM
international conference on Information &
Knowledge Management, pages 179–188.
ACM, 2013
able to make predictions at time steps farther than one. Remember
that, with GERM, we could predict that a link will appear at time t + 2.
This is not the case any more here, because the way we were able to
do that was by encoding the edge arrival time in its label. But here
we’re using the edge label to indicate the layer in which it appears.
This is an acceptable price to pay if we’re able to perform multilayer
link prediction.
Finally, as in the single layer case, there are some promising ap-
proaches using multilayer network embedding to predict links in
multilayer networks, both in the signed case18 and in the multilayer
proper case19,20,21.
Heterogeneous Networks
In computer science, specifically in data mining and machine learn-
ing, multilayer networks are often called “heterogeneous” networks,
because they have edges of different, heterogeneous, types. Heteroge-
neous link prediction is one of the main tasks tackled in this subfield.
This is actually where metapaths were firstly developed22. Figure
24.10 shows examples of possible metapaths in a co-authorship net-
work. These metapaths form the input of a classifier, which will then
spit out the most likely new metapaths involving specific nodes.
Other common approaches use a ranking factor graph model23,
which searches for common general patterns shared by the various
layers of the network; or consider link prediction as a matching
problem24.
By the way, the converse of what I said about GERM and tensor
factorization applies also to heterogeneous link predictions. There is
research showing how you can use this class of approaches to predict
when an edge will appear, rather than its type25.
I should also mention that link prediction, community discovery,
and generating synthetic networks are sides of the same weirdly
triangular coin. This holds also for multilayer networks. There are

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
