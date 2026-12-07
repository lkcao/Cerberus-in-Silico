# III Simple Properties > Degree > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 153-154. Cite as [Atlas/074_exercises.md p.N].

<!-- p.153 -->
degree
153
distributions. You can describe them with statistics that are easier
to get right than the tricky business of fitting power laws.
9.6
Exercises
1. Write the in- and out-degree sequence for the graph in Figure
9.3(a). Are there isolated nodes? Why? Why not?
2. Calculate the degree of the nodes for both node types in the
bipartite adjacency matrix from Figure 9.5(a). Find the isolated
node(s).
3. Write the degree sequence of the graph in Figure 9.7. First consid-
ering all layers at once, then separately for each layer.
4. Plot the degree distribution of the network at http://www.networkatlas.
eu/exercises/9/4/data.txt. Start from a plain degree distribu-
tion, then in log-log scale, finally plot the complement of the
cumulative distribution.
5. Estimate the power law exponent of the CCDF degree distribution
from the previous exercise. First by a linear regression on the log-
log plane, then by using the powerlaw package. Do they agree? Is
this a shifted power law? If so, what’s kmin? (Hint: powerlaw can
calculate this for you)
6. Find a way to fit the truncated power law of the network at http:
//www.networkatlas.eu/exercises/9/6/data.net. Hint: use the
scipy.optimize.curve_fit to fit an arbitrary function and use the
functional form I provide in the text.

<!-- p.154 -->
1 Reinhard Diestel. Graph theory. Springer
Publishing Company, Incorporated,
2018
10
Paths & Walks
So far, we adopted a static vision of a network. We have a structure
and we ask simple questions about the structure as it is. Does it
have directed edges? What’s the degree of the nodes? Those are
interesting questions, but a network really shines when you use it for
what it is for: exploring its connections.
To understand what I mean, let’s come back to the social network
example. Nodes are people and edges connect friends. Suppose
you want to send a message to a person you are not connected to.
Maybe you want to sell them a new shampoo. How do you do it?
Well, you could tell the message to a friend, and instruct them to pass
the message on. This means having a packet of information travel
through the network, exploiting its edges.
There are many ways to cross a network using its edges, depend-
ing on which restrictions you want to put on your exploration. I’m
going to define a few technical terms (following graph theory litera-
ture1) but, if you find it simpler, you can call all of them “paths” plus
a qualifier specifying what type of path it is. I’m going to present
both conventions and you simply use the one you find most natural –
as everybody does in network analysis.
The most basic way to explore a graph is by performing a walk,
or “path with repeating nodes”. A walk is a sequence of nodes with
the property that each node in the sequence is adjacent to the node
next to it. In a walk you’re not imposing any rule in your exploration.
You can go back and forth between the same two nodes by using the
same edge as many times as you want. The length of a walk is the
number of times you’re using the edges in your walk. If you use the
same edge n times, this will increase the walk’s length by n. Figure
10.1(a) shows an example of a walk of length 6 in a network.
In a walk the choice of the next edge to explore is yours. You can
have a slightly more constrained definition of a walk, where you
put rules to choose the next edge to traverse. For instance, in the
random walk you impose to make this choice completely at random.
