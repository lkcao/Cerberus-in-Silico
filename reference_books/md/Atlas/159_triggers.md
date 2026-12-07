# VI Spreading Processes > Complex Contagion > Triggers

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 299-304. Cite as [Atlas/159_triggers.md p.N].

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

<!-- p.300 -->
300
the atlas for the aspiring network scientist
(a)
(b)
Figure 21.1: A simple introduc-
tion to complex contagion. (a)
A simple contagion where any
contact can and will transmit
the disease. (b) A complex
contagion where you need two
contacts to contract the disease.
can consider Figure 21.1 as the simplest possible introduction to this
concept. If we require a node to enter into contact with two infected
individuals rather than one, the figure shows that the outbreak from
a single seed is impossible.
In reality, complex contagion is more nuanced than this. A single
contact may or may not infect you, but if you have multiple con-
tacts your likelihood to transition into the I state grows. There are
fundamentally two types of reinforcement we can consider, which
are subtypes of complex contagion: Cascade and Threshold. Before
looking at them, though, let’s consider an easy extension of simple
contagion since, in a sense, it can be turned into the simplest possible
reinforcement mechanism.
Classical
In classical reinforcement you have an independent probability of
being infected for each of your neighbors that are infected. Note that
this is different from the simple contagion of Chapter 20: in there,
you get β chance to transition regardless whether you have one or
more infected neighbors. Here, more infected neighbors mean more
chances of infection.
If you have n sick friends, and you visit them one by one, at each
visit you toss a coin. To calculate the probability you are going to be
infected, it is easier to calculate the probability of not being infected
by any contact, and then invert it. If our parameter β tells us the
probability of being infected by a single contact, then (1 −β) is
the probability of not being infected. Since the coin tosses are all
independent, the probability of never being infected by any of the n
contacts is (1 −β)n. So the probability that at least one contact will
infect us is 1 −((1 −β)n).
Figure 21.2 shows a vignette of this process. The healthy individ-
ual has four neighbors, all of which are infected. Thus she has to
make four independent coin tosses, each of which has β chance to
succeed. Thus, the more infected neighbors the more likely she will
contract the disease. The difference with a simple SI model without

<!-- p.301 -->
complex contagion
301
Figure 21.2: An example of
classical contagion. The healthy
individual performs an inde-
pendent check for contagion –
a coin toss – with each of their
neighbors.
1 Mark Granovetter. Threshold models of
collective behavior. American journal of
sociology, 83(6):1420–1443, 1978
reinforcement is that in the simple SI model you always toss a sin-
gle coin at each time step, no matter how many infected neighbors
you have – as long as you have at least one. So, at each time step,
in simple SI the infection probability is β if you have 1 or n infected
neighbors. In classical complex SI, you have 1 −((1 −β)n) probability
of being infected. The whole difference between the two models is
that the latter depends on n, the number of your friends that are
infected.
The vignette makes clear why, in the classical model, it’s easy to
infect hubs: they have more neighbors. More neighbors mean that
they toss their coins much more often. This is what generates the
super-exponential – theoretically instantaneous – outbreak growth in
power law models with large hubs.
Threshold
The threshold model is a sophisticated version of the introductory
example I made with Figure 21.1. To be infected, you need multiple
infected neighbors. The threshold model adds a parameter, let’s call
it κ. If more than κ of your neighbors are infected, then they pass the
infection to you1.
For instance, if κ = 4, you need four infected friends to have a
chance to be infected. Note that you can still inject in this model the
β chance of infection, by saying that, once you clear the κ threshold,
you have a chance β < 1 to contract the disease. In this latter case, if
κ = 1, this model is the same as the simple SI without reinforcement:
as long as you have at least one infected neighbor, you toss your β
coin.
Figure 21.3 shows a vignette of this process. If we were in classical
contagion, the hub at the top would toss three coins with β chance of

