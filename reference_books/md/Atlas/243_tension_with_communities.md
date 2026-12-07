# IX Mesoscale > Core-Periphery > Tension with Communities

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 454-456. Cite as [Atlas/243_tension_with_communities.md p.N].

<!-- p.454 -->
454
the atlas for the aspiring network scientist
9 Athen Ma and Raúl J Mondragón.
Rich-cores in networks. PloS one, 10(3):
e0119678, 2015
10 Federico Battiston, Jeremy Guillon,
Mario Chavez, Vito Latora, and Fabrizio
De Vico Fallani. Multiplex core–
periphery organization of the human
connectome. Journal of the Royal Society
Interface, 15(146):20180514, 2018
11 Jeremy Guillon, Mario Chavez, Fed-
erico Battiston, Yohan Attal, Valentina
La Corte, Michel Thiebaut de Schotten,
Bruno Dubois, Denis Schwartz, Olivier
Colliot, and Fabrizio De Vico Fallani.
Disrupted core-periphery structure
of multimodal brain networks in
alzheimer’s disease. Network Neuro-
science, 3(2):635–652, 2019
All methods discussed so far detect the core via a statistical infer-
ence or the development of a null model. Thus there are issues of
scalability when you need to infer the parameters of the model to
make the proper inference. Alternative methods exploit the fact that
the core is densely connected and nodes have a high degree. Thus,
the expectation is that a random walker would be trapped for a long
time in the core9. By analyzing the behavior of a random walker, one
could detect the boundary of the core.
What about multilayer networks (Section 7.2)? Does it make sense
to talk about a core in a network spanning multiple interconnected
layers? The analysis of some naturally occurring multilayer networks,
for instance the brain connectome10,11, suggest that it is. However, I
would say that at the moment of writing this paragraph, a systematic
investigation of core-periphery in multilayer networks, along with
a general method to detect them, is an open problem in network
science.
32.2
Tension with Communities
There is a tension between core-periphery structures (CP) and the
classical community discovery (CD) assumption: in CP there isn’t
space for communities, given that there’s only one dense area and
everything connects to it. In CD, there’s little space for peripheries,
and there are multiple cores.
You can see this mathematically. For simplicity, let’s consider the
discrete model: ∑
uv Aij∆uv. There is a strong correlation between being
an high degree node and being in the core: after all, the nodes in
the core are highly connected. We’ll see that a community is a set of
nodes densely connected to each other. Thus, nodes in a community
have a relatively high degree and should be considered part of the
core. So, for all nodes deeply embedded in a community, ∆uv = 1.
However, a traditional community is also sparsely connected to
nodes outside the community. This means that, if nodes u and v
are in different communities, likely Auv = 0. But we just saw that
their ∆uv should be 1 because they have high degree! All of that
score is wasted! Maximizing the quality function would imply to
put all nodes in the same core, sacrificing the defining characteristic
of a core: the fact that nodes in it should tend to connect to each
other. Figure 32.4 shows the difference between the two archetypal
meso-scale organizations.
This is problematic since we have evidence that core-periphery
structures are ubiquitous, and so are communities. There are a
couple of explanations we can use to restore our sanity.
The first explanation is realizing that every network lives on a

<!-- p.455 -->
core-periphery
455
(a)
(b)
Figure 32.4: (a) A classical
core-periphery structure. (b) A
classical community structure.
12 Sadamori Kojaku and Naoki Masuda.
Core-periphery structure requires
something else in the network. New
Journal of Physics, 20(4):043012, 2018
core-periphery to community structure continuum. The real world
networks we observe distribute through this continuum in such a
way that perfect instances are extremely rare – as Figure 32.5 shows.
You’ll very rarely find a natural discrete model, exactly as rarely
as finding a real world network organizing like a caveman graph
(Section 17.1) – the quintessential community structure. As a conse-
quence, one way to solve this conundrum is to admit that a network
might have multiple cores. Thus, one first performs community dis-
covery to find the multiple cores and then applies the core-periphery
detection algorithm independently on each community12.
# Networks
Almost never
Almost never
The blend is always different!
Figure 32.5: The number of
networks with a pure core-
periphery network and with a
pure community structure is
actually tiny.
In most cases, networks are in a middle way. Another important
thing to keep in mind is that this continuum is not monodimensional
– although on this page I had to squeeze it on a line. The way in
which each network blends core-peripheries with communities is
always different and difficult to fully characterize.
There are many mechanisms that makes this the case. One is

<!-- p.456 -->
456
the atlas for the aspiring network scientist
13 Jaewon Yang and Jure Leskovec.
Overlapping communities explain core–
periphery organization of networks.
Proceedings of the IEEE, 102(12):1892–
1902, 2014
14 Fabio Della Rossa, Fabio Dercole, and
Carlo Piccardi. Profiling core-periphery
network structure by random walkers.
Scientific reports, 3:1467, 2013
15 Daniel A Hojman and Adam Szeidl.
Core and periphery in networks. Journal
of Economic Theory, 139(1):295–309, 2008
16 Harold Hotelling. Stability in competi-
tion. The Economic Journal, 39(153):41–57,
1929
17 Constantinos Apostolos Doxiadis et al.
Ekistics; an introduction to the science
of human settlements. 1968
related to overlapping communities (Chapter 38). These communities
allow nodes to belong to multiple groups at the same time. These
nodes in between communities can be considered a special core of
the network13, bringing together the community structure with the
core-periphery organization.
Alternative explanations use the power of random walkers to ex-
plain core-peripheries14, an approach that is also commonly used in
community discovery. Other models attempt to embed nodes into a
spatial dimentions, showing how this can create core-periphery struc-
tures15. It is following this example that I’ll try to draw a connection
between core-periphery and some well studied aspects of economics
in the next section.
32.3
Emergence from Social Behavior
The emergence of core-periphery structures can be observed in many
systems. I’ll make one example from economic geography.
Consider Hotelling’s law16. Suppose that you are on a beach
with two ice cream vendors of equal quality. People want ice cream
and, since the two vendors offer the same quality, the customers
will go to the closest vendor. Therefore, a rational vendor would
move their stand so that it can capture the people in the middle. The
other vendor would do the same. The solution is an equilibrium in
which vendors concentrate in the middle, even though that means
increasing the walk length for every customer.
(a) t = 1
(b) t = 2
(c) t = 3
(d) t = 4
Figure 32.6: A depiction of
Hotelling’s Law. Each customer
(circle) walks to the closest
ice-cream stand. As times goes
by, the stands get closer and
closer, to capture the people in
the middle.
Figure 32.6 captures the law in all of its enraging, negative-sum,
glory. The situation hardly changed for the businesses, while the
customers are served less efficiently.
This is observed in reality, at multiple levels. Consider a federal
government structure, where state governments coalesce into state
capitals that need to be visited by their peripheries. In turn, federal
capitals provide even higher level services and thus attract people
from each state.
This is related to ekistics, the science of human settlements17. In
ekistics, Doxiadis shows how improvements in human transporta-
tion have introduced a cumulative advantage for the best connected
city centers. These are swallowing up their surroundings, sparsify-
