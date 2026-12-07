# XII Holistic Network Analysis

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 667-668. Cite as [Atlas/351_xii_holistic_network_analysis.md p.N].

<!-- p.667 -->
Part XII
Holistic Network Analysis

<!-- p.668 -->
1 Yike Liu, Tara Safavi, Abhilash Dighe,
and Danai Koutra. Graph summa-
rization methods and applications: A
survey. ACM Computing Surveys (CSUR),
51(3):1–34, 2018b
2 Tomás Feder and Rajeev Motwani.
Clique partitions, graph compression
and speeding-up algorithms. Journal
of Computer and System Sciences, 51(2):
261–272, 1995
46
Graph Summarization
Graph summarization is a data mining class of algorithms that take
an input graph and reduce its size – summarizing it – returning a
smaller graph as an output. The output graph should respect the
salient characteristics of the input graph, so that analyses performed
on the output return results that can be used to reconstruct what the
whole input graph would return1.
There are many reasons why one would want to perform graph
summarization. The main ones are four:
• Algorithmic speedup: this is the classic motivation2. If your orig-
inal graph has, like Facebook, ∼109 nodes, even the most ele-
mentary algorithms will take a long time to run. This might be
a problem if, for instance, you want to perform online analysis
and return results in real time. If you manage to reduce the size of
your network to ∼106 nodes, this would buy you a lot of time and
reactivity.
• Storage facilitation: hard disks might be cheap nowadays, but
they ain’t free. Again using the Facebook example, it might not
be a problem storing ∼109 nodes, but if all those nodes perform
several activities per day, you might start to get into trouble. More-
over, you will have to hit some physical limits: even if you can
create a system with several petabytes of storage capability, if you
want to use those petabytes of data you have to move them around,
and all of a sudden the speed of light seems so slow.
• Noise reduction: noise creeps up inside your data at every twist
and turn. Storing and using your full network as it is measured
might not be a good idea. Graph summarization can help you
to smooth out the noise using information theoretic techniques,
reconstructing the underlying signal.
• Visualization: as we will see in Chapter 51, plotting a network is
hard and takes a lot of time. No one will ever visualize directly
