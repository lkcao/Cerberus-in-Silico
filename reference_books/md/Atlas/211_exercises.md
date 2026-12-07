# VIII The Hairball > Network Backboning > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 394-395. Cite as [Atlas/211_exercises.md p.N].

<!-- p.394 -->
394
the atlas for the aspiring network scientist
3. In doubly stochastic backboning, you transform the adjacency ma-
trix in a doubly stochastic matrix (whose rows and columns sum
to one) to break the local edge correlations. Such transformation is
not always possible.
4. In high-salience skeleton, you calculate the short path tree for each
node and you re-weight the edges counting the number of trees
using them. Then you keep the most used edges. This is usually
computationally expensive.
5. In disparity filter and noise corrected, you create a null expecta-
tion of the edge weight and keep only the ones whose weight is
significantly higher than the expectation. This expectation is node-
centric in the disparity filter and edge-centric in noise-corrected.
27.8
Exercises
1. Plot the CCDF edge weight distribution of the network at http:
//www.networkatlas.eu/exercises/27/1/data.txt. Calculate its
average and standard deviation. NOTE: this is a directed graph!
2. What is the minimum statistically significant edge weight – the
one two standard deviations away from the average – of the previ-
ous network? How many edges would you keep if you were to set
that as the threshold?
3. Can you calculate the doubly stochastic adjacency matrix of
the network used in the previous exercise? Does the calculation
eventually converge? (Limit the normalization attempts to 1,000. If
by 1,000 normalizations you don’t have a doubly stochastic matrix,
the calculation didn’t converge)
4. How many edges would you keep if you were to return the dou-
bly stochastic backbone including all nodes in the network in a
single (weakly) connected component with the minimum number
of edges?

<!-- p.395 -->
1 Vilfredo Pareto. Manuale di economia
politica con una introduzione alla scienza
sociale, volume 13. Società editrice
libraria, 1919
2 Arun Advani and Bansi Malde.
Empirical methods for networks data:
Social effects, network formation and
measurement error. Technical report, IFS
Working Papers, 2014
3 Dan J Wang, Xiaolin Shi, Daniel A
McFarland, and Jure Leskovec. Mea-
surement error in network data: A
re-classification. Social Networks, 34(4):
396–409, 2012a
4 Tiago P Peixoto. Reconstructing
networks with unknown and heteroge-
neous errors. Physical Review X, 8(4):
041011, 2018
5 Wayne W Zachary. An information
flow model for conflict and fission in
small groups. Journal of anthropological
research, 33(4):452–473, 1977
28
Uncertainty & Measurement Error
To any person who has ever worked with real world data, it should
come as no surprise that datasets are often disappointing. They
contain glaring errors, incomprehensible omissions, and a number
of other issues that make them borderline useless if you don’t pour
hours of effort into fixing them. The infamous 80-20 rule1 that holds
for literally everything (including degree distributions, as we saw
in Section 9.4) will tell you that 80% of data science is just about
cleaning data, and only 20% about shiny and fun analysis techniques.
This obviously applies to network data as well. You’ll find edges in
your networks with incorrect weights and perhaps they shouldn’t
even be there, and you’ll have plenty of missing or unobserved
connections. And don’t take my word for it: there are some works
outside network science proper that also cite measurement error as
one of the many things you should think about when working with
networked data2.
Admittedly, techniques to clean network data would deserve an
entire book part but, frankly, there are surprisingly few techniques to
deal with this problem. In fact, a survey paper about measurement
error in network data3 points out that measurement error is routinely
considered only a problem about missing data, rather than the more
general framing as uncertainty. Network data cleaning is thus the
lovechild of network backboning and link prediction, but that’s a
rather barren marriage – as far as I know. In fact, one of the few
papers I know4 delivers the truth in a brutal and deadpan way: “[in
network analysis] the practice of ignoring measurement error is still
mainstream”. I hope this chapter will contribute to make things
change.
To give you an idea of the significance of the measurement error
blind spot in network science, consider the Zachary Karate Club
network. As I’ll explain in details in Section 53.4, everyone in our
field is madly in love with this toy example. The paper presenting
the network5 has been cited more than six thousand times – and not
