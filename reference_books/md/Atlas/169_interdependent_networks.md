# VI Spreading Processes > Catastrophic Failures > Interdependent Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 322-324. Cite as [Atlas/169_interdependent_networks.md p.N].

<!-- p.322 -->
322
the atlas for the aspiring network scientist
13 Jianxi Gao, Sergey V Buldyrev,
H Eugene Stanley, and Shlomo Havlin.
Networks formed from interdependent
networks. Nature physics, 8(1):40, 2012
14 Sergey V Buldyrev, Roni Parshani,
Gerald Paul, H Eugene Stanley, and
Shlomo Havlin. Catastrophic cascade
of failures in interdependent networks.
Nature, 464(7291):1025, 2010
Quick show of hands: how many of you expect the size of a failure
cascade to be a power law? Good, good: by now you learned that
every goddamn thing in this book distributes broadly. The exponent
of the cascade size is also related to the α exponent of your degree
distribution. With a power degree exponent α > 3, networks behave
like Gn,p graphs, but for α < 3 then the cascade size will grow with
exponent α/(α −1).
22.4
Interdependent Networks
There is an additional thing you have to consider when describing
cascading failures in real world structures. So far, we have considered
our networks as living in isolation. A failure in the power grid propa-
gates only through the power grid. In our interconnected world that
is not the case. In fact, once you realize how fragile networked sys-
tems can be, why would you rely on such systems without additional
fail-safes? For instance, you might want to control what’s happening
on a power grid with an automatic computerized controller, so that it
can try to isolate the failure and prevent it from propagation.
How are you going to do that with a single computer? You need
a network of terminals close to the action. How are you going to
provide the power they need? Through the power grid itself. So
now you have two interdependent networks: the power grid needs
computers to work and the computers need power to work. Interde-
pendent networks don’t behave like isolated networks13. Researchers
have studied propagating failures in such interdependent systems
and found out that even if the two networks are resilient to random fail-
ures in isolation, the inter-dependencies cause them to be fragile to failures
propagating back and forth between them14. Ouch.
You model this problem using multilayer networks (Section 7.2).
Figure 22.10 shows an example. The blue layer represents the power
stations and the green layer represents the computers. A power
station needs the coupled computer to work and vice versa. The net-
work can work via connected components in both layers: if nodes get
isolated in one layer, the nodes on the other layer coupled to different
components get disconnected. A power station needs to know the sta-
tuses of its neighboring stations: if they are on a different computer
component it cannot know it, so their links deactivate.
If a node in one layer fails (Figure 22.11(a)) it breaks its connec-
tions and causes its coupled node to lose its connections too. Now
we have multiple connected components in one layer, so the links
in the other layer going across components start to fail as well (Fig-
ure 22.11(b)). These failures propagate in a chain reaction until we
end up in a situation where practically every node in both layers is

<!-- p.323 -->
catastrophic failures
323
Figure 22.10: A multilayer
network representing inter-
dependencies between two
layers: the nodes in one layer
depend on the nodes on the
other layer connected to them
via an inter-layer coupling.
X
X
(a) t = 1
X
X
(b) t = 2
X
X
(c) t = 3
Figure 22.11: Propagating
failures in interdependent
networks. The purple cross
shows the original failing nodes.
At each time step, nodes de-
pending on nodes in different
components lose their connec-
tions (indicated by a faded edge
color).
isolated, and the network almost completely failed (Figure 22.11(c)).
When describing failures in single layer networks, we asked
ourselves what’s the value of |R| such that the network breaks down.
In other words: what’s the fraction of initially failing nodes that
will make the GCC disappear. We can ask the same question here,
realizing that, in interdependent networks, this |R| value is much
lower than the corresponding one for single layer networks. In fact,
if you were to calculate the critical |R| value for each layer separately you
would obtain a result much higher than the one for the interdependent
network as a whole. Meaning that, if you were to analyze the layers
independently, you’d grossly underestimate the risk of a catastrophic
failure propagating through the entire network.
Remember when, in Section 22.1, I said that networks with a heavy
tail in their degree distribution are particularly robust to random
failures? The reason was that large hubs keep the network together
and there are very few of them, so it’s unlikely to pick them up at
random. Well... In two interdependent networks it is likely that
hubs in one layer will couple to nodes with a lower degree in the
other. Guess what: that makes coupled power law networks fragile
to random failures. In fact, they’re more fragile than random Gn,p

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
