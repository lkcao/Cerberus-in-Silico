# VI Spreading Processes > Complex Contagion > Limited Infection Chances

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 304-308. Cite as [Atlas/160_limited_infection_chances.md p.N].

<!-- p.304 -->
304
the atlas for the aspiring network scientist
(a) ϕ = 0
(b) ϕ > 0
(c) ϕ < 0
Figure 21.4: The three classes of
complex contagion as regulated
by the ϕ parameter. The node
color represent the activation
time of the node from dark
(early) to bright (late).
6 Baruch Barzel and Albert-László
Barabási. Universality in network
dynamics. Nature physics, 9(10):673,
2013b
7 Thomas C Schelling. Hockey helmets,
concealed weapons, and daylight
saving: A study of binary choices with
externalities. Journal of Conflict resolution,
17(3):381–428, 1973
8 https://www.lesswrong.com/
posts/Kbm6QnJv9dgWsPHQP/
schelling-fences-on-slippery-slopes
9 Herbert Gintis. The bounds of reason:
Game theory and the unification of the
behavioral sciences. Princeton University
Press, 2014
rules and they are just different phenomena. This needs not to be the
case. The separation is mostly done out of a pedagogical need. In
fact, there is a universal model of spreading dynamics concentrating
on hubs6. We don’t need to delve deep into the details on how this
model works, but it mostly hinges on a parameter: ϕ. ϕ determines
the interplay between the degree of a node and its propensity of be-
ing part of the epidemics. If ϕ = 0, the likelihood of contagion of the
node is independent with its degree. If ϕ > 0 we are in the threshold
scenario: hubs have a stronger impact on the network. With ϕ < 0, as
you might expect, the opposite holds. Figure 21.4 shows a vignette of
the model.
Sprinkling a bit of economics into the mix, you can relate the
threshold or the cascade parameter with the utility an actor v gets
from playing along or not. Each individual calculates their cost and
benefit from undertaking or not undertaking an action. There is a
cost in adopting a behavior before it gets popular, and in not doing
so after it did7. Being aware of these effects makes for very effective
strategies to make your own decisions while you’re in doubt. You
can establish a Schelling point which determines whether or not
you’re going to undertake an action8, which effectively means you
consciously set your own κv. However, this is getting dangerously
close to a weird blend of economics, philosophy, and game theory. If
you’re interested in learn more, you’d be best served by closing this
book and looking elsewhere9.
21.2
Limited Infection Chances
So far we have mainly looked at diseases spreading through a net-
work of contacts as a bad thing that we want to minimize. If you
want to look at the opposite problem – how to spread things faster
and faster through a social network – without looking like a so-
ciopath, you need to slightly change the perspective. You can concoct
a scenario in which, for instance, you want to sell a product, thus

