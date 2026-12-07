# Introduction > Why Complexity is the Key

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 7-11. Cite as [Atlas/002_why_complexity_is_the_key.md p.N].

<!-- p.7 -->
1 James Ladyman, James Lambert, and
Karoline Wiesner. What is a complex
system? European Journal for Philosophy of
Science, 3:33–67, 2013
2 Norman H Packard. Adaptation
toward the edge of chaos. Dynamic
patterns in complex systems, 212:293–301,
1988
1
Introduction
Network science is a way to make sense of complex systems by
modeling them as relations between their interacting components.
It is immensely useful for two reasons: networks can model most –
if not all – complex systems, and understanding complexity is the
greatest challenge in front of humanity. This is, in my opinion, the
reason why every scientist should be at least a little bit of a network
scientist, and what motivated me to write this book.
1.1
Why Complexity is the Key
It is challenging to define what a complex system is1, but my way to
understand complexity is by using this definition:
A complex system is a system whose behavior cannot be reduced by
analyzing its interacting parts.
This serves me well, because it can capture many key things about
complex systems:
• Emergence: having properties that the parts do not have. There’s
no neuron that is conscious, no water molecule is wet, no person is
a country.
• Chaos2: changing a part can have hard-to-predict effects on the
system. Removing a species from an ecosystem can lead to the
extinction of another that did not have any relation – direct or
indirect – with it, because it is difficult to foresee a chained series
of reactions to that removal.
• Self-Organization: the same part behaves differently depending
on the context provided by (groups of) other parts. Think about
the fact that all your cells have the same DNA, but a muscle cell is
radically different from a bone cell.

