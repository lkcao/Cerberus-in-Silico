# Introduction > How This Book Approaches Complexity

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 13-15. Cite as [Atlas/004_how_this_book_approaches_complexity.md p.N].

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

<!-- p.14 -->
14
the atlas for the aspiring network scientist
37 https://www.
networkscienceinstitute.org/phd
38 Roberto Busa. Index thomisticus sancti
thomae aquinatis operum omnium
indices et concordantiae in quibus
verborum omnium et singulorum
formae et lemmata cum suis frequentiis
et contextibus variis modis referuntur.
1974
39 Amedeo Cappelli, Michele Coscia,
Fosca Giannotti, Dino Pedreschi, and
Salvo Rinzivillo. The social network of
dante’s inferno. Leonardo, 44(3):246–247,
2011
40 Michele Coscia and Viridiana Rios.
Knowing where and how criminal
organizations operate using web
content. In Proceedings of the 21st ACM
international conference on Information and
knowledge management, pages 1412–1421,
2012
examining network science from within.
There are now PhD programs for network scientists37, but they
are only a handful years old, meaning that there are only a few grad-
uates coming out of them and they do not have yet the time or the
experience to write a network science book. Worse still, I believe
there are even fewer master and bachelor programs in network sci-
ence, if any. This means that every book you can find on network
science is a sort of “something/network science”, with that some-
thing being sociology, physics, computer science, archaeology, or
other.
This book has the – probably overambitious – aim of being no
“slash something”. It wants to be a pure breed: just a network science
book. In other words, the difference between this and the other books
is that this book considers “network science” not as something one
attaches to another discipline, but rather it is a discipline in itself.
People can – and should! – be trained from scratch in it.
I believe my background is as close as it could be to the right mix
that network analysis requires. I am a digital humanist, a field pio-
neered by Busa38 which focuses on the digital processing of content
produced by humans. This is to say: the computer-mediated manipu-
lation and analysis of symbols representing different facets of reality
– which are not necessarily mathematical – and their connections. If
this sounds familiar, it is because this is the exact characterization
of network science as the key or representing and understanding
complexity that I adopted in this introduction.
By the time I started a PhD, there was no one offering it in net-
work science – or digital humanities – so, formally, I am a computer
scientist as well. However, from day one, I immersed myself in net-
work science literature in all its facets – physics, computer science, so-
ciology – armed with my digital humanities toolbox. I designed new
network science algorithms and at the same time studied Dante’s In-
ferno as a complex network39; I scouted for laws in complex systems
whilst fighting Mexican drug traffic40. Everything I did was in an
attempt to be an all-round network scientist. And this is the same hat
I’m wearing as the author of this book.
If I do so, it is because I am intimately convinced that network
science is truly a special field. This is not only because, as I opened
this introduction, relations are what I consider being a fundamental
way to understand reality. That consideration is only the beginning:
it caused network science to have its complex and multifaceted origin
story – combining all the fields that I’ve been mentioning so far.
By birthing out of many different scientific – and non-scientific! –
disciplines, network science is truly a method to grasp emergence.
Connecting to the first section of this introduction, it should now

<!-- p.15 -->
introduction
15
41 Henri Poincaré. The foundations of
science. 1913
42 Kurt Gödel. Über formal unentschei-
dbare sätze der principia mathematica
und verwandter systeme i. Monatshefte
für mathematik und physik, 38(1):173–198,
1931
43 Douglas R Hofstadter. Gödel, Escher,
Bach. Harvester press Hassocks, Sussex,
1979
44 Boy, writing a version 2 of this book
really makes me feel even older.
45 Connecting the symbols of network
science, maybe?
46 https://archive.defense.gov/
Transcripts/Transcript.aspx?
TranscriptID=2636
be clear why I consider network science important, and a truly
network science book necessary: it is our best shot at building a
collective understanding of all human knowledge, and such attempt
needs to be approached with the proper humility of those who are
not expert in anything else but gluing together the pieces created by
the real experts.
That said, I don’t want to oversell the importance of network sci-
ence. If what I said is really true, it means that we can represent any
– or at least most – aspects of reality as mathematical symbols and
we can manipulate them with the mathematical tools of computer
and network science. Which means that a complete understanding
of them is necessarily out of reach. Not just because, as Poincaré
would put it, “the head of the scientist, which is only a corner of the
universe, could never contain the universe entire”41. Rather, because
Gödel taught us that there is a strong bound of what is tractable
in a formal system42. At some point, even when you represent the
entirety of reality as interconnected mathematical symbols, you will
need to jump out and look at the loops from the outside43. No book
can really give you a scientific road map on how to do so.
1.4
What is in This Book?
This is all fine and dandy but, at the end of the day, what does this
book contain?
At a general level, it contains the widest possible span of all that
is related to network science that I know. It is the result of twelve
sixteen44 years of experience that I poured on the field. Virtually any
concept that I used or that I simply came to know in these fifteen
years is represented in at least a sentence in this book.
As you might expect, this is a lot to include and would not fit
a book, not even a ∼800 pages like this one. By necessity, many –
if not all – of the topics included in this book are treated relatively
superficially. I would not say that this book would provide you what
you need to know to be a network scientist. But it would point you
to what you need to know45. To borrow from Rumsfeld46: the book
provides little to no known knowns, but it will provide you with all the
known unknowns in network science – so that your unknown unknowns
are aligned with those of everyone else. After internalizing this book,
you will know what you don’t know; you will be handed all the tools
you need to ask meaningful questions about network science in 2025.
You can go to the other books or to any other article, and find the
answers. Or you can figure out the answer yourself.
That is why I decided to call this book an “Atlas”. It is the map
you need to set foot among networks and start exploring. An atlas
