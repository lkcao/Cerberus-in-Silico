# IX Mesoscale > Homophily > Social Contagion

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 437-440. Cite as [Atlas/232_social_contagion.md p.N].

<!-- p.437 -->
homophily
437
26 Kristina Lerman, Xiaoran Yan, and
Xin-Zeng Wu. The" majority illusion" in
social networks. PloS one, 11(2):e0147617,
2016
30.4
Social Contagion
Homophily can lead to a surprising number of counter-intuitive
social dynamics. This section is intimately linked with Part VI, where
we looked at spreading events in networks. Here, we explore some
more social explanations behind behavioral change in networks,
mostly fueled by the right combination of homophily and heterophily
(the love of the different).
Figure 30.8: A dating network.
The node color encodes the
gender (red = female, blue =
male).
What’s heterophily? Some things in social networks are very dis-
assortative. For instance, consider sexual partners. When looking
at some attributes, it is a network driven by homophily: people try
to find mates with similar characteristics. They like the same music,
movies, food. On the other hand, other attributes are very disassor-
tative, for instance gender. Notwithstanding notable exceptions, the
majority of edges in this network are between unlike genders – as
Figure 30.8 shows.
If we live in a network governed by homophily, we know that
connections are driven by the characteristics of the nodes. In some
cases that is the only possible explanation. For instance, race is given:
one cannot change their race and race homophily means that one’s
race influences which social connections are more or less likely to be
established.
But consider the other side of the coin: if we observe a strong
homophily, it could be because our social connections are influencing
us into adopting behaviors we would not otherwise. For instance,
drug use. One can decide whether to use drugs, and will be more
likely to do so if the majority of their friends are drug users. It turns
out that the right network topology can create an illusion of majority.
Even if the majority of people do not use drugs, we can draw a
network in which everybody thinks that the opposite is true26!
You can look at Figure 30.9 to see an example of this counter
intuitive result. Or, you can play a simple game showing how to
build networks fooling people into thinking everybody is binge-

<!-- p.438 -->
438
the atlas for the aspiring network scientist
Figure 30.9: The majority illu-
sion in a toy network. Nodes
in red are drug users, nodes in
green are not. For every node,
its neighbors include a majority
of drug users.
27 http://ncase.me/crowds-prototype/
28 Nicholas A Christakis and James H
Fowler. The spread of obesity in a
large social network over 32 years.
New England journal of medicine, 357(4):
370–379, 2007
29 Nicholas A Christakis and James H
Fowler. The collective dynamics of
smoking in a large social network. New
England journal of medicine, 358(21):
2249–2258, 2008
30 Lada A Adamic and Natalie Glance.
The political blogosphere and the
2004 us election: divided they blog.
In Proceedings of the 3rd international
workshop on Link discovery, pages 36–43.
ACM, 2005
drinking27.
Since humans are social animals and tend to succumb to peer
pressure, homophily can be a channel for behavioral changes. In a
health study, researchers looked at health indicators from thousands
of people in a community over 32 years. They saw that behavior
and health risks that should not be contagious actually are. For
instance obesity: if you have an obese friend, the likelihood of you
becoming obese increases by 57% in the short term28. This is like the
Susceptible-Infected epidemic models we saw, even if obesity is not a
biological virus. It is rather a social type of virus.
Same with smoking, although in this case it worked the opposite:
people were quitting in droves29. This is due to social pressure and
homophily: a behavior you might not adopt by yourself is brokered
by your social circle, which you trust because it is made by people
like you – it speaks to your identity.
Figure 30.10: The network of
political blogs. Each node is a
blog. Node’s color encodes its
political leaning (blue = demo-
crat, red = republican). Two
nodes are connected if either
blog links to the other.
Another paper shows strong homophily in political blogs30. In
Figure 30.10 we see a visualization of how people writing online
about politics connect to each other. A common political vision is the
clear driving force behind the creation of an hyperlink from one blog
to another.

