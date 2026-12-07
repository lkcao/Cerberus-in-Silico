# V Synthetic Graph Models > Evaluating Statistical Significance > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 283-285. Cite as [Atlas/150_exercises.md p.N].

<!-- p.283 -->
evaluating statistical significance
283
24 Tom Broekel, Pierre-Alexandre
Balland, Martijn Burger, and Frank van
Oort. Modeling knowledge networks
in economic geography: a discussion
of four methods. The annals of regional
science, 53(2):423–452, 2014
25 Michael Windzio. The network of
global migration 1990–2013: Using
ergms to test theories of migration
between countries. Social Networks, 53:
20–29, 2018
proportional to the size – in number of inhabitants – of the two coun-
tries, and inversely proportional to their distance. ERGMs allow you
to model more complex interdependencies25.
19.3
Summary
1. Network shuffling is a way to create a null version of your net-
work, by performing edge swapping. In edge swapping, you pick
two pairs of connected nodes and you rewire the edges to connect
nodes from the other pair.
2. Once you generate thousands of null versions of your network,
you can test a property of interest and obtain an indication of
how statistically significant your observation is, by counting the
number of standard deviations between the observation and the
null average.
3. In Exponential Random Graphs you use a series of characteristics
of the network of interest as a predictor of the presence of an edge
between two nodes.
4. Once you know the relationship between these parameters and
the presence of an edge, you can randomly extract graphs that are
likely results of such predictors.
5. There is a trade off between the number of parameters you can
use and the complexity of the extraction process. Many different
heuristics have been proposed to sample the space of all possible
ERGMs.
19.4
Exercises
1. Perform 1, 000 edge swaps, creating a null version of the network
in http://www.networkatlas.eu/exercises/19/1/data.txt. Make
sure you don’t create parallel edges. Calculate the Kolmogorov-
Smirnov distance between the two degree distributions. Can you
tell the difference?
2. Do you get larger KS distances if you perform 2, 000 swaps? Do
you get smaller KS distances if you perform 500?
3. Generate 50 Gn,m null versions of the network in http://www.
networkatlas.eu/exercises/19/3/data.txt, respecting the num-
ber of nodes and edges. Derive the number of standard deviations
between the observed values and the null average of clustering
and average path length. (Consider only the largest connected
component) Which of these two is statistically significant?

<!-- p.284 -->
284
the atlas for the aspiring network scientist
4. Repeat the experiment in the previous question, but now generate
50 Watts-Strogatz small world models, with the same number of
nodes as the original network and setting k = 16 and p = 0.1.

<!-- p.285 -->
Part VI
Spreading Processes
