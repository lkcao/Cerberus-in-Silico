# IX Mesoscale > Homophily

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 430-433. Cite as [Atlas/228_homophily.md p.N].

<!-- p.430 -->
1 Miller McPherson, Lynn Smith-Lovin,
and James M Cook. Birds of a feather:
Homophily in social networks. Annual
review of sociology, 27(1):415–444, 2001
30
Homophily
“Mesoscale” is the term we use to indicate network analyses that
operate at the level that lies in between the global and the local one.
At the global level, we have analyses that sum up the topological
characteristics of a network with a single number. For instance, the
exponent of the degree distribution, the global clustering coefficient,
or the diameter. At the local level, we sum up individual node char-
acteristics with a single number. They can be its degree, its local
clustering coefficient, or closeness centrality.
At the mesoscale we want to describe groups of nodes. How do
they relate to each other? How does their local neighborhood look
like? There are many different meso-level analyses you can perform.
This part of the book groups almost all of them together, leaving one
out: community discovery. Community discovery is, by far, the most
popular meso-level analysis of complex networks. Given its size, it
deserves a part on its own, which will be the next one. Here, we’re
talking about all the meso-rest.
We start with homophily: the love (philia) of the similar (homo).
“Birds of a feather flock together” is a popular way of saying. It
originates from the fact that many species of birds flock with in-
dividuals of their own kind and coordinate when moving around.
This phrase has been adopted in sociology to exemplify the con-
cept of homophily: people will tend to associate with people with
similar characteristics as their own. In a social network, homophily
implies that nodes establish edges among them if they have similar
attributes1. If you have a particular taste in movies, and there are two
potential friends, you are more likely to choose the one with similar
tastes as yours, because you have more things to talk about and have
less potential for conflict.
Many factors influence and favor homophily, and they are not
necessarily exclusively explained by individual preference: some-
times homophily is a property emerging from access. It’s not only
the fact that you don’t like the different, but rather that you cannot

<!-- p.431 -->
homophily
431
2 Juliette Stehlé, François Charbonnier,
Tristan Picard, Ciro Cattuto, and Alain
Barrat. Gender homophily from
spatial behavior in a primary school: a
sociometric study. Social Networks, 35(4):
604–613, 2013
3 Marta C González, Hans J Herrmann,
J Kertész, and Tamás Vicsek. Commu-
nity structure and ethnic preferences in
school friendship networks. Physica A,
379(1):307–316, 2007
4 Kara Joyner and Grace Kao. School
racial composition and adolescent racial
homophily. Social science quarterly, pages
810–825, 2000
5 Elizabeth Aura McClintock. When does
race matter? race, sex, and dating at an
elite university. Journal of Marriage and
Family, 72(1):45–72, 2010
6 Kelly Raley, Megan Sweeney, and
Danielle Wondra. The growing racial
and ethnic divide in us marriage
patterns. Future of children, 25(2):89, 2015
access the different. In other words, homophily is not only the result
of our preferences, but also of social constructs. That is why the term
“homophily” is problematic, and we use it only because of historic
reasons.
Space
Time
Similarity
Figure 30.1: Some examples
of homophily driven by spa-
tial, temporal, and attribute
similarity.
With that said, let me go through a carousel of examples of ho-
mophily, some of which I represent in Figure 30.1. There are so many
observed examples in real world social networks that I have to push
their references down to the next page otherwise my Latex won’t
compile. So have a picture of my cat Ferris. He is, incidentally, a
great example of homophily, in that he hates everything that is not
himself.
Figure 30.2: My cat Ferris. In
the picture, I color in orange the
parts of the cat that are orange.
First, gender2 and race3 are glaring examples. School children are
more likely to make friends with people sharing their gender or race4.
We observe this in adults too: in marriage ties it is so overwhelmingly
likely to date5 or marry6 someone of the same race that sociologists

