# XII Holistic Network Analysis > Graph Summarization > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 677-678. Cite as [Atlas/357_summary.md p.N].

<!-- p.677 -->
graph summarization
677
(a)
(b)
Figure 46.8: (a) An influence
graph. The edge color rep-
resents the path taken by an
hypothetical spreading event.
(b) The summary graph, includ-
ing only the edges used in the
spreading process.
the paths of influence you observe. You might realize that an edge
is never used to transport information, and thus you could remove
it from the structure without hampering your explanatory power.
Figure 46.8 shows an example of this.
46.5
Summary
1. Graph summarization is the task of reducing the size of your
graph so that you can facilitate different operations, such as analy-
sis, storage, data cleaning, and/or network visualization.
2. There are many ways to perform summarization. One is to do so
via aggregation: you find coherent modules in your network and
you collapse them into the same node, aggregating all incoming
and outgoing edges.
3. A second category is compression: you similarly try to aggregate
the graph, but this time you record your operation in a model.
The model also has to be encoded, and thus you have to find the
simplest possible model that best represents your original graph.
4. The third approach is simplification. This is especially relevant for
visualization: you want to simplify the graph so that motifs that
would clutter its representation are reduced and do not cross each
other.
5. Finally, you might have influence in mind: some process is spread-
ing on your network and you want to keep only the connections
that are most likely responsible for that process to percolate
through the nodes.
6. Making a summary of a chapter about summarization is delight-
fully meta and I’m having a hell of a good time.

<!-- p.678 -->
678
the atlas for the aspiring network scientist
46.6
Exercises
1. Perform label percolation community discovery on the network at
http://www.networkatlas.eu/exercises/46/1/data.txt. Use the
detected communities to summarize the graph via aggregation.
2. The table at http://www.networkatlas.eu/exercises/46/2/
diffusion.txt contains the information of which node (first
column) influenced which other node (second column). Use it
to summarize the graph by keeping only the edges used by the
spreading process.
3. Summarize the summary you generated answering question #1
with the data from question #2. Do you still obtain a connected
graph?