<!-- p.305 -->
complex contagion
305
10 Pedro Domingos and Matt Richard-
son. Mining the network value of
customers. In Proceedings of the seventh
ACM SIGKDD international conference
on Knowledge discovery and data mining,
pages 57–66. ACM, 2001
11 Dashun Wang, Zhen Wen, Hanghang
Tong, Ching-Yung Lin, Chaoming Song,
and Albert-László Barabási. Information
spreading in context. In Proceedings of
the 20th international conference on World
wide web, pages 735–744. ACM, 2011b
you want people to talk about it and convince each other. In practice,
you want them to infect themselves with the idea that the product is
good10,11.
The obvious strategy would be to target hubs, since they have
more connections. However, this heavily depends on your triggering
model, and hubs come with a disadvantage. First, by being promi-
nent, hubs are targeted by many things, thus they have a very high
barrier to attention. Second, they have many connections: if the trig-
gering mechanism requires reinforcement, most of their connections
might not get it, thinning out the intervention. A third and final prob-
lem might be that you have only one shot at convincing a person. If
you fail, it’s game over forever. If a hub fails, you might not have a
second shot to get to all their peripheral nodes.
Try it!
NO!
NO!
NO!
Ok.
Ok.
NO!
(a) t = 1
Try it!
NO!
Ok.
Try it!
Ok.
NO!
Ok.
(b) t = 2
Try it!
NO!
(c) t = 3
Figure 21.5: An example of in-
dependent cascade. The node’s
state is encoded by the color:
blue = susceptible, red = in-
fected and contagious, green =
infected but not contagious.
You can think of this model as a modified SI or SIR, as I show in
Figure 21.5. Suppose that an infected neighbor makes you transition
from S to I at time t. At the next time step t + 1 you will attempt to
do the same to your S neighbors. However, at t + 2 you transition
to a non-contagious stage, where you won’t attempt to convert
your neighbors any more. You will be in I forever, this is the reason
why this is an SI model, but you won’t propagate the disease. Or,
you could see yourself as transitioning to R, with µ = 1: every i
individual will always transition to R immediately. The difference is
that R individuals are still infected, they just cannot pass the disease.
Note how the node at the bottom in Figure 21.5(a) resisted the hub
at time t = 1, but in Figure 21.5(b) gave up on the second attempt
by another node at time t = 2. At the same time, the rightmost node
has to give two answers because of two independent attempts from
its two neighbors. At time t = 3 (Figure 21.5(c)) we see only one per-
suasion attempt, given that the other infectious nodes are connected
to already infected ones. The cascade ends with unconvinced nodes,
due to the lack of any possible further move in t = 4.
It should be clear by now that, once you tried the first time to

<!-- p.306 -->
306
the atlas for the aspiring network scientist
12 Jacob Goldenberg, Barak Libai, and
Eitan Muller. Using complex systems
analysis to advance marketing theory
development: Modeling heterogeneity
effects on new product growth through
stochastic cellular automata. Academy of
Marketing Science Review, 9(3):1–18, 2001
13 David Kempe, Jon Kleinberg, and
Éva Tardos. Maximizing the spread of
influence through a social network. In
Proceedings of the ninth ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 137–146.
ACM, 2003
14 David Kempe, Jon Kleinberg, and
Éva Tardos. Influential nodes in a
diffusion model for social networks. In
International Colloquium on Automata,
Languages, and Programming, pages
1127–1138. Springer, 2005
15 Note that, if we only use pu,v we
call this independent cascade model,
because the previous attempts do not
influence future attempts. When we
introduce pu,v(S) the cascades are not
independent any more. Specifically, for
the paper I’m citing, we have decreasing
cascades because, the more people
try, the hardest it is to convince v,
i.e. pu,v(S) < pu,v(S ∪z). If we did
the opposite, pu,v(S) > pu,v(S ∪z),
then this model would be practically
equivalent to the threshold model: the
more infected neighbors you have, the
more likely you’re going to turn.
16 Amit Goyal, Francesco Bonchi, and
Laks VS Lakshmanan. Learning influ-
ence probabilities in social networks. In
Proceedings of the third ACM international
conference on Web search and data mining,
pages 241–250. ACM, 2010
convince me to buy a product, any further attempts won’t work if
you didn’t convince me immediately. Maybe another person will
persuade me, just not you. This is a crucial difference with regard to
SI models. We know that any SI model will eventually fill the entire
network. The independent cascade model12 won’t: the nodes we
choose to start the infection with are very important to maximize the
reach of our message.
In the simplest model, node u has a probability pu,v of convincing
node v. However, the past history of attempts to convince v might
influence this probability, that’s why you should get to hubs when
you’re the most sure you’re going to convince them. So we can
modify that probability as pu,v(S), with S being the set of nodes
who already tried to influence v13,14,15. The process ends when all
infected nodes exhausted all their chances of convincing people so no
more moves can happen.
So you get the problem: find the set of cascade initiators I0 such
that, when the infection process ends at time t, the share of infected
nodes in the network it is maximized. Kempe et al. solve the prob-
lem with a greedy algorithm. We start from an empty I0. Then we
calculate for each node its marginal utility to the cascade. We add
the node with the largest utility, meaning the number of potential
infected nodes, to I0 and we repeat until we reach the size we can
afford to infect. Of course, each node we add to I0 changes the ex-
pected utility of each other node, because they might have common
friends, thus we cannot simply choose the |I0| nodes with the largest
initial utility.
There are many improvements for this algorithm, focused on
improving time efficiency, lowering the expected error, and integrat-
ing different utility functions. However, things get more interesting
when you start adding metadata to your network. For instance, Gu-
rumine16 is a system that lets you create influence graphs, as I show
in Figure 21.6. You start from a social network (Figure 21.6(a)) and a
table of actions (Figure 21.6(b)). You know when a node did what.
You can use the data to infer that node v does action a1 regularly
after node u performed the same action. In the example, for two
actions a1 and a2 you see node 2 repeating immediately after node
1. Since these two nodes are connected, maybe node 1 is influencing
node 2. You can use that to infer pu,v = 0.66 (Figure 21.6(c)) – or, if
you’re really gallant, to infer pu,v(S) by looking at all neighbors of v
performing a1 before it.
Note that node 6 performed the same action at the same time as
node 3. Node 6 could only be influenced by node 2. For node 3 we
prefer inferring that node 1 did it, because we know that it influenced
node 2 too, so that’s the most parsimonious hypothesis. The size in

