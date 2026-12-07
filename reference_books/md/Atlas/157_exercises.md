# VI Spreading Processes > Epidemics > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 297-299. Cite as [Atlas/157_exercises.md p.N].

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

<!-- p.298 -->
298
the atlas for the aspiring network scientist
2. Run the same SI model on the network at http://www.networkatlas.
eu/exercises/20/2/data.txt as well. One of the two networks is
a Gn,p graph while the other has a power law degree distribution.
Can you tell which is which by how much the disease takes to
infect 80% of the network for the same starting conditions used in
the previous question?
3. Extend your SI model to an SIS. With β = 0.2, run the model
with µ values of 0.05, 0.1, and 0.2 on both networks used in the
previous questions. Run the SIS model, with a random node as a
starting Infected set, for 100 steps and plot the share of nodes in
the Infected state. For which of these values and networks do you
have an endemic state? How big is the set of nodes in state I com-
pared to the number of nodes in the network? (Note, randomness
might affect your results. Run the experiment multiple times)
4. Extend your SI model to an SIR. With β = 0.2, run the model for
400 steps with µ values of 0.01, 0.02, and 0.04 and plot the share of
nodes in the Removed state for both the networks used in Q1 and
Q2. How quickly does it converge to a full R state network?

<!-- p.299 -->
21
Complex Contagion
You may or may not have noticed that, in the previous chapter, all
our models of epidemic contagion shared an assumption. Every time
a susceptible individual comes in contact with an infected individual,
they have a chance to become infected as well. If that doesn’t happen,
the healthy person is still in the susceptible pool. The next time step
represents a new occasion for them to contract the disease. And so
on, ad infinitum.
Without that assumption, the models wouldn’t be mathematically
tractable. For instance, if each node gets only one chance to be in-
fected, you can easily see how it is not given that a SI model would
eventually infect the entire network. In fact, it takes any β < 1 to
make that impossible. The first time you fail to infect somebody you
won’t get the chance to try again.
SI, SIS, and SIR models are useful and generated tons of great
insights. But this limitation allows them to model only rather specific
types of outbreak. We usually consider them models of simple
contagion. There are fundamentally two ways to make such models
more complex and realistic. They involve changing two things: (i) the
triggering mechanism, which is the condition regulating the S →I
transition, and (ii) the assumption that each individual gets infinite
chances to infect their neighbors.
We deal with the triggering mechanisms in Section 21.1 and
infection chances in Section 21.2. We also explore the possibilities of
interfering with the outbreak in Section 21.3, dedicated to epidemic
interventions.
21.1
Triggers
As I mentioned before, in the simple contagion we explored in Chap-
ter 20, one contact with an infected node is enough for you to have a
chance to be infected. The main difference between simple and com-
plex contagion is that, in the latter, you require reinforcement. You
