# VII Link prediction > For Multilayer Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 344-344. Cite as [Atlas/183_for_multilayer_graphs.md p.N].

<!-- p.344 -->
1 Jiliang Tang, Shiyu Chang, Charu
Aggarwal, and Huan Liu. Negative link
prediction in social media. In Proceedings
of the eighth ACM international conference
on web search and data mining, pages
87–96. ACM, 2015b
24
For Multilayer Graphs
Link prediction takes a distinctive new flavor when your input is a
multilayer network. In single layer networks, all you have to do is
asking the question: “who will be the next two people to become
friends with each other?” The question becomes harder and more
interesting in multilayer networks. Here you don’t want to only know
which two people will connect next, but also how. Are they going
to be best buds? Work colleagues? Lovers? Enemies? You see that
this new dimension adds a lot of spice to the problem. You don’t
want to make a friend suggestion on Facebook for two people with
a strong connection prediction if you also knew that the connection
type between the two would be an enmity link – and researchers in
social media studies have looked at this problem1.
Multilayer link prediction is the topic of this chapter. We start
from the simplest case where we have only two layers in the network
with a very precise semantic: link prediction in signed networks (Sec-
tion 24.1). We then move on to the generalized case of an arbitrary
number of layers with no clear semantic relationship with each other
(Section 24.2).
24.1
Signed Networks
Social Balance Theory
There are two reasons why signed networks represent the simplest
case of link prediction when your network has multiple different
types of connections. First, signed networks are a subtype of multi-
layer networks with strong constraints on the edges. You can only
have two edge types: positive and negative. Moreover, these edge
types are exclusive: if you have a positive edge between u and v, you
cannot have also a negative one – unless the network is directed and
the edge direction flows in the opposite way. This reduces the search
space for a link predictor.
