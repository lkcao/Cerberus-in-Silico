# VII Link prediction > For Simple Graphs > Preferential Attachment

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 328-329. Cite as [Atlas/174_preferential_attachment.md p.N].

<!-- p.328 -->
328
the atlas for the aspiring network scientist
1 Lise Getoor and Christopher P Diehl.
Link mining: a survey. Acm Sigkdd
Explorations Newsletter, 7(2):3–12, 2005
2 David Liben-Nowell and Jon Klein-
berg. The link-prediction problem for
social networks. Journal of the Amer-
ican society for information science and
technology, 58(7):1019–1031, 2007
3 Linyuan Lü and Tao Zhou. Link
prediction in complex networks: A
survey. Physica A: statistical mechanics and
its applications, 390(6):1150–1170, 2011
4 Peng Wang, BaoWen Xu, YuRong Wu,
and XiaoYu Zhou. Link prediction in
social networks: the state-of-the-art.
Science China Information Sciences, 58(1):
1–38, 2015a
5 Víctor Martínez, Fernando Berzal, and
Juan-Carlos Cubero. A survey of link
prediction in complex networks. ACM
Computing Surveys (CSUR), 49(4):69,
2017
6 Mark EJ Newman. Clustering and
preferential attachment in growing
networks. Physical review E, 64(2):025102,
2001a
7 Albert-Laszlo Barabâsi, Hawoong
Jeong, Zoltan Néda, Erzsebet Ravasz,
Andras Schubert, and Tamas Vicsek.
Evolution of the social network of
scientific collaborations. Physica A:
Statistical mechanics and its applications,
311(3-4):590–614, 2002
hypothesis: if nodes are created via process x, you apply x to the
current status of the network and that will tell you which link is most
likely to appear next.
In this chapter, we are going to focus on the simplest possible
case for link prediction: predicting new links in a simple graph. We
delve deep into the classical approaches to link prediction, which
are the simplest and most used in the literature1,2,3,4,5: Preferential
Attachment, Common Neighbor, Adamic-Adar, Hierarchical Random
Graph models, Resource Allocation, and Graph Evolution Rules. We
also briefly mention other approaches, to give justice to a gigantic
subfield of network analysis in computer science.
We will deal with multilayer link predictions later, in Chapter 24.
Once we understand how to assign a score to every possible future
link, it’s time to estimate whether we did a good job. This will be
covered in Chapter 25.
23.1
Preferential Attachment
 
 
Figure 23.2: An example of a
Preferential Attachment link
prediction. Two hubs (Einstein
and Curie) have a lot of con-
nections (in gray), while a third
author only has few. For PA,
the most logical link to predict
is in blue between the hubs,
because rich get richer, and
thus they will attract the new
connections.
Let’s start with Preferential Attachment (PA). Consider scientific
publishing. We have three authors: two of them – Einstein and Curie
– have a lot of collaborators, while the third – me – has only few – see
Figure 23.2. If we have to make a guess of what collaboration is more
likely to happen next, which one would we expect? It’s more likely
to see the two high degree hubs to connect, because they’re more
prominent, and thus visible to each other.
If we want to predict links, we have to formulate a hypothesis
and then translate it into a score of u connecting to v for any pair of
u, v nodes: score(u, v). In PA, the hypothesis is that “rich get richer”,
nodes with lots of edges will attract more edges6,7. So we look for
pairs of nodes that have attracted so far the most edges. Our PA
model would consider it strange if they are not connected to each

<!-- p.329 -->
for simple graphs
329
8 Mark EJ Newman. Clustering and
preferential attachment in growing
networks. Physical review E, 64(2):025102,
2001a
other. Our best guess is that they will connect soon. In practice, the
probability of connecting two nodes is directly proportional to their
current degree: score(u, v) = kukv, where ku and kv are u’s and v’s
degrees, respectively.
23.2
Common Neighbor
 
 
X
Figure 23.3: An example of a
Common Neighbor link predic-
tion. The hubs (Einstein and
Curie) do not share any connec-
tion, thus it’s less likely they
will connect to each other. But
they share a lot of connections
with other lower degree nodes.
CN will give the possibility of
linking to them a boost.
The preferential attachment example in Figure 23.2 has one defect:
its prediction is wrong, Curie and Einstein never collaborated. This
is because PA fails to consider the social element: it is more likely
to collaborate not only if one is good at collaborating, but also if the
two people are likely to meet. Given that Curie and Einstein are from
slightly different fields, it is difficult for a meeting between the two
to stick into a collaboration. On the other hand, they might have a lot
of common collaborators with other people in the same field: Curie
shared a Nobel prize with her husband Pierre Curie, and Einstein
owes a great debt to Mari´c – see Figure 23.3. Neither Pierre nor Mari´c
had as many collaborations as Curie or Einstein, but for the Common
Neighbor (CN) model the thing that matters most is the number of
neighbors they share with them.
Common Neighbor’s basic theory is that triangles close: the more
common neighbors u and v have, the more triangles we can close
with a single edge connecting u to v8. So the likelihood of connecting
two nodes is proportional to the number of shared elements in
their neighbor sets: score(u, v) = |Nu ∩Nv|, where Nu and Nv are
the set of neighbors of u and v, respectively. A variant controls
for how many neighbors the two nodes have: the same number of
common neighbors weighs more if it’s the total set of connections
the two neighbors have. This is the Jaccard variant: score(u, v) =
|Nu ∩Nv|/|Nu ∪Nv|.
