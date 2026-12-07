# IX Mesoscale > Homophily > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 440-440. Cite as [Atlas/233_summary.md p.N].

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
