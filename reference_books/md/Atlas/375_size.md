# XIII Visualization > Node Visual Attributes > Size

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 714-718. Cite as [Atlas/375_size.md p.N].

<!-- p.714 -->
714
the atlas for the aspiring network scientist
2 Paul Shannon, Andrew Markiel,
Owen Ozier, Nitin S Baliga, Jonathan T
Wang, Daniel Ramage, Nada Amin,
Benno Schwikowski, and Trey Ideker.
Cytoscape: a software environment
for integrated models of biomolecular
interaction networks. Genome research, 13
(11):2498–2504, 2003
3 https://cytoscape.org/
4 Mathieu Bastian, Sebastien Heymann,
Mathieu Jacomy, et al. Gephi: an open
source software for exploring and
manipulating networks. Icwsm, 8(2009):
361–362, 2009
5 https://gephi.org/
6 Ben Shneiderman. The eyes have
it: A task by data type taxonomy for
information visualizations. In Proceedings
1996 IEEE symposium on visual languages,
pages 336–343. IEEE, 1996
7 Alberto Cairo. The Functional Art: An
introduction to information graphics and
visualization. New Riders, 2012
8 Isabel Meirelles. Design for information:
an introduction to the histories, theories,
and best practices behind effective informa-
tion visualizations. Rockport publishers,
2013
9 Edward Tufte and P Graves-Morris.
The visual display of quantitative
information.; 1983, 2014
10 Tamara Munzner. Visualization analysis
and design. AK Peters/CRC Press, 2014
analyzing network data in Part VIII. Here, we’re trying to defeat it in
the realm of communicating to others what your network contains.
If we trust the node-link diagram convention too much, we end up
with visualizations that are cluttered like in Figure 49.2 and do not
communicate much besides “it’s complicated”.
So, if there’s something you will take away from this part, it is
how to make hairballs less hairbally. We start in this chapter with
node visual attributes, then we move on to edge visual attributes
(Chapter 50) and network layouts (Chapter 51), with a small carousel
of peculiar examples.
My software of choice is usually Cytoscape2,3, which is the one
I’m most proficient with. Most of the examples in this part will be
based on Cytoscape and can be achieved by using it without any real
programming skill. A popular alternative would be Gephi4,5.
Finally, I should say that what follows is all practical knowledge
of me messing up with Cytoscape for ten years and learning my-
self what looks good and what doesn’t. I’m not an expert on data
visualization and visual communication in general. If you want a
more in-depth dive into proper visualization techniques – which
go beyond simple network visualization – you’re best served with
one of the many awesome books and papers out there6,7,8,9,10. You
should also consider keeping an eye on some conferences on data
visualizations such as IEEE Visualization Conference and the ACM
Computer-Human Interaction conference.
49.1
Size
The first thing you might want to modify about a node is its size.
This should be used for quantitative attributes, measuring some sort
of importance of the node. They can be directly calculated from the
graph properties (such as number of connections, PageRank, etc) or
they can be provided as quantitative metadata. For instance, in a
network where nodes are traffic junctions, it could be the number of
cars that can pass through a street crossing per unit of time. It seems
natural to encode the node’s importance directly on its size, as I show
in Figure 49.3.
The reason for using sizes – and other visual features as we will
see – is to facilitate perception of the quantities and hence facilitate
inference and insight. You want to make quantitative distinctions so
that the variables you’re visualizing stand out. If you cannot tell the
difference between two different node sizes because the variations are
too subtle, you’re not communicating anything to your viewer. Thus,
you have to have enough diversity in your visual features: just the
amount that the human eye can perceive. This is one of the reasons

<!-- p.715 -->
node visual attributes
715
Less Important
More Important
Figure 49.3: The natural scale
with which we can use node
size – meaning: its area – to
confer the idea of its impor-
tance.
why it is so hard to create visualizations. Finding the right scale to
encode a quantity into a size is hard, especially when you’re dealing
with continuous variables and you have to bin them yourself.
Taking Figure 49.4 as an example, in Figure 49.4(b) you cannot
really tell who is boss by simply looking at the node sizes. As soon as
we exaggerate the size difference – Figure 49.4(c) –, it becomes clearer
and the visualization becomes more informative and, arguably,
visually more pleasing. Differences have to jump to the eye: making
subtle changes is not going to communicate much to the viewer. In
other words, to facilitate the viewer’s perception of the differences
in the quantities mapped, your visualization has to have enough
“action”, differences, it has to say something.
(a)
(b)
(c)
Figure 49.4: (a) A graph in
which all nodes have the same
size. (b) A graph in which the
node’s degree determines its
size, with subtle variations. (c)
Same as (b), but exaggerating
the node size variation.
You cannot simply take away the message that any quantitative
measure of node importance is an equally good choice for your node
size. Some of those measures will not highlight what you want to
highlight. For instance, the degree is not always the right choice.
Consider Figure 49.5(a): would you think to use the node’s degree
as a measure of its size? If you do, you end up with Figure 49.5(b)
where the node playing arguably the strongest role in keeping the
network together almost disappears. A much better choice, in this
case, is betweenness centrality (Figure 49.5(c)).