<!-- p.439 -->
homophily
439
31 https://ncase.me/polygons/
32 Ciro Cattuto, Wouter Van den Broeck,
Alain Barrat, Vittoria Colizza, Jean-
François Pinton, and Alessandro
Vespignani. Dynamics of person-to-
person interactions from distributed
rfid sensor networks. PloS one, 5(7), 2010
33 Michela Del Vicario, Antonio Scala,
Guido Caldarelli, H Eugene Stanley,
and Walter Quattrociocchi. Modeling
confirmation bias and polarization.
Scientific reports, 7:40391, 2017
34 Michela Del Vicario, Alessandro Bessi,
Fabiana Zollo, Fabio Petroni, Antonio
Scala, Guido Caldarelli, H Eugene
Stanley, and Walter Quattrociocchi. The
spreading of misinformation online.
PNAS, 113(3):554–559, 2016a
35 Michela Del Vicario, Gianna Vivaldo,
Alessandro Bessi, Fabiana Zollo,
Antonio Scala, Guido Caldarelli,
and Walter Quattrociocchi. Echo
chambers: Emotional contagion and
group polarization on facebook. Scientific
reports, 6:37825, 2016b
36 Eytan Bakshy, Solomon Messing,
and Lada A Adamic. Exposure to
ideologically diverse news and opinion
on facebook. Science, 348(6239):1130–
1132, 2015
37 Chengcheng Shao, Giovanni Luca
Ciampaglia, Onur Varol, Alessandro
Flammini, and Filippo Menczer. The
spread of fake news by social bots. arXiv,
pages 96–104, 2017
38 Emilio Ferrara, Onur Varol, Clayton
Davis, Filippo Menczer, and Alessandro
Flammini. The rise of social bots.
Communications of the ACM, 59(7):
96–104, 2016
Homophily arises very strongly even with mild preferences. One
classical example is segregation. The famous “Parable of Polygons31”
starts from a simple assumption: people want to live with at least
some similar people next to them. Even if they do not seek a majority
of alike neighbors the end result is very clustered. Try to make an
experiment and set the threshold to 40%, which means that people
are happy being in the minority. You’ll still end up with segrega-
tion. There’s no network in this interactive example, but one could
easily introduce one by allowing nodes to rewire their friendship
preferences according to the same rules. Experiments building rela-
tion graphs via RFID tags show that these dynamics may shape the
topology of networks of face-to-face interactions32.
(a)
(b)
(c)
(d)
Figure 30.11: Homophily driv-
ing echo chambers. Science-
oriented people (in red) rescind
connections from conspir-
acy theorists (green) creating
communities which have no
possibility of communicating.
We are venturing now in new territory. So far we have seen ho-
mophily as a constructive force, meaning that people with similar
characteristics link to each other. But with segregation we’re doing
something different. We’re seeing homophily as a destructive force:
polygons are moving away if their expectation of uniformity isn’t met.
In network terms, people who are connected and discover differences
in their characteristics might decide to rescind their connection.
Recently, researchers have started investigating this effect: rather
than preferring to connect to similar strangers, we preferably rescind
connections from dissimilar friends. Suppose you’re on Facebook and
you share a lot of content on scientific topics. One of the members of
your community has outside connections, which could be convincing
them of something like anti-vaccination. This person starts sharing
anti-vax content, and the rest of the community is likely to rescind
its connections. Which ends up creating groups that cannot connect
any more people with different ideas, and thus reinforce each other
convictions without any debate33. Figure 30.11 shows a vignette of
this process.
This is particularly problematic, as there is a large body of re-
search showing how easy it is for misinformation to spread through
social media34 and how strong online echo chambers can be35,36. In
fact, a sufficiently determined single actor can magnify their impact
online, as the challenge in creating and operating difficult-to-detect
bot nets is easy to overcome37,38. There is suggestive research show-

<!-- p.440 -->
440
the atlas for the aspiring network scientist
39 Alessandro Bessi and Emilio Fer-
rara. Social bots distort the 2016 us
presidential election online discussion.
2016
ing how this might already have happened39.
30.5
Summary
1. Homophily or assortativity is the tendency of nodes in a network
to connect with nodes that are similar to them in some attribute.
For instance, people tend to be friends in a social network with
other people of similar age or same race.
2. A way to study this meso scale property is by creating ego net-
works: you pick one node as ego and then you create a network
view including only its neighbors and the connections among
them.
3. There are measures to estimate attribute assortativity, usually
interpreted as a correlation coefficient taking values from +1
(perfect assortativity) to −1 (perfect disassortatvitiy).
4. Disassortativity is the opposite of assortativity: nodes tend to
connect to other nodes with different attributes from their own.
For instance, the dating network tends to be disassortative by
gender.
5. Homophily interacts with network process. Links lowering ho-
mophily connect nodes with different attributes, which can favor
information spread (the “strength of weak ties”).
6. In other cases, nodes can be fooled into seeing a minority attribute
as always the majority option in their friends: the majority illusion.
30.6
Exercises
1. Load the network at http://www.networkatlas.eu/exercises/
30/1/data.txt and its corresponding node attributes at http:
//www.networkatlas.eu/exercises/30/1/nodes.txt. Iterate over
all ego networks for all nodes in the network, removing the ego
node. For each ego network, calculate the share of right-leaning
nodes. Then, calculate the average of such shares per node.
2. What is the assortativity of the leaning attribute?
3. What is the relative popularity of attribute values “right-leaning”
and “left-leaning”? Based on what you discovered in the first
exercise, would you say that there is a majority illusion in the
network?
