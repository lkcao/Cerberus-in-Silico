# XIII Visualization > Network Layouts

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 735-736. Cite as [Atlas/386_network_layouts.md p.N].

<!-- p.735 -->
1 Mary L Northway. A method for
depicting social relationships obtained
by sociometric testing. Sociometry, pages
144–150, 1940
51
Network Layouts
The network layout is the algorithm that decides where to place
each node. This is usually a result of the other nodes to which it is
connected. That is why I dub this process “the art of scattering nodes
around”. Such art has a queen: Mary Northway1, the first person
who realized – in 1940! – that displaying nodes accurately is a must if
one wants to parse social networks.
10-4
10-3
10-2
10-1
100
100
101
102
103
104
p(k)
k
(a)
(b)
Figure 51.1: (a) In a scatter plot,
changing the x-y coordinates
of a point is forbidden, because
that will change the data. (b) In
a network, you can move nodes
around, as long as you do it
with a consistent set of rules to
all nodes.
Changing graphical elements as we saw in the previous chapters is
good, but network data has a peculiarity that other data types don’t
have. Networks are a particular data type that allow our representa-
tions an additional degree of freedom. This influences the network
visualization. To see what I mean consider that, in a scatter plot, you
cannot move the points around because that would change the data.
But in a network you have connections. What counts is not the “abso-
lute” position of a node, but its “relative” one. Figure 51.1 shows an

<!-- p.736 -->
736
the atlas for the aspiring network scientist
2 Erkki Mäkinen. How to draw a
hypergraph. International Journal of
Computer Mathematics, 34(3-4):177–185,
1990
3 Naheed Anjum Arafat and Stéphane
Bressan. Hypergraph drawing by
force-directed placement. In International
Conference on Database and Expert
Systems Applications, pages 387–394.
Springer, 2017
4 Manlio De Domenico, Mason A Porter,
and Alex Arenas. Muxviz: a tool for
multilayer analysis and visualization of
networks. Journal of Complex Networks, 3
(2):159–176, 2015c
5 Fintan McGee, Mohammad Ghoniem,
Guy Melançon, Benoît Otjacques, and
Bruno Pinaud. The state of the art in
multilayer network visualization. In
Computer Graphics Forum, volume 38,
pages 125–149. Wiley Online Library,
2019
6 Jun Tao, Jian Xu, Chaoli Wang, and
Nitesh V Chawla. Honvis: Visualizing
and exploring higher-order networks.
In 2017 IEEE Pacific Visualization Sym-
posium (PacificVis), pages 1–10. IEEE,
2017
example of what I mean.
The aim of this chapter is to present a few of the classical network
layouts, trying to provide a rough guide on what should be used
when – although this is sometimes subtle and a matter of personal
preferences.
There is a general issue you should be aware of: the vast majority
of network layouts were developed with single layer networks in
mind. However, they are commonly used for tasks that go beyond
these types of networks. For instance, we will see that one common
layout principle is the force directed one. People have been applying
it to more complex structures such as hypergraphs2,3, or multilayer
networks4.
Unfortunately, there is not much visual research that I am aware
of in these subfields. How to visualize a hypergraph or a multilayer
network is a problem with its own challenges and they are both in
need of finding their own conventions. The conventions I used when
talking about these structures, specifically in Sections 7.2 and 7.3, are
a good starting point. Otherwise, you should check out some recent
surveys5.
Another entry in the “weird network types that we don’t really
know how to visualize” is high order networks – see Chapter 34. As
far as I know, HoNVis6 is the only technique occupying the high
order network visualization niche, so you might as well just read that
paper.
51.1
Force-Directed
By far, the layout you will see in network science papers most often
is the force directed layout. There are many variants of the same
basic principle, but here I’ll limit myself to explain the mechanics
underlying most of them, and provide four examples you can find
implemented in Cytoscape.
+
+
(a)
+
+
(b)
Figure 51.2: (a) Nodes behave
like particles of the same charge
repelling each other. (b) Edges
behave like springs, bringing
connected nodes together.
The basic principle underlying any force directed method is that
nodes should try to repel each other so that they do not overlap, as
you can see in Figure 51.2(a). However, connected nodes should be
