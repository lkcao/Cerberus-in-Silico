# VI Spreading Processes > Complex Contagion > Interventions

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 308-310. Cite as [Atlas/161_interventions.md p.N].

<!-- p.308 -->
308
the atlas for the aspiring network scientist
21 Hao Ma, Haixuan Yang, Michael R
Lyu, and Irwin King. Mining social
networks using heat diffusion processes
for marketing candidates selection. In
Proceedings of the 17th ACM conference on
Information and knowledge management,
pages 233–242. ACM, 2008
22 Jure Leskovec, Lada A Adamic, and
Bernardo A Huberman. The dynamics
of viral marketing. ACM Transactions on
the Web (TWEB), 1(1):5, 2007a
23 https://github.com/
digitalepidemiologylab/VaxGame
24 Reuven Cohen, Shlomo Havlin,
and Daniel Ben-Avraham. Efficient
immunization strategies for computer
networks and populations. Physical
review letters, 91(24):247901, 2003
However, the fact that the first cascade happened faster is enough for
us to infer that it’s much more likely to end up being much larger
than the second, slower, one. I’m going to explore more in depth this
idea about memes spreading when talking about classical results in
network analysis in Chapter 52.
You can further complicate models by having competing ideas
spreding into the network. There are some people who are com-
plete enthusiasts about iPhones, while others really hate them. The
love/hate opinions are both competing to spread through the net-
work. You can see them, for instance, as a physical heating/cooling
process which will eventually make nodes converge to a given tem-
perature21. The classic survey of viral marketing applications of
network analysis22 is a good starting point for diving deeper into the
topics only skimmed in this section.
21.3
Interventions
Once we have a disease spreading through a social network, we
might be interested in using our knowledge to prevent people to
become sick. In practice, if this were a SIR model, we want to flip
some people directly from the S to the R state, without passing by
I. This is equivalent to vaccinate them and, if done properly, would
stop the epidemics in its tracks. You can try an online game with this
premise and see how much of a network you can save from an evil
disease23.
The first question is: who should we vaccinate? The answer is
rather obvious once you run your simulation numbers: the hubs.
If the disease attacks the hubs, it will spread to the entirety of the
network almost instantly. This assumes that its degree exponent is
α < 3 and we know that, unfortunately, this is true for the majority of
social systems we know.
However, now we have a second question: how do we find hubs?
We might not have a complete – or even a partial! – picture of our
social network. Luckily, this book has prepared you to figure out a
way to find hubs even if you know nothing about the network’s topol-
ogy. You can exploit the fact that hubs have lots of connections. The
simplest and unreasonably effective vaccination strategy is to pick
a node at random in the network and vaccinate one of its friends24.
Statistically speaking, the friend of our random sampled individual is
more likely to have a higher degree than our first choice.
To see why, consider Figure 21.8. Here we apply the “vaccinate-
a-friend” strategy and report the probability of choosing each node.
Note that this is done completely blindly, we don’t know anything
about the topology of this network. If we were to vaccinate the

<!-- p.309 -->
complex contagion
309
.02
.08
.15
.05
.06
.05
.11
.32
.14
Figure 21.8: The probability
of vaccinating a node with the
“vaccinate-a-friend” strategy.
25 Chen Chen, Hanghang Tong,
B Aditya Prakash, Charalampos E
Tsourakakis, Tina Eliassi-Rad, Christos
Faloutsos, and Duen Horng Chau. Node
immunization on large graphs: Theory
and algorithms. IEEE Transactions on
Knowledge and Data Engineering, 28(1):
113–126, 2015
26 Hanghang Tong, B Aditya Prakash,
Charalampos Tsourakakis, Tina
Eliassi-Rad, Christos Faloutsos, and
Duen Horng Chau. On the vulnerability
of large graphs. In 2010 IEEE Interna-
tional Conference on Data Mining, pages
1091–1096. IEEE, 2010
randomly sampled node, we would have only one chance out of nine
to find the hub, given that the example has nine nodes. However, the
probability of vaccinating the hub with our strategy is almost three
times as high. This is related to a curious network effect on hubs,
known as the “Friendship Paradox”, which we’ll investigate further
in Section 31.2.
Of course, this strategy makes a number of assumptions that
might not hold in practice. For instance, we only consider a simple
SIR model, without looking at the possibility of complex contagion.
Luckily, there is a wealth of research relaxing this assumption and
proposing ad hoc immunization strategies that can work in realistic
scenarios25. One of the most historically important approaches in this
category is Netshield26.
How do we know if we did a good job? How can we evaluate the
impact of an intervention? There are two things we want to look at.
First, we look at the size of the final infected set and simply subtract
the predicted infected share without immunization with the one with
immunization. The higher the difference the better. Figure 21.9 gives
you a sense of this. An SI model without immunization reaches sat-
uration when all nodes are infected. A smart immunization strategy
can make sure that the outbreak stops at a share lower than 100%.
A second criterion might be just delaying the inevitable. Once
immunized, the nodes can revert to the S state, and therefore to I,
after a certain amount of time. This time can be used to develop
a real vaccine or might be a feature in itself, preventing having
too many people transitioning to I at the same time. Figure 21.10
provides an example. In this case, we might want to either calculate
the time t at which the system reaches saturation, or compute the
area between the two curves as a more precise sense of the delay we
imposed.
We can combine the two criteria at will. By immunizing nodes, we
make the disease unable to reach saturation at 100% infection AND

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