<!-- p.307 -->
complex contagion
307
6
8
3
1
7
5
2
4
9
(a)
Time
Node
Action
1
1
a1
2
1
a2
2
2
a1
3
1
a3
3
2
a2
3
3
a1
3
6
a1
(b)
0.66
0.33
0.5
1
2
3
6
(c)
Figure 21.6: (a) The underlying
social network. (b) The actions
nodes made. (c) A possible
inferred influence graph.
17 Eytan Bakshy, Jake M Hofman,
Winter A Mason, and Duncan J Watts.
Everyone’s an influencer: quantifying
influence on twitter. In Proceedings of
the fourth ACM international conference on
Web search and data mining, pages 65–74.
ACM, 2011
18 Diego Pennacchioli, Giulio Rossetti,
Luca Pappalardo, Dino Pedreschi, Fosca
Giannotti, and Michele Coscia. The
three dimensions of social prominence.
In International Conference on Social
Informatics, pages 319–332. Springer,
2013
19 Justin Cheng, Lada Adamic, P Alex
Dow, Jon Michael Kleinberg, and Jure
Leskovec. Can cascades be predicted? In
WWW, pages 925–936. ACM, 2014
20 Justin Cheng, Lada A Adamic, Jon M
Kleinberg, and Jure Leskovec. Do
cascades recur? In WWW, pages 671–681.
ACM, 2016
number of nodes of these cascades can be approximated by – you
guessed it – a power law17.
When running such models on real data you can find funny
things. For instance, I ran it with some co-authors on LastFm data,
a social network recording which user listened to which musical
artist at which time18 – the artist is considered the “action”. In doing
so, we discovered that we could build these influence graphs and
describe their trade offs. For instance, the more intensely a user was
influenced by a prominent friend – meaning that they listened the
new artist a lot – the fewer friends the influencer hit. In other words:
the stronger you want to influence people, the fewer people you can
influence.
Time
Cascade
#1
Cascade
#2
Figure 21.7: Anatomies of two
different cascades. Time flows
from left to right. A node at
a given position on the x axis
denotes when they share the
content on their profile. An
arrow indicates from where
they re-shared an item, i.e. who
influenced them.
Similar studies on Facebook tried to find which early signs we
can use to predict the size of a cascade. A cascade is when I share
something on my profile, then other people share it too and so on
until it hits the news. Counterintuitively, the answer seem to have
very little to do with the actual content of the idea per se, but with
the speed with which it triggers other people19,20. For instance, in
Figure 21.7 we have two hypothetical cascades with the same number
of shares and the same topological pattern: one re-sharer then two.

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
