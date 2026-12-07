# IX Mesoscale > Quantitative Assortativity > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 449-449. Cite as [Atlas/239_summary.md p.N].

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
