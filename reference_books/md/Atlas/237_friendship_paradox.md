# IX Mesoscale > Quantitative Assortativity > Friendship Paradox

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 446-447. Cite as [Atlas/237_friendship_paradox.md p.N].

<!-- p.446 -->
446
the atlas for the aspiring network scientist
cients: in-degree with in-degree, in-degree with out-degree (and vice
versa), and out-degree with out-degree.
Obviously, everything I wrote so far on degree assortativity also
applies to any other quantitative attribute you might have on your
nodes. For instance, if you have a social network, it applies to a
person’s age, height, weight, and so on. You can build the scatter-
grams and calculate the best fit to figure out if your social circle sort
themselves according to their height or income.
31.2
Friendship Paradox
You might want to make a double take on Figure 31.4, because it
contains a not-so-obvious but intriguing – and enraging – message.
In Figure 31.6 I focus on one of those assortativity plots, the one
about scientific collaborations. I add an additional line to the plot:
the identity line. This line runs through the part of the plane where
the x axis and the y axis have the same value.
Identity Line
I have fewer 
friends than my 
average neighbor
I have more 
friends than my 
average neighbor
Way more nodes here
than here
100
1
10
100
avg(kNu)
ku
Figure 31.6: The friendship
paradox. The plot shows a
node’s degree (x axis) against
the average degree of its neigh-
bors (y axis). The blue line
is the best fit, while the gray
line is the identity line. Nodes
above the identity line have
fewer friends than their friends’
average.
In other words, the identity line divides the space in two. Above
the identity line we have all the nodes for which, on average, the
neighbor degree is higher than the node’s degree. Below the identity
line it’s the opposite: the node’s degree is higher than the neighbors
degree.
At first glance, the situation seems balanced. There are as many
points above the identity line as there are below. However, remember
that we’re aggregating all nodes with the same degree value in a sin-
gle point. We know that the degree has a broad distribution, because
we visualized it for the co-authorship network before. Therefore,
there are way more nodes above the identity line than below.
That’s the friendship paradox: your friends are, on average, more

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
