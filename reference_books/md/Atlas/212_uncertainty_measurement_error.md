# VIII The Hairball > Uncertainty & Measurement Error

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 395-396. Cite as [Atlas/212_uncertainty_measurement_error.md p.N].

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

<!-- p.396 -->
396
the atlas for the aspiring network scientist
6 Lise Getoor and Ashwin Machanava-
jjhala. Entity resolution: theory, practice
& open challenges. Proceedings of the
VLDB Endowment, 5(12):2018–2019, 2012
7 Shoshana J Wodak, Shuye Pu, James
Vlasblom, and Bertrand Seéraphin.
Challenges and rewards of interaction
proteomics. Molecular & Cellular
Proteomics, 8(1):3–18, 2009
8 Aaron Clauset and Cristopher Moore.
Accuracy and scaling phenomena in
internet mapping. Physical Review Letters,
94(1):018701, 2005
9 Peter V Marsden. Network data and
measurement. Annual review of sociology,
16(1):435–463, 1990
everybody using this network cites it. The fun thing about this graph
is that we actually don’t know whether it has 77 or 78 edges. The
bewildering thing about this graph is that almost no one even mentions
this problem!
I start the chapter with a few methods that model measurement
error to return a classical adjacency matrix, on which we can operate
with classical algorithms. The rest of the chapter, instead, deals with
probabilistic networks, structures whose edges have a probability of
existing. Then, we want to define techniques to extract various things
we care about – such as the degree distribution or the shortest paths
– from a network containing edges that we’re not certain they are
there.
To wrap up this introduction, let’s mention one obvious thing
someone might want to do when they know their networks are
affected by measurement error: to correct these errors! We’ll see
some techniques in this chapter, but in general one can use generic
algorithm to find missing edges (link prediction, in Chapter 23), to
throw away spurious edges (network backboning, in Chapter 27),
or to find node duplicates. In the latter case, we can use network
techniques to find such nodes, e.g. with node similarity (Section
15.2). However, you could also approach this task with non-network
techniques such as entity resolution6 – e.g. figuring out that two
nodes with different names “Sofia Coppola” and “Sophia Coppola”
are actually referring to the same entity. This is a natural language
processing task and therefore not of interest here.
28.1
Error Estimation & Correction
To be more concrete about errors in network, we can talk about
some specific cases in which we have certified experience of such
imperfections. For instance, there is a great deal of uncertainty when
it comes to detect interactions between proteins in living organisms7.
Some researchers have worked trying to reconstruct the physical
backbone of the Internet8, but as technology evolves this task gets
harder and harder. Finally, social networks are not immune to this
problem9: people might answer to surveys incorrectly – because their
memory is faulty –, and researchers can do it as well – as in the case
of Zachary.
Let’s organize all the ways in which measuring a network can go
wrong. I have a graphical representation in Figure 28.1 of what could
be happening.
• Missing nodes/edges: failing to report entities or connections
between them that should have been there. This can be considered
