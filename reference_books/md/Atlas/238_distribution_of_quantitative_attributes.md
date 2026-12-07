# IX Mesoscale > Quantitative Assortativity > Distribution of Quantitative Attributes

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 447-449. Cite as [Atlas/238_distribution_of_quantitative_attributes.md p.N].

<!-- p.447 -->
quantitative assortativity
447
16 Scott L Feld. Why your friends have
more friends than you do. American
Journal of Sociology, 96(6):1464–1477,
1991
17 Ezra W Zuckerman and John T Jost.
What makes you think you’re so pop-
ular? self-evaluation maintenance and
the subjective side of the" friendship
paradox". Social Psychology Quarterly,
pages 207–223, 2001
18 Mauro Barone and Michele Coscia.
Birds of a feather scam together: Trust-
worthiness homophily in a business
network. Social Networks, 54:228 – 237,
2018. ISSN 0378-8733
popular than you16,17! This means that, for the average node, its
degree is lower than the average degree of their neighbors. This is
actually pretty obvious once you think about it: a node with degree
k appears in k other nodes’ averages, and hence is “over-counted”
by an amount equal to how much larger it is than the network’s
mean degree. A high degree node appears in many more node
neighborhoods than does a low degree node, and hence it skews
many local averages. The only way to escape such paradox is by
having a network whose degree distributes mostly regularly: for
instance small-world networks (Section 17.2) are usually immune to
the friendship paradox because most nodes have the same degree
(the probability of rewiring is low).
The friendship paradox sounds pretty depressing, but we actually
already made use of it in a rather uplifting scenario. The effective
“vaccinate-a-friend” scheme I discussed in Section 21.3 is nothing else
than a practical application of this network property.
31.3
Distribution of Quantitative Attributes
Quantitative assortativity does not stop at the degree. There are
examples of papers analyzing quantitative attributes discovering all
sort of interesting phenomena. I’m going to give you one example I
know well, as it came from a paper I wrote18.
In the paper, I analyze a business to business network, connecting
businesses if they are customers or suppliers of each other. Each
edge is a B2B transaction and both businesses have to report it, as
Figure 31.7 shows. Thus, if they report a different amount, we know
someone is lying. I create a measure of trustworthiness, which is
the average value of mismatch a business has, weighted by how
trustworthy its neighbors are.
100
9 0
100
8 0
Figure 31.7: The data model
of the business to business net-
work. The edge color tells corre-
sponds to the node making the
claim about the transaction. For
instance, the green node reports
selling 90 to the red node and
buying 80 back.
This trustworthiness score is a quantitative attribute. It is strongly
correlated with the likelihood that the business was in fact cheating
on their taxes, as I have information whether the audited businesses
were fined and, if they were, how much they had to pay.
Simulations show that, with this correction, in a randomly wired

<!-- p.448 -->
448
the atlas for the aspiring network scientist
10-3
10-2
10-1
100
10-3
10-2
10-1
100
Avg Non-Neigh Trust Diff
Avg Neigh Trust Diff
 1
 10
 100
 1000
# Nodes
Figure 31.8: The average trust-
worthiness score difference
between neighbors (x axis) and
non-neighbors (y axis). The
blue line shows the identity,
and the point color the number
of nodes with the given value
combination.
19 Johan Bollen, Bruno Gonçalves,
Guangchen Ruan, and Huina Mao.
Happiness is assortative in online social
networks. Artificial life, 17(3):237–251,
2011
20 Johan Bollen, Bruno Gonçalves, Ingrid
van de Leemput, and Guangchen Ruan.
The happiness paradox: your friends
are happier than you. EPJ Data Science, 6
(1):4, 2017
21 Johan Bollen and Bruno Gonçalves.
Network happiness: How online social
interactions relate to our well being. In
Complex Spreading Phenomena in Social
Systems, pages 257–268. Springer, 2018
network the score should be disassortative. Instead, in the real ob-
served network, the score is assortative. Figure 31.8 shows the re-
lation: there are more nodes above the identity line than below – it
might appear that the opposite is true, but you need to take into ac-
count the color of the dots. Being above the identity line means that
the trust score difference between neighbors is lower than between
non-neighbors: a sign of assortativity.
Given the connection with the actual tax fines, the assortativity
analysis can make us conclude something tangible about business
connections. In this case, that fraudulent and untrustworthy busi-
nesses band together. If I know your customer/suppliers are scam-
mers, I should update my priors on whether you’re a scammer as
well.
A more famous example of quantitative attribute assortativity is
related to the friendship paradox that I just described in the previous
section, and it is ten times more enraging. We humans are social
animals. Notwithstanding introverted cavemen like myself, in general
our level of happiness is correlated with the number of friends we
have. In fact, just like the degree, happiness is assortative in social
networks: happy people tend to befriend each other19.
What I just stated is that more friends imply more happiness. And
the friendship paradox tells us that our friends have more friends
than us. Do I mean to tell that, like with friendship, there is also a
happiness paradox? Why, yes there is20. If you ask people about
their level of happiness in a social network, you will find out that the
average happiness level of one’s friends tends to be higher than their
own happiness level. That is probably why you think everyone is
having such a great time on social media. Everyone but you. It’s not
you, it’s the system. Luckily, the researchers behind this discovery
have a few guidelines on how to unplug from social media toxicity
and live a more fulfilling life21.
In general, everything that correlates with degree – be it happiness,

<!-- p.449 -->
quantitative assortativity
449
income, or tax fraud – will get its own paradox for free.
31.4
Summary
1. Assortativity works not only on qualitative, but also on quanti-
tative attributes. The most studied case is degree assortativity:
the tendency of high degree nodes to connect to other high de-
gree nodes (degree assortative) or to low degree nodes (degree
disassortative).
2. You can calculate degree assortativity – or any quantitative assorta-
tivity – by correlating the attribute values at the endpoints of each
edge. Alternatively, you can correlate a node’s attribute value with
the average of their neighbors.
3. Graph generators usually are unable to provide degree assortative
networks, but there are postprocessing techniques that can induce
either degree assortativity or degree disassortativity.
4. By a cruel mathematical property of degree distributions, social
systems are affected by the friendship paradox: the average person
has fewer friends than their friends on average.
5. Even crueler, since in social system happiness is usually correlated
with the number of friends a person has, the friendship paradox
also implies than the average person is less happy than their
friends on average. So it’s not just you.
31.5
Exercises
1. Draw the degree assortativity plots of the network at http://
www.networkatlas.eu/exercises/31/1/data.txt using the first
(edge-centric) and the second (node-centric) strategies explained
in Section 31.1. For best results, use logarithmic axes and color the
points proportionally to the logarithmic count of the observations
with the same values.
2. Calculate the degree assortativity of the network from the previ-
ous question using the first (edge-centric Pearson correlation) and
the second (node-centric power fit) strategies explained in Section
31.1.
3. Prove whether the network from the previous questions is affected
or not by the friendship paradox.