<!-- p.302 -->
302
the atlas for the aspiring network scientist
2 Mark Granovetter and Roland Soong.
Threshold models of diffusion and col-
lective behavior. Journal of Mathematical
sociology, 9(3):165–179, 1983
3 Mark Granovetter and Roland Soong.
Threshold models of diversity: Chinese
restaurants, residential segregation,
and the spiral of silence. Sociological
methodology, pages 69–104, 1988
4 Mark Granovetter and Roland Soong.
Threshold models of interpersonal
effects in consumer demand. Journal of
Economic Behavior & Organization, 7(1):
83–99, 1986
getting infected at each check. In threshold contagion, since κ = 4,
the probability of her being infected is zero. Threshold models
usually find an easy time to infect hubs, because we usually set κ
to be low. Any hub will have more infected friends than that. Any
κ > 1 renders peripheral nodes safe, since most of them have only
one connection.
I’m fine!
Figure 21.3: An example of
threshold contagion. The
healthy individual checks
how many infected neighbors
she has. If they’re less than
κ, she’s fine. In this example,
κ = 4.
The threshold model is where epidemiology starts to blend in with
sociology. Rather than modeling the spread of a virus, the threshold
assumption works best when explaining the spread of a behavior.
The assumption is that individuals’ behavior depends on the number
of other individuals already engaging in that behavior2. This can be
used to explain racial segregation3 and customer demand4. We’re
going to dive in deep on the racial segregation angle when we’ll
deal with homophily in social networks in Chapter 30. The customer
demand angle explains why variations of the threshold models are
one of the favorite instruments of researchers involved in studying
viral marketing. We’ll see more of that later on in this chapter.
You can spice up the threshold model by allowing κ to be a node-
dependent parameter, rather than a global one. This means that each
node v has a different κv activation threshold. Some might be con-
vinced to change their behavior by a single individual contact. Or,
to keep our epidemic metaphor, they might have a weak immune
system, prone to concede defeat to the disease after the first exposure.
Others require a high κv: their defining characteristic is being stub-
born, whether in their head or in their antibodies. When it comes to
social behavior, individuals’ thresholds may be influenced by many
factors: social economic status, education, age, personality, etc.

<!-- p.303 -->
complex contagion
303
5 Duncan J Watts. A simple model of
global cascades on random networks.
Proceedings of the National Academy of
Sciences, 99(9):5766–5771, 2002
Cascade
The cascade model is a straightforward variant of the threshold
model, in fact they were developed together by the same researchers.
However, their differences are important enough to mention them
separately. In the cascade model you also need reinforcement from
more than one neighbor to transition to the I state. However, while
in the threshold model this was governed by an absolute parameter κ,
here we use a relative one.
In other words, in the cascade model you need a fraction of your
neighbors to be infected in order for you to be infected5. In the cas-
cade model, the size of your neighborhood influences your likelihood
to transition. In the threshold model it didn’t: whether you have one
or one hundred neighbors, you always need the same κ number of
them in the I state to consider transitioning.
So if you have four friends, but you need a fraction β > .75 to
transition, if only one, two, or three of them are infected you’re fine.
In such a condition, you need all of your neighbors to be infected in
order to get sick. Only when the fourth neighbor is infected you’ll
be triggered. Here, I use the same notation β I had in the classical
contagion, but note that its meaning is slightly different. β is not the
probability of infection given a contact, but the share of neighbors
in set I required for you to transition to I. If in classical contagion a
low β means low infection chance, in cascade a low β means that it’s
more likely to get infected, as you need fewer neighbors to make you
transition.
Why do I separate the cascade and the threshold model? Because
of hubs. We saw that, in the threshold model, infecting hubs was easy.
Since they have lots of connections, the likelihood of them having
at least κ infected friends is high. In the cascade model the opposite
holds. It’s harder to infect hubs in a cascade than in a threshold
model, because – for a hub – the β fraction of neighbors required to
be infected usually includes hundreds or thousands of nodes. So, in a
threshold model, hubs are the primary spreaders of the disease. In a
cascade model, they’re the last bastion of defense. Once the hubs fall,
there’s no more chance for salvation.
Again, you’re allowed to vary β to account for the heterogeneity of
gullibility. With proper, rather complicated, fine tuning of κv in the
threshold model and βv in the cascade model, you can render them
equivalent. However, it’s useful to know that there is a simple way to
model contagion in the two cases where you want to simulate a high
or low resistance of hubs to the new spreading behavior.
Separating the cascade and threshold models in different com-
partments would make you think they obey completely different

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
