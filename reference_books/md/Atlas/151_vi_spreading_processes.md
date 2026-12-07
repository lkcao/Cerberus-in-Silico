# VI Spreading Processes

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 285-286. Cite as [Atlas/151_vi_spreading_processes.md p.N].

<!-- p.285 -->
Part VI
Spreading Processes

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
