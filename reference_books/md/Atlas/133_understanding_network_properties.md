# V Synthetic Graph Models > Understanding Network Properties

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 247-247. Cite as [Atlas/133_understanding_network_properties.md p.N].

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
