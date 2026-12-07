# VI Spreading Processes > Epidemics > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 297-297. Cite as [Atlas/156_summary.md p.N].

<!-- p.297 -->
epidemics
297
17 Chun-Hsien Li, Chiung-Chiou
Tsai, and Suh-Yuh Yang. Analysis of
epidemic spreading of an sirs model
in complex heterogeneous networks.
Communications in Nonlinear Science and
Numerical Simulation, 19(4):1042–1054,
2014
18 Yang Wang, Deepayan Chakrabarti,
Chenxi Wang, and Christos Faloutsos.
Epidemic spreading in real networks:
An eigenvalue viewpoint. In 22nd
International Symposium on Reliable
Distributed Systems, 2003. Proceedings.,
pages 25–34. IEEE, 2003
19 Rick Durrett. Some features of the
spread of epidemics and information
on a random graph. Proceedings of the
National Academy of Sciences, 2010
20 Claudio Castellano and Romualdo
Pastor-Satorras. Thresholds for epidemic
spreading in networks. Physical review
letters, 105(21):218701, 2010
can have an immune status M; relapsing to susceptibility in a SIRS
model after being removed17; and, of course, combining everything
together in a warm and fuzzy pile of states, in the MSEIRS model
(I wish I was kidding). As you might expect, the math becomes
fiendishly complicated and it’s just not worth delving into that for an
introductory chapter to network epidemics such as this one.
This chapter is also by necessity just a superficial sketch of net-
work epidemics. There’s plenty more research on endemic and
epidemic states and their relationship with network topology18,19,20
that you can check if you find the topic fascinating.
20.4
Summary
1. In simple contagion epidemics models, nodes are in specific states
given their exposure to the disease and can transition in different
states according to simple contact rules.
2. In SI models there are two states: Susceptible and Infected. Nodes
transition from S to I with a certain probability β if they have at
least an I neighbor.
3. All SI models end up with the entire network in the I state. β
determines how quickly this happens. Networks with a degree
distribution characterized by a low α exponent are infected more
quickly.
4. SIS models are like SI models, but nodes can transition back to S
state with a stochastic probability µ at each time step.
5. The λ = β/µ ratio determines whether the disease will be en-
demic or it will die out. In power law random networks, no matter
λ, the disease will always be endemic.
6. In SIR models, nodes in state I recover at a µ rate rather than
moving back to S. Eventually, all nodes will move to the R state,
and no disease can be endemic.
20.5
Exercises
1. Implement an SI model on the network at http://www.networkatlas.
eu/exercises/20/1/data.txt. Run it 10 times with different β val-
ues: 0.05, 0.1, and 0.2. For each run (in this and all following
questions) pick a random node and place it in the Infected state.
What’s the average time step in which each of those β infects 80%
of the network?
