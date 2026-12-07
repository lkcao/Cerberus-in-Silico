# X Communities > Multilayer Community Discovery > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 586-587. Cite as [Atlas/311_exercises.md p.N].

<!-- p.586 -->
586
the atlas for the aspiring network scientist
40.7
Exercises
1. Take the multilayer network at http://www.networkatlas.eu/
exercises/40/1/data.txt. The third column tells you in which
layer the edge appears. Flatten it twice: first with unweighted
edges and then with the count of the number of layers in which
the edge appears. Which flattening scheme returns a higher NMI
with the partition in http://www.networkatlas.eu/exercises/40/
1/nodes.txt? Use the asynchronous label percolation algorithm
(remember to pass the edge weight argument in the second case).
2. Using the same network, perform label percolation on each layer
separately. Build the |V| × |C| table, perform kMeans (setting k = 4)
on it to merge the communities. Does this return a higher NMI
when compared with the ground truth?
3. Calculate the redundancy of each community you found for the
previous exercises.

<!-- p.587 -->
Part XI
Graph Mining
