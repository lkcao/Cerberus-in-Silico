# IX Mesoscale > Homophily > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 440-441. Cite as [Atlas/234_exercises.md p.N].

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

<!-- p.441 -->
31
Quantitative Assortativity
In the previous chapter we talked about homophily, the love of the
similar. It is our tendency of liking the people who are similar to us:
similar race, similar places we hang around, similar movies we watch.
These are all qualitative attributes. In this chapter, we make the jump
towards quantitative homophily.
Many node attributes are quantitative: age, number of friends, etc.
We can still estimate the level of homophily in a network based on
these attributes. In this case, we perform a small change in terminol-
ogy. We use the term “assortativity” instead. This change is largely
arbitrary, but can help you in differentiating between the concepts.
Just like “(qualitative) homophily = (quantitative) assortativity”, we
have “(qualitative) heterophily = (quantitative) disassortativity”.
Shifting our attention to quantitative attributes means we can use
slightly different tools to estimate homophily, since there is a clear
sorting in the attribute values and an intuition of similarity. If two
nodes of values 1 and 2 connect, it is true that they have a different
attribute value, but it still counts more towards assortativity than, say,
connecting a node of value 1 to a node of value 100.
The set of possible quantitative attributes can be vast. For this
chapter, I’m going to focus mainly on one example, which is the most
studied case: the degree. However, don’t be fooled: any technique for
the estimation of degree assortativity can be employed to estimate
any other quantitative attribute’s assortativity. However, by focusing
on the degree, I can introduce other fun assortativity-related network
effects, such as the friendship paradox.
31.1
Degree Correlations
The degree is the most studied example of assortativity because it is
directly related to the edge creating process. In a degree-assortative
network we see that hubs connect preferentially to hubs, while
peripheral nodes connect preferentially to other peripheral nodes.
