# IX Mesoscale > Homophily > Ego Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 433-433. Cite as [Atlas/229_ego_networks.md p.N].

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
