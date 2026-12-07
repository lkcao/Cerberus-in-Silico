# V Synthetic Graph Models > Understanding Network Properties > Clustering

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 247-248. Cite as [Atlas/134_clustering.md p.N].

<!-- p.247 -->
1 Duncan J Watts. Networks, dynamics,
and the small-world phenomenon.
American Journal of sociology, 105(2):
493–527, 1999
17
Understanding Network Properties
We now move on to the class of network models developed primarily
to explain network properties. The two most famous examples in this
class are the small world model proposed by Watts and Strogatz and
the preferential attachment model, independently discovered in many
variants multiple times across many decades but usually attributed
to Albert and Barabási. The first aims at explaining the high level of
clustering and small diameter of real world networks. The second
focuses on power law degree distributions.
The interest in these models is twofold. First, it is a historic in-
terest: these models were the first developed in the new wave of
network science in the late 90s. Their impact in the development
of the field was huge – the original papers both accumulated more
than 46 thousand citations. Second, they give an idea of what are
some of the original guiding principles of a certain flavor of network
science: the hunt for universal patterns that apply to any network
representation of a complex system. In practice, nowadays you’d
seldom use these vanilla models, as they have been superseded by
more sophisticated – albeit often less mathematically tractable – ones.
17.1
Clustering
Before the Stone Age, a caveman society was very simple. You had
tribes living in their own caves. The tribes were very small, they were
families. Everybody knew everyone else in their cave, but between
caves there was almost no communication. Maybe there could have
been one weak link if the two caves were close enough.
This metaphor was the starting point for Watts in developing
his “cavemen” model1. The cavemen model is part of the family of
simple networks (see Section 6.4). It takes two parameters: the cave
size (Figure 17.1(a)) and the number of caves (Figure 17.1(b)). The
cave size is the number of people living in each cave. A cave is a
clique: as said, everyone in the cave knows every cavemate (Figure

<!-- p.248 -->
248
the atlas for the aspiring network scientist
(a)
(b)
(c)
(d)
Figure 17.1: (a) First step of
cavemen: decide the size of
the cave. (b) Second step: de-
cide the number of caves. (c)
Third: make each cave in a
clique. (d) Finally connect the
nearest caves via random cave
members.
2 Duncan J Watts and Steven H Stro-
gatz. Collective dynamics of ‘small-
world’networks. nature, 393(6684):440,
1998
17.1(c)). Each cave “elects” a random member which will connect to a
random member of the nearest cave on the left, and another member
to connect to the nearest cave to the right (Figure 17.1(d)). That’s it:
the cavemen model.
By construction, the cavemen model has only one component,
because the caves are always connected with their nearest neighbors.
However, the cavemen model is worse than Gn,p in approximating
realistic diameters. To go from one cave to the farthest one in the
network it takes a really long path. The degree distribution is also
weird: in the example of Figure 17.1, all nodes inside a cave have
the same degree (equal to three) and the nodes in between caves all
have degree equal to four. Needless to say, this system with only two
distinct degree values isn’t found anywhere in natural networks.
So why do we want this type of graph? Well, differently from
Gn,p, cavemen gives us clustering and communities. Having such
well separated groups – the caves – makes it an ideal dataset to test
whether your community discovery algorithm is working or if it
is returning random results. You can’t get anything clearer than a
clique with just two edges pointing outwards.
17.2
Path Lengths
The small-world model is a more famous model developed by the
same author2. It also models high clustering, but its primary target
was to explain small diameters, which were discovered in real world
social networks by Milgram, as I showed in Section 13.3. In a small
world we start from you. You are standing in a certain point in
space. Then there are other people, also in their spots. You can only
communicate with people that are nearby you, because they are the
ones who can listen to you. Their sets of listeners overlap with yours,
because you’re all nearby each other. But, since they are not exactly
occupying your position, there are some folks whom you can reach
and they cannot, and vice versa. They can talk to an extra neighbor.
And so can their neighbors, to infinity.
This creates a regular network, a lattice, where each node is the
same as each other node. This is a simple network. Figure 17.2
