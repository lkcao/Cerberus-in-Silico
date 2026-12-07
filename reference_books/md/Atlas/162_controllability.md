# VI Spreading Processes > Complex Contagion > Controllability

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 310-311. Cite as [Atlas/162_controllability.md p.N].

<!-- p.310 -->
310
the atlas for the aspiring network scientist
Time
% Infected
100%
No intervention
With immunization
x%
Figure 21.9: The first criterion
of immunization success: the
share of infected nodes at the
end of the outbreak is lower
than 100% in a SI model.
Time
% Infected
100%
No intervention
With immunization
Figure 21.10: The second crite-
rion of immunization success:
temporary immunity can delay
propagation.
27 Yang-Yu Liu, Jean-Jacques Slotine,
and Albert-László Barabási. Controlla-
bility of complex networks. nature, 473
(7346):167, 2011
28 Jianxi Gao, Yang-Yu Liu, Raissa M
D’souza, and Albert-László Barabási.
Target control of complex networks.
Nature communications, 5(1):1–8, 2014
29 Gang Yan, Georgios Tsekenis, Baruch
Barzel, Jean-Jacques Slotine, Yang-
Yu Liu, and Albert-László Barabási.
Spectrum of controlling and observing
complex networks. Nature Physics, 11(9):
779–786, 2015
we delay its spread in the network. Thus the two scenarios are not
mutually exclusive.
Obviously, here I only assumed the perspective of limiting the
outbreak of a disease. If you’re in the viral marketing case you
can invert the perspective: your interventions wants to favor the
spread of the idea in the social network. In this case, the second
scenario makes more sense: even if the idea was bound to reach
everyone eventually, if it does so faster it can have great repercussion.
Think about the scenario of condom use to prevent HIV infections.
You want to convince as many people as fast as you can, even if
eventually your message was going to reach everybody anyway.
21.4
Controllability
A related problem is the classical scenario of the controllability of
complex networks27,28,29. Here the task is slightly different: nodes
can change their state freely and there can be an arbitrary number of
states in the network. What we want to ensure is that all – or most
– nodes in the network end up in the state we desire. To do so, we

<!-- p.311 -->
complex contagion
311
30 Ernest Bruce Lee and Lawrence
Markus. Foundations of optimal control
theory. Technical report, Minnesota
Univ Minneapolis Center For Control
Sciences, 1967
31 B Francis. A course in H 1 control theory.
Lectures notes in control and information
sciences, volume 88. Springer Verlag
Berlin, 1987
32 Jonathan D Power, Alexander L
Cohen, Steven M Nelson, Gagan S Wig,
Kelly Anne Barnes, Jessica A Church,
Alecia C Vogel, Timothy O Laumann,
Fran M Miezin, Bradley L Schlaggar,
et al. Functional network organization of
the human brain. Neuron, 72(4):665–678,
2011
need to identify driver nodes: the smallest possible subset of nodes
we have to manipulate so that they will influence the other nodes to
switch to the state we want them to assume.
There already is a branch of mathematics dedicated to figure out
how to control simple engineered or natural systems, unoriginally
named control theory30,31. However, we define complex systems
exactly on their nature of being difficult to predict, as their parts
interact with each other and thus let non-obvious properties and
behaviors emerge.
In complex systems, controllability is a bit more complicated.
Figure 21.11 shows a few simple examples. In Figure 21.11(a), a chain,
we only need to control the origin of the chain and the rest of the
system will fall into place. In Figure 21.11(b), somewhat surprisingly,
one needs to control at least two among the blue nodes besides the
hub in green to ensure control the system. One also needs to control
three of the four blue nodes in Figure 21.11(c). Unfortunately, the
mathematical details to reach this conclusion are beyond the scope of
this book, and I invite you to read the papers cited at the beginning
of this section if you’re interested in them.
(a)
(b)
(c)
Figure 21.11: Different control-
lability scenarios. The nodes
we’re forced to select as drivers
are in green, the ones we could
or could not choose are in
blue, the ones we don’t need as
drivers are in red. Similarly for
links, the links we need to have
to ensure controllability are
in green, the ones we could or
could not have are in gray, and
the ones we could remove from
the network without hampering
controllability are in red.
As you might expect from a complex network paper, the final con-
clusion is that sparse networks with a power law degree distribution
characterized by a low α exponents are extremely difficult to control:
they require a large number of driver nodes. In another twist going
against our intuition, driver nodes tend not to be hubs. You would
expect nodes connecting to the majority of the network to be natural
choices to control the system, yet it seems that peripheral nodes have
their role.
There are numerous applications of controllability in complex
systems, for instance in networks modeling the brain32.
21.5
Summary
1. In simple contagion at each timestep you have the same chance
of getting infected if you have one or more infected neighbors.
In complex contagion more infected neighbors reinforce the in-
