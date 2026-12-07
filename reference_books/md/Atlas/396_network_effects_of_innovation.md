# XIV Useful Resources > Network Science Applications > Network Effects of Innovation

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 757-759. Cite as [Atlas/396_network_effects_of_innovation.md p.N].

<!-- p.757 -->
1 David Lazer, Alex Sandy Pentland,
Lada Adamic, Sinan Aral, Albert Laszlo
Barabasi, Devon Brewer, Nicholas
Christakis, Noshir Contractor, James
Fowler, Myron Gutmann, et al. Life
in the network: the coming age of
computational social science. Science
(New York, NY), 323(5915):721, 2009
2 Luís MA Bettencourt, José Lobo,
Dirk Helbing, Christian Kühnert, and
Geoffrey B West. Growth, innovation,
scaling, and the pace of life in cities.
Proceedings of the national academy of
sciences, 104(17):7301–7306, 2007
3 Andres Gomez-Lievano, HyeJin Youn,
and Luis MA Bettencourt. The statistics
of urban scaling and their connection to
zipf’s law. PloS one, 7(7), 2012
52
Network Science Applications
Network science is a vast field, exponentially expanding since the late
nineties. There has been so much work on it. This book so far cites
more than 1, 000 papers, and yet there still an incredible wealth of
produced knowledge that did not fit in here. In this chapter I want to
give you a taste of what network science can do. The idea is to briefly
discuss the main contributions of a handful of classic papers that, for
one reason or another, did not find space in the more pedagogical
chapters that preceded this one.
Of course, the set of papers discussed here is subjective: it is my
own perspective of the field, the papers and contributions on which
I stumbled most often while working. Specifically, I am partial to the
field of computational social science1: the use of computer science
techniques to study social systems – and humanities in general. I
am still deeply embedded in the digital humanities tribe. It is also,
ironically, a largely incomplete set. No matter how much effort I pour
into this book to make it more exhaustive, it seems that each paper I
add simply increases its surface area and makes it less thorough, not
more. It’s the fractal nature of complex systems, and it’s something I
will have to live with.
52.1
Network Effects of Innovation
Why is society nudging us to live in cities? Is there an invisible
force gluing humans in larger and larger settlements? As a matter
of fact, this might very well be true. A research collaboration2,3
started investigating these questions by performing a deceptively
simple analysis. They took data about as many cities in the world
as possible. Then, they made a straightforward plot. They placed
the population of the city on the x-axis, and plotted a bunch of other
variables in the y-axis.
Then they found a power relation between a city’s population and
its outcomes. Their plots looked like the ones I show in Figure 52.1.

<!-- p.758 -->
758
the atlas for the aspiring network scientist
108
109
1010
1011
1012
104
105
106
Total Wage
Population
(a) α ∼1.12
100
101
102
103
104
105
106
# Gas Stations
Population
(b) α ∼0.77
Figure 52.1: (a) Total wage sum
(y axis) as a function of a city’s
population (x-axis). (b) Num-
ber of gas stations (y axis) as a
function of a city’s population
(x-axis).
4 Luís MA Bettencourt. The origins
of scaling in cities. science, 340(6139):
1438–1441, 2013
5 Elsa Arcaute, Erez Hatna, Peter Fer-
guson, Hyejin Youn, Anders Johansson,
and Michael Batty. Constructing cities,
deconstructing scaling laws. Journal
of The Royal Society Interface, 12(102):
20140745, 2015
6 Andres Gomez-Lievano, Oscar
Patterson-Lomba, and Ricardo Haus-
mann. Explaining the prevalence,
scaling and variance of urban phe-
nomena. Nature Energy, pages 1–9,
2018
When they looked at their α exponents, they discovered something
remarkable. The two plots in Figure 52.1 might seem identical, but
they differ in a crucial aspect: the value of the α exponent. Figure
52.1(a) has an α > 1, while Figure 52.1(b) has an α < 1. This is a
much bigger deal than you might think.
The authors found a consistent higher-than-one α for all wealth
creation and innovation activities in a city and, at the same time, a
consistent lower-than-one α for all activities accounting for infras-
tructure management. α > 1 means that each added individual to
the city contributes more than its fair share to the total. If you have a
city where each individual publishes a patent per year and you add
a new inhabitant to the city, you don’t get an additional patent that
year: you get that now each individual publishes 1.12 patents! Vice
versa, α < 1 is a classic “economies of scale” scenario: once you serve
100 people, you can serve an additional person without increasing
your effort by 1%.
So far, this is not a network paper: it’s just a purely statistical
observation. It is when trying to explain such phenomena that you
find networks everywhere4,5,6. Networks are a necessary ingredient
to explain why an additional node enriches the network in a non
linear way. Humans have limited resources, so they can only interact
with what they can access. In network terms, these are the other
nodes at a maximum distance l from them. Every time you add a
neighbor with new connections, lots of new nodes will get closer to
you, some closer than l.
Consider Figure 52.2 as an example. Let’s assume that node u is
selling something, and it has a range: it can only serve up until its
neighbors’ neighbors. Its original productivity is then 10. Then, node
v appears, and it connects to u. If v’s contribution were to be linear,
u’s productivity would go up to 11. But v has other neighbors of its
own, neighbors that were previously unreachable by u, as they were
at distance l = 3. Thus, u’s productivity jumps to 15!
This is a sort of combinatorial effect, where each node adds a

