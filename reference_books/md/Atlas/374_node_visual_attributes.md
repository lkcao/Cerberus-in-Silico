# XIII Visualization > Node Visual Attributes

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 712-714. Cite as [Atlas/374_node_visual_attributes.md p.N].

<!-- p.712 -->
1 Francis J Anscombe. Graphs in
statistical analysis. The american
statistician, 27(1):17–21, 1973
49
Node Visual Attributes
Data visualization is at the core of any data analysis undertaking –
call it statistics, data science, or whatever else. There are two reasons
why: gathering insights in exploratory data analysis, and presenting
your results.
Let’s start from gathering insights. It is sometimes – not always! –
easier to spot patterns when you look at them with a proper visual-
ization, rather than relying on summary statistics. The classical case
for this position is the Anscombe quartet1. In Figure 49.1(a) you have
four datasets of two variables.
I
II
III
IV
x
y
x
y
x
y
x
y
10
8.04
10
9.14
10
7.46
8
6.58
8
6.95
8
8.14
8
6.77
8
5.76
13
7.58
13
8.74
13
12.74
8
7.71
9
8.81
9
8.77
9
7.11
8
8.84
11
8.33
11
9.26
11
7.81
8
8.47
14
9.96
14
8.1
14
8.84
8
7.04
6
7.24
6
6.13
6
6.08
8
5.25
4
4.26
4
3.1
4
5.39
19
12.5
12
10.84
12
9.13
12
8.15
8
5.56
7
4.82
7
7.26
7
6.42
8
7.91
5
5.68
5
4.74
5
5.73
8
6.89
(a)
4
6
8
10
12
4
6
8
10
12
14
16
18
y
x
4
6
8
10
12
4
6
8
10
12
14
16
18
y
x
4
6
8
10
12
4
6
8
10
12
14
16
18
y
x
4
6
8
10
12
4
6
8
10
12
14
16
18
y
x
I
II
III
IV
(b)
Figure 49.1: (a) Four datasets
with x and y coordinates. (b)
Data visualization of (a) in the
form of a scatter plot.
In all datasets, these variables have the same mean and standard
deviation, the same correlation and even drawing a regression line
between the two variables leads to the same result. You’d think that
the four datasets are identical and no clear patterns distinguish them.
However, simply seeing how these datasets look like – as I show in
Figure 49.1(b) with a humble scatter plot – immediately tells you that
there’s something interesting going on.

<!-- p.713 -->
node visual attributes
713
Then there is result communication. When you write a paper, you
must state your results clearly and in an intuitive matter. In many
cases, it is true that showing a picture of them is necessary. Thus, you
need to be proficient in data visualization techniques, so that you
won’t accidentally trick your reader – or you won’t tricked yourself
while reading a paper from a malicious miscommunicator.
The classical building blocks of network visualization are nodes
and edges. Traditionally, we represent nodes as circles or dots, and
edges as lines connecting dots. Then, nodes are scattered around
so that the ones not connected to each other tend to be far apart.
Instead, edges tend to be as short as possible, so connected nodes
appear in close spatial proximity. This is so ingrained in network sci-
ence visualization that you saw me using this approach throughout
most of the examples I presented so far.
There are reasons why rules and best practices exist. They work
in most scenarios. They also build familiarity: if you’re exposed to
the same strategies over and over again, you become literate and
know immediately what’s going on. In the majority of what follows
I will align myself with these conventions. However, the first thing
that needs to be highlighted is something that might appear obvious.
Even if we represent them that way, nodes aren’t dots, and edges
aren’t lines. The dot-line diagram is a map, not the territory. The
reality that lurks behind a graph can take many forms and some will
communicate better your intentions than others.
Figure 49.2: Hello hairball,
my old friend. I’ve come to
talk with you again, because
a vision softly creeping left its
seeds while I was sleeping and
the vision that was planted in
my brain still remains.
In practice, my aim is to give you the best practices and then
empower you to break them when you feel they get in the way
of your network visualization. Our journey is a fight against the
nemesis of every network scientist who dares visualizing her own
networks: the hairball. A hairball, or spaghettigraph, is something
that looks like the example in Figure 49.2.
We already saw how the hairball can get in your way when you’re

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