<!-- p.432 -->
432
the atlas for the aspiring network scientist
7 Yuexin Jiang, Daniel I Bolnick, and
Mark Kirkpatrick. Assortative mating in
animals. The American Naturalist, 181(6):
E125–E138, 2013
8 Salvatore Scellato, Anastasios Noulas,
Renaud Lambiotte, and Cecilia Mascolo.
Socio-spatial properties of online
location-based social networks. In
ICWSM, 2011
9 Kerstin Sailer and Ian McCulloh.
Social networks and spatial configura-
tion—how office layouts drive social
interaction. Social networks, 34(1):47–58,
2012
10 Ling Heng Wong, Philippa Pattison,
and Garry Robins. A spatial model for
social networks. Physica A, 360(1):99–120,
2006
11 Dashun Wang, Dino Pedreschi,
Chaoming Song, Fosca Giannotti, and
Albert-Laszlo Barabasi. Human mobility,
social ties, and link prediction. In
SIGKDD, pages 1100–1108. Acm, 2011a
12 Jameson L Toole, Carlos Herrera-
Yaqüe, Christian M Schneider, and
Marta C González. Coupling human
mobility and social ties. Royal Society
Interface, 12(105):20141128, 2015
13 Eunjoon Cho, Seth A Myers, and Jure
Leskovec. Friendship and mobility:
user movement in location-based social
networks. In SIGKDD, pages 1082–1090.
ACM, 2011
14 Jukka-Pekka Onnela, Samuel
Arbesman, Marta C González, Albert-
László Barabási, and Nicholas A
Christakis. Geographic constraints on
social network groups. PLoS one, 6(4):
e16939, 2011
15 Michele Coscia and Ricardo Haus-
mann. Evidence that calls-based and
mobility networks are isomorphic. PloS
one, 10(12):e0145091, 2015
16 Pierre Deville, Chaoming Song,
Nathan Eagle, Vincent D Blondel,
Albert-László Barabási, and Dashun
Wang. Scaling identity connects human
mobility and social interactions. PNAS,
113(26):7047–7052, 2016
don’t study this fact any more because it’s so boringly obvious. In
this, we’re truly similar to other animals we often look down to7.
Rather than asking whether romantic ties show homophily, it’s
more interesting to use the degree of homophily of romantic ties to
compare societies.
In Figure 30.3 you see an example of mixed marriage in the United
States. To that diagonally dominated matrix, you have to add the
consideration that the United States is probably one of the most
diverse countries in the world. Imagine how this would look like
elsewhere!
Figure 30.3: The mixing ma-
trix of interracial marriage in
the US: share of husbands per
race with a wife of a given race
(Census Bureau).
Another example is spatial homophily: living in the same place
makes it easier to have stronger connections, a factor that overcomes
other correlates such as race8,9,10. A sub-type of spatial homophily
is mobility homophily: going to the same places influences the
likelihood of connecting socially11,12. The reverse is also true – as it
might seem obvious –: being friends increases the likelihood to go
to the same places13. The connection between geographical space
and social space is very strong, showing how, even in presence of
(almost) limitless communication ranges, social ties still decay with
distance14,15,16.
Another factor of homophily is time, meaning that being in the
same age range favors connections. Think about school friends: 38%
of a person’s friends are within a 2-year age gap – this figure comes
from McPherson’s paper.
In the rest of the chapter we are going to explore some techniques
to study the mesoscale, such as the usage of ego networks. We’re
going to quantify homophily and see some of the consequences in
network dynamics.

<!-- p.433 -->
homophily
433
17 Nick Crossley, Elisa Bellotti, Gemma
Edwards, Martin G Everett, Johan
Koskinen, and Mark Tranmer. Social
network analysis for ego-nets: Social
network analysis for actor-centred networks.
Sage, 2015
18 Stephen P Borgatti, Ajay Mehra,
Daniel J Brass, and Giuseppe Labianca.
Network analysis in the social sciences.
science, 323(5916):892–895, 2009
19 Jure Leskovec and Julian J Mcauley.
Learning to discover social circles in
ego networks. In Advances in neural
information processing systems, pages
539–547, 2012
20 Stephen P Borgatti, Candace Jones,
and Martin G Everett. Network
measures of social capital. Connections,
21(2):27–36, 1998
30.1
Ego Networks
Ego networks are a common technique to explore the meso-level
around a node17. “Ego” in Latin means “I”, the self. An ego network
is a subset of a larger network. You first have to identify your “ego”:
the node on which the ego network is centered. Then, you select
all of its neighbors and the connections among them. The resulting
network formed by all the nodes and edges you selected is an ego
network. Figure 30.4 provides an example of this procedure.
(a)
(b)
Figure 30.4: The procedure to
extract an ego network from
a larger network. (a) We se-
lect the ego (in red) and all
its neighbors (in green). (b)
We create a view only using
red and green nodes, and all
connections among them.
Once you have an ego network, you can start investigating its
“global” properties such as the degree distribution or its homophily,
and these are not properties of the global network as a whole, but of
the local neighborhood of the ego, the ego network, which lives in
the mesoscale. Ego networks are frequently used in social network
analysis18,19, for instance to estimate a person’s social capital20.
A consequence of this procedure is that we know that an ego
node is connected to all nodes in its ego network. This is unfortunate
in some cases, depending on our analytic needs. For instance, all
ego networks have a single connected component and will have
a diameter of two. If those forced properties are undesirable, one
can extract an ego network and then remove the ego and all its
connections.
30.2
Quantifying Homophily
When it comes to homophily, we want to have an objective way to
quantify how much it is driving a network’s connections. This means
that the nodes connect to other nodes depending on the value of one
of their attributes. There are two possible scenarios. The attribute
driving the connections could be quantitative (e.g. age) or qualitative
(e.g. gender). When the attribute is quantitative, you can use the
