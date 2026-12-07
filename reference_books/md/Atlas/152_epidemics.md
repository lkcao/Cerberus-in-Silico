# VI Spreading Processes > Epidemics

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 286-287. Cite as [Atlas/152_epidemics.md p.N].

<!-- p.286 -->
1 Romualdo Pastor-Satorras, Claudio
Castellano, Piet Van Mieghem, and
Alessandro Vespignani. Epidemic
processes in complex networks. Reviews
of modern physics, 87(3):925, 2015
2 Pu Wang, Marta C González, César A
Hidalgo, and Albert-László Barabási.
Understanding the spreading patterns
of mobile phone viruses. Science, 324
(5930):1071–1076, 2009
20
Epidemics
So far, we’ve seen some dynamics you can embed in your network. In
Section 7.4 I showed you how to model graphs whose edges might
appear and disappear, while in the previous book part we’ve seen
models of network growth: nodes arrive steadily into the network
and we determine rules to connect them such as in the preferential
attachment model. This part deals with another type of dynamics on
networks. Here, edges don’t change, but nodes can transition into
different states.
The easiest metaphor to understand these processes is disease.
Normally, people are healthy: their bodies are in a homeostatic state
and they go about their merry day. However, they also constantly
enter into contact with pathogens. Most of the times, their immune
systems are competent enough to fend off the invasion. Sometimes
this does not happen. The person transitions into a different state:
they now are sick. Sickness might be permanent, but also temporary.
People can recover from most diseases. In some cases, recovery is
permanent, in others it isn’t.
These are all different states in which any individual might find
themselves at any given time. Like individuals, nodes too can change
state as time goes on. This book part will teach you the most popular
models we have to study these state transitions. In this chapter
we look at three models we defined to study the progression of
diseases through social networks1. Note that such models can easily
represent other forms of contagion, for instance the spread of viruses
in computer and mobile networks2.
We’re going to complicate these models in Chapter 21, to see how
different criteria for passing the diseases between friends affect the
final results. Then, in Chapter 22, we’ll see how the same model
can be adapted to describe other network events, such as infrastruc-
ture failure and word-of-mouth systems to aid a viral marketing
campaign.
Another complication is the one introduced by simplicial spread-

<!-- p.287 -->
epidemics
287
3 This chapter was drafted before
COVID-19 happened, and it shows.
4 William Ogilvy Kermack and Ander-
son G McKendrick. A contribution to
the mathematical theory of epidemics.
Proceedings of the Royal Society of London.
Series A, Containing Papers of a Mathe-
matical and Physical Character, 115(772):
700–721, 1927
5 David Clayton, Michael Hills, and
A Pickles. Statistical models in epidemiol-
ogy, volume 161. Oxford university press
Oxford, 1993
6 Abdel R Omran. The epidemiologic
transition: a theory of the epidemiology
of population change. The Milbank
Quarterly, 83(4):731–757, 2005
ing. If you remember (Section 7.3 is there if you don’t), simplicial
complexes contain these simplices, linking together multiple nodes in
higher-order structures (triangles, 4-cliques, etc). In some cases, to be
infected you might need to be part of such a complex structure. For
instance, peer-pressure might not work well if you’re only connected
by an edge. However, if you’re part of a simplicial complex of three
nodes, that might be enough to trigger you. The combined pressure
from your two friends overcomes your resistance. I’ll expand on this
in Section 34.1, when we’ll do a deep dive into this kind of high order
interactions.
20.1
SI
Sickness can be fatal for the individual and extremely debilitating
for entire societies. If tomorrow an epidemic sends to bed 90% of
the population at the same time – even if it doesn’t kill anyone –
it can grind the planet to a halt3. For this reason, humans have a
strong incentive to study contagion dynamics at large, to predict
whether such a situation might occur in the future. Researchers have
developed simple models to describe the dynamics of diseases4,5,6.
These are usually known as “Compartmental models” – although I’ve
been calling “state” what is traditionally known as “compartment”.
The model divides individuals into two states. The first state is
called Susceptible. A person in the Susceptible state is... well... sus-
ceptible to contract a disease. This marks healthy people that show
no symptoms and are functioning properly. The second state is called
Infected. People in the Infected state – you’ll never believe it – have
contracted the disease. We use S to indicate the set of individuals in
the Susceptible state, and I to indicate the set of individuals in the
Infected state.
The model allows for only one possible transition between states.
The only thing that can happen in this model is the transition from
the Susceptible to the Infected state: S →I. In this world, the only
possible action is for a healthy person to contract the disease. Noth-
ing else is allowed.
Given that there are only two states (S and I) and only one transi-
tion (S →I), we call this the SI Model. Figure 20.1 shows the schema
fully defining the model. In practice, SI models diseases with no
recovery. An example would be some variants of the herpes virus.
Love goes by, herpes is forever.
There is one assumption underlying the traditional SI Model:
homogenous mixing – keep this in mind because it’s important. In
homogenous mixing, we assume that each susceptible individual has
the same probability to come into contact with an infected person.
