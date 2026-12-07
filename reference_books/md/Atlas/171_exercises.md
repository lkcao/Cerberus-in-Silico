# VI Spreading Processes > Catastrophic Failures > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 325-326. Cite as [Atlas/171_exercises.md p.N].

<!-- p.325 -->
catastrophic failures
325
robust because they rely on few hubs which are unlikely to be
picked by random failures.
2. In targeted attacks we take down nodes from the most to least
connected. Power law random networks are very fragile and break
down quickly under this scenario.
3. When one node fails, all its load needs to be redistributed to non-
failing nodes. This can and will make the failure propagate on
the network in a cascade event which might end up bringing the
entire network down.
4. In interdependent networks we have a multilayer network whose
nodes in one layer are required for the functioning of nodes in
the others. Depending on the degree correlations among layers,
failures can propagate across layer and bring down power law
networks even under random accidents.
22.6
Exercises
1. Plot the number of nodes in the largest connected component
as you remove 2, 000 random nodes, one at a time, from the net-
work at http://www.networkatlas.eu/exercises/22/1/data.txt.
(Repeat 10 times and plot the average result)
2. Perform the same operation as the one from the previous exercise,
but for the network at http://www.networkatlas.eu/exercises/
22/2/data.txt. Can you tell which is the network with a power
law degree distribution and which is the Gn,p network?
3. Plot the number of nodes in the largest connected component
as you remove 2, 000 nodes, one at a time, in descending degree
order, from the networks used for the previous exercises. Does the
result confirm your answer to the previous question about which
network is of which type?
4. The network at http://www.networkatlas.eu/exercises/22/4/
data.txt has nodes metadata at http://www.networkatlas.eu/
exercises/22/4/node_metadata.txt, telling you the current load
and the maximum load. If the current load exceeds the maximum
load, the node will shut down and equally distribute all of its
current load to its neighbors. Some nodes have a current load
higher than their maximum load. Run the cascade failure and
report how many nodes are left standing once the cascade finishes.

<!-- p.326 -->
Part VII
Link prediction
