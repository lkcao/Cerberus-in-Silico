# VI Spreading Processes > Catastrophic Failures > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 324-325. Cite as [Atlas/170_summary.md p.N].

<!-- p.324 -->
324
the atlas for the aspiring network scientist
|R|
% nodes in LCC
Gn,p
α = 3
α = 2.7
α = 2.3
Figure 22.12: The relationship
between the degree exponent α
of coupled power law networks
and the fraction of nodes in R
state (x axis) needed to destroy
the GCC (shades of red). In
blue the equivalent plot for
coupled random Gn,p graphs.
15 Xuqing Huang, Jianxi Gao, Sergey V
Buldyrev, Shlomo Havlin, and H Eu-
gene Stanley. Robustness of interdepen-
dent networks under targeted attack.
Physical Review E, 83(6):065101, 2011b
16 Rebekka Burkholz, Matt V Leduc,
Antonios Garas, and Frank Schweitzer.
Systemic risk in multiplex networks
with asymmetric coupling and thresh-
old feedback. Physica D: Nonlinear
Phenomena, 323:64–72, 2016b
17 Charles D Brummitt, Raissa M
D’Souza, and Elizabeth A Leicht.
Suppressing cascades of load in inter-
dependent networks. Proceedings of the
National Academy of Sciences, 109(12):
E680–E689, 2012
18 Rebekka Burkholz, Antonios Garas,
and Frank Schweitzer. How damage
diversification can reduce systemic risk.
Physical Review E, 93(4):042313, 2016a
19 Byungjoon Min, Su Do Yi, Kyu-Min
Lee, and K-I Goh. Network robustness
of multiplex networks with interlayer
degree correlations. Physical Review E, 89
(4):042811, 2014
20 Roni Parshani, Celine Rozenblat,
Daniele Ietri, Cesar Ducruet, and
Shlomo Havlin. Inter-similarity between
coupled networks. EPL (Europhysics
Letters), 92(6):68002, 2011
21 Saulo DS Reis, Yanqing Hu, Andrés
Babino, José S Andrade Jr, Santiago
Canals, Mariano Sigman, and Hernán A
Makse. Avoiding catastrophic failure in
correlated networks of networks. Nature
Physics, 10(10):762, 2014
graphs, contrarily to what was the case before.
Figure 22.12 shows a schema of fragility for different coupled
network topologies. Moving from random failures to targeted attacks
still makes interdependency bad: failures will spread more easily
than in isolated networks15.
Fixing this issue is not easy. First, one needs to estimate the
propensity of the network to run the risk of failure. This has been
done in two-layer multiplex networks16. One would think that the
best thing to do is to create more connections between nodes, to
prevent breaking down in multiple components. However that’s
not a trivial operation, as these networks are embedded in a real
geographical space, where creating new power lines might not be
possible. However, there are also theoretical concerns that show how
more connections could render the network more fragile, as it would
give the cascade more possible pathways to generate a critical fail-
ure17. A better strategy involves so-called “damage diversification”:
mitigating the impact of the failure of a high degree node18.
Note that we assumed that power law networks are randomly
coupled: hubs in one layer will pick a random node to couple to in
the other layer. As a consequence, they’ll likely to pick a low degree
node. Other papers study the effect of degree correlations in inter-
layer coupling19: what if hubs in one layer tend to connect to hubs in
the other layer? If such correlations were perfect, we’d obtain again
the robustness of power law networks to random failures. These
correlations are luckily observed in real world systems20,21, showing
how they’re not as fragile as one might fear. Phew.
22.5
Summary
1. Gn,p networks are fragile to random failures: beyond a critical
number of removed nodes the giant connected component will
disappear. Networks with skewed degree distributions are instead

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
