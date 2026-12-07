# IX Mesoscale > Homophily > Quantifying Homophily

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 433-435. Cite as [Atlas/230_quantifying_homophily.md p.N].

<!-- p.433 -->
homophily
433
17 Nick Crossley, Elisa Bellotti, Gemma
Edwards, Martin G Everett, Johan
Koskinen, and Mark Tranmer. Social
network analysis for ego-nets: Social
network analysis for actor-centred networks.
Sage, 2015
18 Stephen P Borgatti, Ajay Mehra,
Daniel J Brass, and Giuseppe Labianca.
Network analysis in the social sciences.
science, 323(5916):892–895, 2009
19 Jure Leskovec and Julian J Mcauley.
Learning to discover social circles in
ego networks. In Advances in neural
information processing systems, pages
539–547, 2012
20 Stephen P Borgatti, Candace Jones,
and Martin G Everett. Network
measures of social capital. Connections,
21(2):27–36, 1998
30.1
Ego Networks
Ego networks are a common technique to explore the meso-level
around a node17. “Ego” in Latin means “I”, the self. An ego network
is a subset of a larger network. You first have to identify your “ego”:
the node on which the ego network is centered. Then, you select
all of its neighbors and the connections among them. The resulting
network formed by all the nodes and edges you selected is an ego
network. Figure 30.4 provides an example of this procedure.
(a)
(b)
Figure 30.4: The procedure to
extract an ego network from
a larger network. (a) We se-
lect the ego (in red) and all
its neighbors (in green). (b)
We create a view only using
red and green nodes, and all
connections among them.
Once you have an ego network, you can start investigating its
“global” properties such as the degree distribution or its homophily,
and these are not properties of the global network as a whole, but of
the local neighborhood of the ego, the ego network, which lives in
the mesoscale. Ego networks are frequently used in social network
analysis18,19, for instance to estimate a person’s social capital20.
A consequence of this procedure is that we know that an ego
node is connected to all nodes in its ego network. This is unfortunate
in some cases, depending on our analytic needs. For instance, all
ego networks have a single connected component and will have
a diameter of two. If those forced properties are undesirable, one
can extract an ego network and then remove the ego and all its
connections.
30.2
Quantifying Homophily
When it comes to homophily, we want to have an objective way to
quantify how much it is driving a network’s connections. This means
that the nodes connect to other nodes depending on the value of one
of their attributes. There are two possible scenarios. The attribute
driving the connections could be quantitative (e.g. age) or qualitative
(e.g. gender). When the attribute is quantitative, you can use the

<!-- p.434 -->
434
the atlas for the aspiring network scientist
21 Mark EJ Newman. Assortative mixing
in networks. Physical review letters, 89(20):
208701, 2002
22 Mark EJ Newman. Mixing patterns in
networks. Physical Review E, 67(2):026126,
2003a
same technique to estimate the degree assortativity, which we cover
in the next chapter.
Here we focus on the case of a qualitative attribute. Let’s start by
making a simple scenario: biological sex. In humans, this is – barring
rare and exceptional cases – a categorical binary attribute.
Figure 30.5: A toy example to
test our measures of homophily.
We represent the categorical
binary attribute with node color,
with two possible values: red
and green.
In this scenario, you can estimate the probability of an edge to
connect alike nodes, and compare it to the probability of connection
in the network. Consider Figure 30.5. We have 20 edges connecting
nodes with the same color over 22 total edges in the graph. Therefore,
the observed probability of edges between alike nodes is 20/22. In
the graph we have 11 nodes, thus the number of possible edges is
|V|(|V| −1)/2 = 55 (with |V| = 11). So the probability of having
a connection between any node pair is 22/55. Thus we see that the
probability of an edge being between alike nodes is more than twice
what we would have expected: (20/22)/(22/55) ∼2.27. Values
higher than one imply homophily, while values lower than one mean
that nodes tend to connect with similar nodes less than we expect
– i.e. the network is disassortative, nodes don’t like to connect to
similar nodes, another totally valid thing that can happen often in
social networks (in Section 30.4 I call this concept “heterophily”).
This approach breaks down if you have more than two possible
values for your attribute, and also if some values are more popular
than others. In these cases, you might conclude that there is assorta-
tivity in a non-assortative network, simply because you’re assuming
the incorrect null model of equal attribute value popularity.
In this case, you should use a different approach21,22. You want to
look at the probability of edges connecting alike nodes per attribute
value i, and then compare it to the probability of an edge to have at
least one node with attribute value i. The formula is:
r =
∑
i
eii −∑
i
aibi
1 −∑
i
aibi
,
where eii is the probability of an edge to connect two nodes which
both have value i, ai is the probability that an edge has as origin a

<!-- p.435 -->
homophily
435
23 Mark S Granovetter. The strength
of weak ties. In Social networks, pages
347–367. Elsevier, 1977
24 Mark Granovetter. The strength of
weak ties: A network theory revisited.
1983
node with value i, and bi is the probability that an edge has as desti-
nation a node with value i. In an undirected network, the latter two
are equal: ai = bi. This formula takes values between −1 (perfect dis-
assortativity) and 1 (perfect assortativity: each attribute is a separate
component of the network).
r=
∑
i
eii−∑
i
aibi
1−∑
i
aibi
Fraction of edges 
connecting nodes 
with attribute 
equal to i
Fraction of edges 
ending to a node 
with attribute 
equal to i
((8/22)+(12/22))−((10/22)
2+(14/22)
2)
1−((10/22)
2+(14/22)
2)
~0.766
Figure 30.6: How to calculate
homophily using the formula in
the text.
In Figure 30.6 we have two values i: red and green. There are 22
edges in the graph: eight green-green edges – thus the probability
is 8/22 – and 12 red-red edges – thus the corresponding eii value is
12/22. Ten edges originate (or end) in a green node: ai = bi = 10/22;
and 14 originate (or end) in a red node: ai = bi = 14/22. The final
value of homophily is ∼0.766. This value is interpretable as a sort of
Pearson correlation coefficient, which means that 0.766 is pretty high.
30.3
Strength of Weak Ties
Is homophily a good thing? In some aspects yes. A person who is
surrounded by people with similar tastes and behaviors is happy.
But suppose this person is looking for a job. It is very difficult, in
presence of high homophily, for a message to arrive to the job seeker,
because she only has close ties who cannot broker to her new infor-
mation from the outside – assuming that the network has a strong
assortative community structure.
The ties that bind different communities with different people
are the so-called “weak ties” and they have been shown to be funda-
mental in the job market by Granovetter23,24. To put it simply: it’s
rarely your closest friends who make you find a job, but that far ac-
quaintance with whom you rarely speak, because your close friends
usually access the same information as you do and so cannot tell you
anything new. Figure 30.7 shows an example of the weak ties effect.
Note that Granovetter divides ties in three types: weak, strong,
