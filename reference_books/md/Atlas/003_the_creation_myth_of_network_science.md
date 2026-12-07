# Introduction > The Creation Myth of Network Science

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 11-13. Cite as [Atlas/003_the_creation_myth_of_network_science.md p.N].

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

<!-- p.12 -->
12
the atlas for the aspiring network scientist
15 Jacob L Moreno and Helen H Jen-
nings. Statistics of social configurations.
Sociometry, pages 342–374, 1938
16 It has been legendarily said that VLC,
one of the most popular multimedia
software, can open anything – even a
can of tuna.
17 One of the facts that never fails to
blow my mind is the realization that
a piece of software is, after all, just a
very cleverly composed number. Thus
you can sum Adobe Photoshop to
Google Chrome, although the result
won’t probably make much sense. That
is also why there exist such a thing
as an “illegal number” (https://en.
wikipedia.org/wiki/Illegal_number)
18 John von Neumann. First draft of a
report on the edvac. 1945
19 Ada Lovelace. Notes on menabrea’s
“sketch of the analytical engine in-
vented by charles babbage”, 1842
20 Ludwig Wittgenstein. Tractatus
logico-philosophicus, 1921
21 Timothy J Berners-Lee. Information
management: A proposal. Technical
report, 1989
22 Vannevar Bush et al. As we may think.
The atlantic monthly, 176(1):101–108, 1945
worthy of exploration through the manipulation of abstract symbols.
Sociologists saw the value in using these mathematical objects –
symbols – to investigate a statistical and stochastic reality. This was
the first – fundamental and necessary – explosion in possibilities for
a true network science. If we want to have a better creation myth for
network science, we should replace Euler’s God-figure with Helen
Hall Jennings – who invented the sociograms15 that were the real
beginning of network science.
Jennings had two problems in the 1930s, though: she could only
collect and manipulate data manually, and lacked a unified language
to represent all of reality as an analyzable symbol. She could do
ad-hoc representations, tailored for a specific problem, but lacked
the representation power necessary to use networks as the tool to
understand complexity in general.
What Jennings needed was the computer. The value of the com-
puter is not that it can perform lots of operations quickly, although
that certainly helps. One can prove theorems and lemmas without
computers. Rather, the revolution of the computer is in its symbolic
language. The computer’s zeroes and ones can be a universal lan-
guage to represent reality – that shared language I alluded to before.
Computers seem to be able to allow you to manipulate anything:
with spreadsheets you can tame problems in logistics, with XML you
can map semantic concepts, with media players you can appreciate
art and videos16. And yet, inside computers you just have a mass of
zeroes and ones.
The power of the computer is its ability of seeing everything
– anything – as a symbol. Once everything is a symbol, you can
understand its relations with other symbols17. In this sense, the true
revolution of the computer was not pioneered by Babbage and von
Neumann18. What they did was an immensely useful mechanical
invention, but the revolution we needed was a logical invention for
the manipulation of symbols and their interactions. This was gifted
us by the first programmer Ada Lovelace19, and by Wittgenstein’s
sharp observations of the relations between symbols and reality20.
The second half of the XX century was the moment when we
started connecting symbols together in the same place: in the mem-
ory of a computer. Ironically, computers facilitated the emergence
of even more networks that were latently waiting to express their
potential. For instance, the invention of the Internet via ARPANET
– and of e-mail – codified explicitly the relationships between cen-
ters of command and of knowledge creation that existed across the
world. But it was arguably Berners-Lee21 – following in the footsteps
of Bush22 – that truly understood how to piece symbols together in
computers.

<!-- p.13 -->
introduction
13
23 Stanley Wasserman and Katherine
Faust. Social network analysis: Methods
and applications, volume 8. Cambridge
university press, 1994
24 Duncan J Watts and Steven H Stro-
gatz. Collective dynamics of ‘small-
world’networks. nature, 393(6684):440,
1998
25 Albert-László Barabási and Réka
Albert. Emergence of scaling in random
networks. science, 286(5439):509–512,
1999
26 Guido Caldarelli and Michele Catan-
zaro. Networks: A very short introduction,
volume 335. Oxford University Press,
2012
27 Guido Caldarelli. Scale-free networks:
complex webs in nature and technology.
Oxford University Press, 2007
28 Vito Latora, Vincenzo Nicosia, and
Giovanni Russo. Complex networks:
principles, methods and applications.
Cambridge University Press, 2017
29 Claudio Castellano, Santo Fortunato,
and Vittorio Loreto. Statistical physics
of social dynamics. Reviews of modern
physics, 81(2):591, 2009
30 Albert-László Barabási et al. Network
science. Cambridge university press, 2016
31 Mark Newman. Networks. Oxford
university press, 2018a
32 Albert-László Barabási. Linked: The
new science of networks, 2003
33 Duncan J Watts. Six degrees: The
science of a connected age. WW Norton &
Company, 2004
34 Filippo Menczer, Santo Fortunato,
and Clayton A Davis. A First Course in
Network Science. Cambridge University
Press, 2020
35 David Easley and Jon Kleinberg.
Networks, crowds, and markets: Reasoning
about a highly connected world. Cambridge
University Press, 2010
36 Ernesto Estrada. The structure of
complex networks: theory and applications.
Oxford University Press, 2012
Once hypertexts birthed the Web, it was just a formality to get
the papers published before modern network science could kick into
gear. We finally had both the tools and the data to really understand
how universal networks were, and developing the language we could
use to talk about them. Thus, in a sense, the XX century planted the
seed for the XXI: the great awakening of the world to the pervasive
presence of networks – and complexity – in everything we do.
1.3
How This Book Approaches Complexity
There are a ton and a half other books about network science out
there. I’d bet that a good chunk of them are better than mine. I do
not advocate that this is the only book you should read to under-
stand network science and to be a network analyst. In fact, I advocate
the opposite: read diverse takes and use diverse structures to think
about networks. I see my book as complementary to those out there.
Given that I am belatedly giving the credit to Jennings and sociol-
ogists for the creation of network science, one should consider social
network analysis as the foundational approach. In that, Wasserman’s
and Faust’s classic is a must read23.
Post-1998 network science arguably took off because the innova-
tions from sociology were picked up by physicists24,25, who inspired
other fields with their quest for universal laws. It is no wonder that
there exists a plethora of books26,27,28 and review articles29 taking
the physics angle on network science. Among these, a few certainly
stand out. Barabási’s book30 towers in accessibility and clarity, while
Newman’s work is probably the most complete and in-depth31.
Physicists also have a good track record in publishing books for the
wider audience32,33, not necessarily with a scientific background in
mind.
Given the reliance on computational tools and the need of process-
ing large amounts of data, the computer science angle should not be
ignored34. A great favorite of mine combines the computer science
methodology with applications in economics35. If you need yet an-
other proof of the breadth of approaches in network science, consider
that another major book on the topic was authored by a chemist36.
The natural question now is: if there are already so many network
science books and they are all great, what is the need of this one
you’re reading? Is it just for updating with the newest developments
in the field? Not really. I hope you noticed that, when presenting the
other network science books, I never introduced them as books writ-
ten by a network scientist. This was not by accident. My impression
is that these books are aimed at introducing people from a variety of
disciplines into the skills and tools of network science, rather than