<!-- p.8 -->
8
the atlas for the aspiring network scientist
3 Karl Friston. The free-energy principle:
a unified brain theory? Nature reviews
neuroscience, 11(2):127–138, 2010
4 Richard Feynman. The theory of
positrons. Phys. Rev., 76:749–759, 1949
5 Max Tegmark. The mathematical
universe. Foundations of physics, 38(2):
101–150, 2008
And so on.
The diversity of these examples shows how complexity is all
around us – and so are networks. At some level, every aspect of
reality seems to be made by interconnected parts. Societies are made
by people entertaining multiple different types of relations with
each other: artist citing each other’s works, people making financial
transactions, or developing friendships and enmities. The brains in
their skulls are an intertwined web of neurons and synapses, but
also machines to make inferences3, which is another way to say
connecting stimuli to each other. They’re built with genes connected
in a ballet of upregulating and downregulating dynamics. Genes
are made with interacting proteins. Chemical compounds are atoms
linked by bonds. Feynman’s diagrams4 show elementary particles
having all sorts of interesting relations. It’s interactions all the way
down.
If complexity is all around us, why did I say it is difficult to de-
fine? Part of the reason is because it is difficult to quantify. We have
decided to describe reality with the language of math, to the point
of believing that the math is actually the only thing that is real and
objective5 but, try as we might, we haven’t been able to quantify com-
plexity. If math is the language of science, then our understanding
of complexity is pre-scientific, because we haven’t found a way to fit
complexity in our language. So we can’t find the laws of complexity.
The solution, in my opinion, is a change in perspective. We need
to develop a new language of complexity and go beyond our simple
quantitative approach to science. We need to embrace complexity, not
pigeonhole it into formulas. After all, the math is only useful when it
hides the complexity away. One can be allured by the beauty of math
and how well it describes reality, but math is only beautiful insofar
it hides complexity, rather than explaining it. Take for instance the
Standard Model of physics. This is a model that succinctly describes
every elementary interaction (except gravity). However, if you were
trying to use it to simulate a single iron atom in isolation you’d have
a computationally intractable problem in your hands.
If you look at the formula behind the Standard Model of physics,
you’ll realize why:
−1
2∂νga
µ∂νga
µ −gs f abc∂µga
νgb
µgc
ν −1
4 g2
s f abc f adegb
µgc
νgd
µge
ν +
1
2ig2
s( ¯qσ
i γµqσ
j )ga
µ + ¯Ga∂2Ga + gs f abc∂µ ¯GaGbgc
µ −∂νW+
µ ∂νW−
µ −
M2W+
µ W−
µ −1
2∂νZ0
µ∂νZ0
µ −
1
2c2w M2Z0
µZ0
µ −1
2∂µAν∂µAν −1
2∂µH∂µH −
1
2m2
hH2 −∂µϕ+∂µϕ−−M2ϕ+ϕ−−1
2∂µϕ0∂µϕ0 −
1
2c2w Mϕ0ϕ0 −βh[ 2M2
g2 +
2M
g H + 1
2(H2 + ϕ0ϕ0 + 2ϕ+ϕ−)] + 2M4
g2 αh −igcw[∂νZ0
µ(W+
µ W−
ν −
W+
ν W−
µ ) −Z0
ν(W+
µ ∂νW−
µ −W−
µ ∂νW+
µ ) + Z0
µ(W+
ν ∂νW−
µ −
W−
ν ∂νW+
µ )] −igsw[∂νAµ(W+
µ W−
ν −W+
ν W−
µ ) −Aν(W+
µ ∂νW−
µ −

<!-- p.9 -->
introduction
9
6 https://xkcd.com/435/
7 Philip W Anderson. More is different.
Science, 177(4047):393–396, 1972
W−
µ ∂νW+
µ ) + Aµ(W+
ν ∂νW−
µ −W−
ν ∂νW+
µ )] −1
2 g2W+
µ W−
µ W+
ν W−
ν +
1
2 g2W+
µ W−
ν W+
µ W−
ν + g2c2
w(Z0
µW+
µ Z0
νW−
ν −Z0
µZ0
µW+
ν W−
ν ) +
g2s2
w(AµW+
µ AνW−
ν −AµAµW+
ν W−
ν ) + g2swcw[AµZ0
ν(W+
µ W−
ν −
W+
ν W−
µ ) −2AµZ0
µW+
ν W−
ν ] −gα[H3 + Hϕ0ϕ0 + 2Hϕ+ϕ−] −
1
8 g2αh[H4 + (ϕ0)4 + 4(ϕ+ϕ−)2 + 4(ϕ0)2ϕ+ϕ−+ 4H2ϕ+ϕ−+
2(ϕ0)2H2] −gMW+
µ W−
µ H −1
2 g M
c2w Z0
µZ0
µH −1
2ig[W+
µ (ϕ0∂µϕ−−
ϕ−∂µϕ0) −W−
µ (ϕ0∂µϕ+ −ϕ+∂µϕ0)] + 1
2 g[W+
µ (H∂µϕ−−ϕ−∂µH) −
W−
µ (H∂µϕ+ −ϕ+∂µH)] + 1
2 g 1
cw (Z0
µ(H∂µϕ0 −ϕ0∂µH) −
ig s2w
cw MZ0
µ(W+
µ ϕ−−W−
µ ϕ+) + igswMAµ(W+
µ ϕ−−W−
µ ϕ+) −
ig 1−2c2w
2cw Z0
µ(ϕ+∂µϕ−−ϕ−∂µϕ+) + igswAµ(ϕ+∂µϕ−−ϕ−∂µϕ+) −
1
4 g2W+
µ W−
µ [H2 + (ϕ0)2 + 2ϕ+ϕ−] −1
4 g2 1
c2w Z0
µZ0
µ[H2 + (ϕ0)2 + 2(2s2
w −
1)2ϕ+ϕ−] −1
2 g2 s2w
cw Z0
µϕ0(W+
µ ϕ−+ W−
µ ϕ+) −1
2ig2 s2w
cw Z0
µH(W+
µ ϕ−−
W−
µ ϕ+) + 1
2 g2swAµϕ0(W+
µ ϕ−+ W−
µ ϕ+) + 1
2ig2swAµH(W+
µ ϕ−−
W−
µ ϕ+) −g2 sw
cw (2c2
w −1)Z0
µAµϕ+ϕ−−g1s2
wAµAµϕ+ϕ−−¯eλ(γ∂+
mλ
e )eλ −¯νλγ∂νλ −¯uλ
j (γ∂+ mλ
u)uλ
j −¯dλ
j (γ∂+ mλ
d)dλ
j +
igswAµ[−(¯eλγµeλ) + 2
3( ¯uλ
j γµuλ
j ) −1
3( ¯dλ
j γµdλ
j )] +
ig
4cw Z0
µ[( ¯νλγµ(1 +
γ5)νλ) + (¯eλγµ(4s2
w −1 −γ5)eλ) + ( ¯uλ
j γµ( 4
3s2
w −1 −γ5)uλ
j ) +
( ¯dλ
j γµ(1 −8
3s2
w −γ5)dλ
j )] +
ig
2
√
2W+
µ [( ¯νλγµ(1 + γ5)eλ) + ( ¯uλ
j γµ(1 +
γ5)Cλκdκ
j )] +
ig
2
√
2W−
µ [(¯eλγµ(1 + γ5)νλ) + ( ¯dκ
j C†
λκγµ(1 + γ5)uλ
j )] +
ig
2
√
2
mλe
M [−ϕ+( ¯νλ(1 −γ5)eλ) + ϕ−(¯eλ(1 + γ5)νλ)] −g
2
mλe
M [H(¯eλeλ) +
iϕ0(¯eλγ5eλ)] +
ig
2M
√
2ϕ+[−mκ
d( ¯uλ
j Cλκ(1 −γ5)dκ
j ) + mλ
u( ¯uλ
j Cλκ(1 +
γ5)dκ
j ] +
ig
2M
√
2ϕ−[mλ
d( ¯dλ
j C†
λκ(1 + γ5)uκ
j ) −mκ
u( ¯dλ
j C†
λκ(1 −γ5)uκ
j ] −
g
2
mλu
M H( ¯uλ
j uλ
j ) −g
2
mλ
d
M H( ¯dλ
j dλ
j ) + ig
2
mλu
M ϕ0( ¯uλ
j γ5uλ
j ) −ig
2
mλ
d
M ϕ0( ¯dλ
j γ5dλ
j ) +
¯X+(∂2 −M2)X+ + ¯X−(∂2 −M2)X−+ ¯X0(∂2 −M2
c2w )X0 + ¯Y∂2Y +
igcwW+
µ (∂µ ¯X0X−−∂µ ¯X+X0) + igswW+
µ (∂µ ¯YX−−∂µ ¯X+Y) +
igcwW−
µ (∂µ ¯X−X0 −∂µ ¯X0X+) + igswW−
µ (∂µ ¯X−Y −∂µ ¯YX+) +
igcwZ0
µ(∂µ ¯X+X+ −∂µ ¯X−X−) + igswAµ(∂µ ¯X+X+ −∂µ ¯X−X−) −
1
2 gM[ ¯X+X+H + ¯X−X−H + 1
c2w
¯X0X0H] + 1−2c2w
2cw igM[ ¯X+X0ϕ+ −
¯X−X0ϕ−] +
1
2cw igM[ ¯X0X−ϕ+ −¯X0X+ϕ−] + igMsw[ ¯X0X−ϕ+ −
¯X0X+ϕ−] + 1
2igM[ ¯X+X+ϕ0 −¯X−X−ϕ0]
My thesis is that we need to understand complexity so we find a
better language to describe reality.
We already know that, because no one uses that formula to do
chemistry. We compartmentalized the fields of knowledge, because
we know we can’t describe societies via an explanation of quantum
interactions of elementary particles, climbing the long and perilous
ladder of fields in order of purity6. Some phenomena cannot be
reduced to the underlying laws7. We do need to toss away a good
chunk of physics, add a bunch of new tools, to understand this

<!-- p.10 -->
10
the atlas for the aspiring network scientist
8 Friedrich August Hayek. The use of
knowledge in society. The American
economic review, 35(4):519–530, 1945
9 Adam Smith. The Wealth of Nations.
1776
10 Georges Aad, Tatevik Abajyan,
Brad Abbott, Jalal Abdallah, S Abdel
Khalek, Ahmed Ali Abdelalim, R Aben,
B Abi, M Abolins, OS AbouZeid, et al.
Observation of a new particle in the
search for the standard model higgs
boson with the atlas detector at the lhc.
Physics Letters B, 716(1):1–29, 2012
11 John PA Ioannidis. Why most
published research findings are false.
PLoS medicine, 2(8):e124, 2005
12 Carl T Bergstrom and Jevin D West.
Calling bullshit: The art of skepticism in a
data-driven world. Random House Trade
Paperbacks, 2021
new field called “chemistry”, because the change in scale causes the
emergence of new phenomena.
We have some starting pointers to understand how this compart-
mentalization of knowledge can help scientific investigation. This is
what Hayek called “division of knowledge”8, which is a much more
powerful concept than Smith’s classical division of labor9. If I spe-
cialize as a chemist and hone my skills and tools to that specific task,
I can be immensely more productive, because I am outsourcing all
other knowledge discovery endeavors to other specialists. This is how
societies grow their pool of knowledge efficiently. However, the re-
sult is that, now, no individual can really fully grasp a well-rounded
picture of reality. The collective society can, but not its individual
components. It is all deformed by the lens of their specialization.
The resulting irony is that we might not be able to get to the
language of complexity because we need it in order to get it. To make
an advancement in physics we need teams of tens or hundreds of
people. The paper containing the discovery of the Higgs boson10 has
5, 154 authors. The knowledge needed for it was so vast it could not
fit in a single brain. Only a collective of interconnected brains could
understand it – and that is a complex system.
How do you meaningful coordinate a complex system to make
an even vaster scientific discovery? You can only do it if you under-
stand complexity – which is what you need the collective of brains
to do! It’s a circular problem. We already know that simple inter-
ventions will cause unexpected local optima that are unsatisfactory.
Science with its replication crisis11, its publish-or-perish misaligned
incentives, its difficulty in dealing with misinformation12, isn’t going
as smoothly as it could. Because we don’t understand complexity.
Because we need to understand complexity in order to understand
complexity.
But I’ll be damned if I don’t give everything I have to make this
understanding of complexity happen. And I think our best shot is
via network science, because it is the field that gives us a way to talk
about emergence. We need to know how the different fields – physics,
chemistry, biology, ... – relate and transform into each other, which is
necessary to reconstruct a picture of reality.
Connecting those fields means finding a shared language that can
describe the relations between the symbols they use – make a mental
note of this, it’ll come back later. A shared language can then be
universal and move across layers and fields. If you understand intelli-
gence as a way of how information is aggregated and manipulated in
each part given its interactions, then this description is independent
of what the parts actually are, as long as they can perform the same
function. You can use this network theory of intelligence to describe

<!-- p.11 -->
introduction
11
13 Leonhard Euler. Solutio problema-
tis ad geometriam situs pertinentis.
Commentarii academiae scientiarum
Petropolitanae, pages 128–140, 1741
14 Maximilian Schich. Cultural analysis
situs. 2019
not only how individual brains learn, but how collectives made of
brains learn.
In summary, I hope I’m wrong when I say that we need to under-
stand complexity in order to understand complexity. I hope network
science can bootstrap our understanding. By teaching you network
science with this book, I’m trying my darnedest to prove myself
wrong. I want you – the collective of all the 25 people who’ll read
this thing – to understand complexity and save science and society in
the process. No pressure.
1.2
The Creation Myth of Network Science
I just put a big weight on the shoulders of network science and
network scientists. That is because I think this is a promising field,
because networks provide a versatile way of representing virtually
anything that is made of interacting parts. To understand why, it is
necessary to explore the surface of network science’s history – and
deconstruct its creation myth, which is always a fun thing to do.
Normally, the creation myth of network science starts with Euler’s
solution to the famous Königsberg Bridge Problem13. The problem
asks whether it is possible to cross all bridges of Königsberg (now
Kaliningrad) without crossing the same bridge twice. Euler realized
that the problem didn’t require reasoning about any quantities:
it was exclusively a problem about the qualitative relationships
between islands and bridges, whether you could use the latter to
reach the former. So he abstracted quantities away and created the
mathematical object of the graphs, which only has relations between
the various parts.
This, as every single creation myth ever, is obviously false. Not
only because Euler himself credited this idea of qualitative topology
to Leibniz in the introduction of his paper14. Not only because Eu-
ler’s actual solution has no graph at all but it’s instead combinatorial
in nature. Not even because it’s kind of ridiculous to say anyone
invented graphs – it’d be similar to say someone invented sticks,
sure someone must have written about them first, but did they really
invent them?
These are three great reasons why the creation myth of network
science on Euler’s desk is false, but there’s one even more fundamen-
tal. That is, at best, a creation myth of graph theory, but network science
is an entirely different beast. If graphs were born on Euler’s desk in
1736, why does 99.9% of network science happened from the 1930s
on?
Modern network science is a gift from sociology. Before sociology,
graphs were seen as exact and deterministic mathematical objects,
