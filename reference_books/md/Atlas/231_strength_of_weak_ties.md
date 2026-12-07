# IX Mesoscale > Homophily > Strength of Weak Ties

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 435-437. Cite as [Atlas/231_strength_of_weak_ties.md p.N].

<!-- p.435 -->
homophily
435
23 Mark S Granovetter. The strength
of weak ties. In Social networks, pages
347–367. Elsevier, 1977
24 Mark Granovetter. The strength of
weak ties: A network theory revisited.
1983
node with value i, and bi is the probability that an edge has as desti-
nation a node with value i. In an undirected network, the latter two
are equal: ai = bi. This formula takes values between −1 (perfect dis-
assortativity) and 1 (perfect assortativity: each attribute is a separate
component of the network).
r=
∑
i
eii−∑
i
aibi
1−∑
i
aibi
Fraction of edges 
connecting nodes 
with attribute 
equal to i
Fraction of edges 
ending to a node 
with attribute 
equal to i
((8/22)+(12/22))−((10/22)
2+(14/22)
2)
1−((10/22)
2+(14/22)
2)
~0.766
Figure 30.6: How to calculate
homophily using the formula in
the text.
In Figure 30.6 we have two values i: red and green. There are 22
edges in the graph: eight green-green edges – thus the probability
is 8/22 – and 12 red-red edges – thus the corresponding eii value is
12/22. Ten edges originate (or end) in a green node: ai = bi = 10/22;
and 14 originate (or end) in a red node: ai = bi = 14/22. The final
value of homophily is ∼0.766. This value is interpretable as a sort of
Pearson correlation coefficient, which means that 0.766 is pretty high.
30.3
Strength of Weak Ties
Is homophily a good thing? In some aspects yes. A person who is
surrounded by people with similar tastes and behaviors is happy.
But suppose this person is looking for a job. It is very difficult, in
presence of high homophily, for a message to arrive to the job seeker,
because she only has close ties who cannot broker to her new infor-
mation from the outside – assuming that the network has a strong
assortative community structure.
The ties that bind different communities with different people
are the so-called “weak ties” and they have been shown to be funda-
mental in the job market by Granovetter23,24. To put it simply: it’s
rarely your closest friends who make you find a job, but that far ac-
quaintance with whom you rarely speak, because your close friends
usually access the same information as you do and so cannot tell you
anything new. Figure 30.7 shows an example of the weak ties effect.
Note that Granovetter divides ties in three types: weak, strong,

<!-- p.436 -->
436
the atlas for the aspiring network scientist
Figure 30.7: An example of
strength of weak ties. The
green individual is part of a
different community and thus
only weakly linked with the
red community. However, by
being exposed to different infor-
mation, she can bring it to the
community she is not part of,
but connected to it via a weak
tie.
25 David Krackhardt, N Nohria, and
B Eccles. The strength of strong ties.
Networks in the knowledge economy, 82,
2003
and absent. The terminology should not fool you. In this case, we
are not referring to the edge’s weight (Section 6.3). This is rather
a categorical difference, more akin to multilayer networks (Section
7.2). A weak tie is established between individuals whose social
circles do not overlap much. A strong tie is the opposite: an edge
between nodes well embedded in the same community. The absent
tie is more of a construct in sociology, which lacks a well-defined
counterpart in network science. It can be considered as a potential
connection lurking in the background. For instance, there is an
absent tie between you and that neighbor you always say “hello” to
but never interact beyond that. You could consider an absent tie as
one of the most likely edges to appear next, if you were to perform a
classical link prediction (Part VII).
You can see now that you can have strong, weak, and absent ties
in an unweighted network. We can, of course, expect a correlation
between being a weak tie and having a low weight. However, we can
construct equally valid scenarios in which there is an anti-correlation
instead. For instance, we could weight the edges by their edge be-
tweenness centrality (Section 14.2). A weak tie must have a high edge
betweenness, because by definition it spans across communities and
thus all the shortest paths going from one community to the other
must pass through it.
Note that, notwithstanding their usefulness in favoring informa-
tion spread, weak ties are not the only game in town in a society. The
competing concept of the “strength of strong ties” shows that strong
ties are important as well. They are specifically useful in times of
uncertainty: “Strong ties constitute a base of trust that can reduce
resistance and provide comfort25”.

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
