# III Simple Properties

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 133-134. Cite as [Atlas/067_iii_simple_properties.md p.N].

<!-- p.133 -->
Part III
Simple Properties

<!-- p.134 -->
1 Reinhard Diestel. Graph theory. Springer
Publishing Company, Incorporated,
2018
9
Degree
So far we just described graph representations. We haven’t actually
done anything with them. Here, we start probing their properties, to
say things about their nodes, edges, and structures. In this chapter
we deal with the simplest possible statistics of a node: its degree.
This is such a basic concept that I actually already mentioned it
multiple times without defining it. It’s hard not to, when talking
about networks.
The intuition behind the degree is easy to understand in a social
network. What is the simplest way for you to know how well you’re
doing in a society? Well, you could look around you, see the friends
you have, and count them. This is the degree. I’ve got my decent
couple of hundreds Facebook friends, like almost everyone else.
But some people are superstars, and count the number of their
acquaintances in the thousands. How many people does Brad Pitt
know? Probably a couple orders of magnitude more than me. Those
are the kinds of differences you can quantify by calculating the
degree of all nodes in your network.
1
2
2
2
3
Figure 9.1: A network where
I labeled each node with its
degree.
The degree of a node is simply the number of edges incident
to it1, as Figure 9.1 shows. Or the number of its connections. Or –
given some assumption that I’ll break later on – the number of its
neighbors. It is the first, most fundamental measure of structural im-
portance of a node. A node of high degree ought to be an important
node in the network. If it were to disappear, many nodes would lose