<!-- p.759 -->
network science applications
759
u
(a)
v
u
(b)
Figure 52.2: An explanation
of non-linear node addition
contribution. The node color
encodes the reachability of a
node from u: red = unreachable,
green = reachable.
7 Hyejin Youn, Deborah Strumsky,
Luis MA Bettencourt, and José Lobo.
Invention as a combinatorial process:
evidence from us patents. Journal of The
Royal Society Interface, 12(106):20150272,
2015
8 Lars Backstrom, Cynthia Dwork,
and Jon Kleinberg. Wherefore art
thou r3579x?: anonymized social net-
works, hidden patterns, and structural
steganography. In Proceedings of the 16th
international conference on World Wide
Web, pages 181–190. ACM, 2007
9 Latanya Sweeney. k-anonymity: A
model for protecting privacy. Interna-
tional Journal of Uncertainty, Fuzziness
and Knowledge-Based Systems, 10(05):
557–570, 2002
10 Shirin Nilizadeh, Apu Kapadia, and
Yong-Yeol Ahn. Community-enhanced
de-anonymization of online social
networks. In Proceedings of the 2014
acm sigsac conference on computer and
communications security, pages 537–548,
2014
11 Elena Zheleva and Lise Getoor. To join
or not to join: the illusion of privacy in
social networks with mixed public and
private user profiles. In Proceedings of
the 18th international conference on World
wide web, pages 531–540, 2009
12 David Garcia. Leaking privacy
and shadow profiles in online social
networks. Science advances, 3(8):e1701172,
2017
new factor you can use and recombine with all the factors that were
already present so far. This is easy to see especially in patents data7.
Every time someone makes a new invention, that new invention
can be combined with all the previous inventions to create a new
one, and so on at infinity. Thus, the knowledge added by a new
invention potentially multiplies itself with the previously accumulated
knowledge, rather than just adding to it.
52.2
Anonymity in the Age of Social Networks
We live in troubling times when it comes to our privacy. Large or-
ganizations have an interest in gathering information about each
individual, whether they do it for surveillance – as highlighted by
Snowden’s leaks –, or for profit – Facebook tracking is ubiquitous,
but by no mean the exception in the private sector. The problem
is that the simple usage of technology spreads an uncontrollable
amount of information about us: the simple sequences of queries
you ask a search engine might be enough to identify you8, and the
combination of few elementary demographic pieces of data can
de-anonymize 80% of people9.
If that worries you, consider that queries and demographics are
simple unconnected data. When you talk about interconnected
information, the problem is much worse. Consider what you see
in Figure 52.3. The node 1 in the center of this network might be
you. If an attacker has identified some of your connections, they
can say a lot about you10: the only node in this network that has
exactly {2, 3, 4, 5} as the set of their friends. They might not be able to
know your name, but under the assumption of homophily (Chapter
30) they could infer what you like, your sexual orientation, and
maybe even health issues. This is not solved by making your profile
private11. Even not having a profile at all on social media won’t make
you safe: a platform can create a shadow profile of you12.