<!-- p.716 -->
716
the atlas for the aspiring network scientist
(a)
(b)
(c)
Figure 49.5: (a) A graph in
which all nodes have the same
size. (b) A graph in which the
node’s degree determines its
size. (c) Same as (b), but using
betweenness centrality instead
of the degree for the nodes’
size.
It shouldn’t surprise you – after all the network analysis we’ve
done – to hear that many variables of interest in a network have
very broad distributions. Degree and betweenness centrality, the two
examples cited so far, follow (quasi) power laws, with few gigantic
hubs and many nodes with minimum values. This means that linear
size scales are not going to work very well: everything is going to be
tiny and then BAM! One huge node, the hub.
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
Figure 49.6: (a) Degree distri-
bution of the Marvel social
network example. (b) Visualiz-
ing the network with a linear
node size map, where the de-
gree directly determines the
node size.
Consider Figure 49.6. Here, we use the degree to determine the
node size and we use a linear scale. Since this is an example of comic
book characters, we expect the ones appearing with many other
characters in the same comic book to be the most important. And
they are: the largest nodes are the ones you would expect. But... they
are too much the ones you expect. Their size swamps everything else.
As a result, the visualization might be truthful, but it’s not informative.
It doesn’t show you any new information. You already knew all you
can gather from it.
To counteract this, you need to apply a quasi-logarithmic scaling.
If you’re creating your visualizations programmatically you can have
an actual log scale, although you probably will still have to manually

<!-- p.717 -->
node visual attributes
717
tweak it a bit to make the result more pleasing. The idea is to have
diminishing returns to the contribution of the degree to the node
size. The differences in size from the minimum degree, to the average
degree – which can be quite low – are big but, from that point on, the
contribution to the node’s size plateaus.
(a)
(b)
Figure 49.7: (a) The comic
book social network using de-
gree directly for node size. (b)
Same network using a quasi-
logarithmic scaling for the node
size.
If you do so, you can find new clusters that were previously clut-
tered by the huge nodes, or that had a low degree and so they did
not pop up. You can compare the two hairballs in Figures 49.7(a) and
49.7(b). Note that the visualization is still truthful: we’re never going
to make nodes with lower degree larger than nodes with higher de-
gree. That would be bad and land you in the naughty corner. We’re
just making the visualization more useful.
This is probably a good place to stop and make a disclaimer. Even
if eyes are the highest bandwidth sensors we have, it doesn’t mean
they are flawless. Nor that our monkey brain is able to use the in-
formation they gather in a perfect way. Human perception is flawed
and you cannot expect that something a computer understands will
appear obvious to your viewers as well. In the case of node size this
takes the form of the confusion between radii and areas.
Unless otherwise specified by the software/program of choice,
you are going to decide the radius of the node when determining its
size. This can be trouble if you don’t handle this choice properly. The
reason is that, when you increase the radius, you are substantially
performing a linear increase: you think that, if the degree increases
by one unit, you should increase the radius by one unit. Unfortu-
nately, what a viewer will perceive is you changing the area of the
circle. The crux of the problem is that a radius is a one dimensional
quantity, and it should never be used for controlling a two dimen-
sional one such as an area – which is what your readers perceive.
You think you’re increasing something linearly, but you’re actually

<!-- p.718 -->
718
the atlas for the aspiring network scientist
Degree = 1
Radius = 1
Area = π
Degree = 2
Radius = 2
Area = 4π (!!)
Figure 49.8: A human perceives
a node with radius one as being
of size π, its area. So she will
also perceive a node of radius
two as being of size 4π: double
degree, but four times as large!
11 William S Cleveland and Robert
McGill. Graphical perception: Theory,
experimentation, and application to the
development of graphical methods. Jour-
nal of the American statistical association,
79(387):531–554, 1984
raising that increase by the power of two.
Figure 49.8 shows you why you need to be well aware of the
difference. What you think is a small increase can seem humongous
to your reader.
49.2
Color
The second obvious feature to manage for your nodes is their color. If
we routinely use node sizes for quantitative attributes, we primarily
use node color for qualitative ones. The reason is that, while humans
perceive size as quantitative, color hue is not perceived in the same
way. Cleveland and McGill11 distinguish between different data types
and how much different graphical features are effective for each data
type. Color is good for nominal attributes – categories that cannot
be compared/sorted, like “apple” vs “orange”. Color could be used
for ordinal attributes, that are still categories but can be compared –
for instance days of the week, Monday comes before Tuesday. Color
is terrible for quantitative attributes, for which areas are a more
effective tool. As always, what follows is based on my experience
and, if you want or need more in-depth explanations, you should
check out the paper.
When it comes to network visualization, this implies that we put
nodes into classes and we use colors to emphasize that different
nodes are in different classes. Classical examples can be the node’s
community – Part X –, or its role – Chapter 15. I already mentioned
nodes can have metadata, and these metadata could be categorical.
For instance, in a network connecting online shopping products
because they are co-purchased together you could use the color to
determine their category (outdoors, rather than kitchen, rather than
electrical appliances).
You could still use node color for ordinal attributes, and maybe
for quantities as well, provided that you have clear and intuitive bins.
