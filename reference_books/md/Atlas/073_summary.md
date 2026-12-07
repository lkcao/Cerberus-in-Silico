# III Simple Properties > Degree > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 152-153. Cite as [Atlas/073_summary.md p.N].

<!-- p.152 -->
152
the atlas for the aspiring network scientist
exponential cutoff added to our master equation: p(k) ∼kαe−λk. The
exponential function is dominated by the power law function for low
values of k, but it becomes dominant for high values of k. See Figure
9.21(b) for an example.
Truncated power laws practically mean that “Getting the last
connections is hard”: the biggest superstar on Twitter has a lot of
followers, but relatively speaking they are not that many more as the
second biggest superstar on Twitter. Thus its degree is not as big as
we would expect. The main takeaway is that, in a truncated power
law, the hubs have lower degrees than we expect in a power law.
At the end of the day, it doesn’t matter too much if your network
has an exponential, lognormal or power law degree distribution. On
one thing the brotherhood of network scientists can agree: the vast
majority of networks have broad degree distributions, spanning mul-
tiple orders of magnitude. Most nodes have below-average degree
and hubs lie many standard deviations above the average. Even if
they are not power laws at all, that’s still pretty darn interesting.
9.5
Summary
1. The degree is the number of edges connected to a node and it’s
probably a node’s most important and basic feature. It tells us how
well connected and how structurally important the node is.
2. In more complex graph models (directed, weighted, bipartite,
multilayer), the degree measure becomes itself more complex. For
instance, in directed networks you have both in- and out-degree,
depending on the direction of the edge.
3. The degree distribution is a plot telling you how many nodes
have a specific degree value in the network, and it is one of the
network’s most important properties.
4. When plotting degree distributions, the standard choice is the
complement of the cumulative distribution, shown in a log-log
scale.
5. Many networks have a power law degree distribution, but rarely
this is a pure power law: it is often shifted or truncated. Fitting
a power law and finding the correct exponent is tricky and you
should not do it using a linear regression: you should use special-
ized tools.
6. Moreover, determining whether the degree follows a power law is
useful for modeling and theory, but it isn’t crucial empirically. The
interesting thing is that networks have broad and unequal degree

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
