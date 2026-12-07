# XIII Visualization > Edge Visual Attributes > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 734-735. Cite as [Atlas/385_exercises.md p.N].

<!-- p.734 -->
734
the atlas for the aspiring network scientist
Node colors. Finally, we discover groups of characters using a
community discovery algorithm – see Part X. I tweak it so that it will
return no more than nine communities. Again, I trust the qualitative
color palette that Color Brewer provides, I’m partial to Set1 – even if
it is not exactly color blind friendly. See Figure 50.7(b) for the final
result.
Figure 50.7(b) still has a long way to go before we can call it a
good network visualization. But, compared to the starting point in
Figure 50.4(a) we can definitely say more things about its structure.
Which is exactly what network visualization is for.
A way to improve this picture would be to choose a better layout,
and to apply some tweaks to it. That is the topic of next chapter.
50.4
Summary
1. Edge visual elements should be paired, whenever possible, with
the same semantics as node visual elements. The thickness of an
edge should be proportional to the same – or a similar – variable
determining node size. If node size is its betweenness centrality,
edge size should be its edge betweenness.
2. Differently from node colors, edge colors are used mostly for
quantitative attributes. Usually, there are more edges than nodes
in a network, thus it is harder to limit the number of edge colors.
Anyhow, you should not have more than nine different colors in
total, whether they are node or edge colors. Classical qualitative
edge colors choices are layers or link communities.
3. You should try to collapse reciprocal edges in a directed network
into a single edge with arrows pointing in both directions. You
should use line style very sparingly, only for specific scenarios like
black and white printing.
4. A classical workflow to improve your network visualization is
to determine edge and node visual attributes in this order: edge
transparency, edge width, edge color, node size, and node color.
50.5
Exercises
1. Build on top of you visualization from exercise #2 in Chapter 49.
Assign to edges a sequential color gradient and a transparency
proportional to the logarithm of their edge betweenness (the
higher the edge betweenness the more opaque the edge).
2. Import edge data from http://www.networkatlas.eu/exercises/
50/2/edges.txt and use the attribute for the edge’s width.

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
