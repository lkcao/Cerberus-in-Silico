# XIII Visualization > Edge Visual Attributes > Network Lifting

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 732-734. Cite as [Atlas/383_network_lifting.md p.N].

<!-- p.732 -->
732
the atlas for the aspiring network scientist
The final odd thing you could do to your edges is to bend them,
meaning that the (u, v) edge is not a straight line from u to v any
more, but it takes a “detour”. Why would you want to do this?
There are fundamentally two reasons. Figure 50.5(a) provides an
example: since there are two edges between the nodes, we want the
visualization to be more symmetric and pleasant, and thus we bend
the two edges.
More often, edge bends are used to make your network layout
more clear. You bend edges to bundle together the ones going from
nearby nodes to other nearby nodes. Since this is done mostly to
clean up the visualization after you already decided where the nodes
should be placed, I will deal with this topic in the network layout
chapter (Chapter 51).
50.3
Network Lifting
Let’s recap all the advice I gave you on node and edge visual at-
tributes and see a case of applying each feature one by one to go
from a meaningless hairball to something that conveys at least a little
bit of information. Our starting point is the smudge of edges you al-
ready saw a couple of times: that’s Figure 50.4(a). Note that this isn’t
really the starting point, because we already settled on a network
layout, but that will be the topic of the next chapter.
The usual order I apply to my networks after I settled on a layout
is the following:
1. Edge transparencies;
2. Edge sizes;
3. Edge colors;
4. Node sizes;
5. Node colors.
So let’s do this.
Edge transparencies. In this network, I do have quantitative infor-
mation, that is the edge betweenness of each connection. However,
I think that it’s better if I limit that to the other edge visual features,
so I fix the same edge transparency to all links. The result is Figure
50.4(b).
Edge sizes & colors. We now move on to use edge betweenness.
I merge the two steps of edge size and color into one, because using
simply the thickness does not make a significant difference with the
previous visualization. Compare Figure 50.4(b) with Figure 50.6(a)

<!-- p.733 -->
edge visual attributes
733
(a)
(b)
Figure 50.6: (a) Using edge
betweenness for the link’s thick-
ness of Figure 50.4. (b) Using it
for the link’s color as well.
and see that not much has changed. So I apply a Color Brewer color
gradient to the edges, resulting in Figure 50.6(b). Hopefully now you
can see that there are a few very important long connections keeping
the network together, connecting very central comic book characters
to a sub universe they’re almost exclusively part of.
Node sizes. It’s time to deal with nodes. There’s something to be
said for keeping them almost invisible, but that’s not what we want
to do here. This is a comic book network and so we want to know
which characters are tightly connected to the universe of which other
characters. So first we need to know who the important fellows are.
We use node size for that. As outlined in the previous chapter, this
is a job for the degree. The more connections a node has, the more
important it is, the larger it should be. And that’s what Figure 50.7(a)
does. Note the pseudo-logarithmic node size scaling.
(a)
(b)
Figure 50.7: (a) Using node
degree for the node’s size of
Figure 50.6. (b) Using communi-
ties for the node’s color.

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
