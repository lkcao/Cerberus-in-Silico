# Introduction > What is in This Book?

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 15-18. Cite as [Atlas/005_what_is_in_this_book.md p.N].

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

<!-- p.16 -->
16
the atlas for the aspiring network scientist
doesn’t do the exploration for you, but you can’t explore without an
atlas. This is the book I wished I had fifteen years ago.
At a more specific level, the book is divided in fourteen parts.
Part I provides the basics for the background knowledge to be a
good network scientist. You need to know probability theory,
statistics, machine learning, and linear algebra. That’s the basic
mental toolbox to handle networks. There are no networks in this
part, so if you already have a good foundation in these fields you
can skip it.
Part II teaches you what a graph is and how many features to the
simple mathematical model were added over the years, to em-
power our symbols to tame more and more complex real world
entities. Finally, it pivots perspectives to show an alternative way
of manipulating networks, via matrices.
Part III is a carousel of all the simplest analyses you can operate
on a graph. These are either local node properties – how many
connections a node has –, or global network ones – how many
connections on average I have to cross to go from one node to
another. We see that some of these are easy to calculate on the
graph structure, while others are naturally solved by linear algebra
operations. Shifting perspectives is something you need to get
used to, if you want to make it as a network scientist.
Part IV uses some of the tools presented in the previous part to build
slightly more advanced analyses. Specifically, it focuses on the
question: which nodes are playing which role in the network?
And: can we say that a node is more important than another? If
you want to answer these questions, you need to relate the entire
network structure to a node, i.e. to use fully what Part III trained
you to do.
Part V teaches you the main approaches for the creation of synthetic
network data. It explores the main reasons why we want to do
it. Sometimes, it is because we need to test an algorithm and we
need a benchmark. Alternatively, we can use these models to
reproduce the properties of real world networks we investigated in
the previous parts, to see whether we understand the mechanisms
that make them emerge.
Part VI starts considering not just network structures, but events on
networks. That is, your nodes and your edges represent real world
entities that actually do something, rather than simply connecting
to each other. Specifically, Part VI deals with things spreading
through a network: when a node is affected by something, it

<!-- p.17 -->
introduction
17
has a chance to pass it to its neighbors via its connections. This
something might be a disease in epidemiological models, or a
behavior in sociological ones.
Part VII evolves the idea of dynamic events on networks. In Part
VI, we assumed that the network structure was unchanging: it
was a timeless snapshot of reality and all nodes and connections
are eternally the same. In Part VII, we acknowledge that things
change: if two nodes are not connected today, they might connect
tomorrow. We investigate which techniques allow us to make a
good guess on which connections we will observe in the future, on
the basis of the ones we are observing now.
Part VIII performs another leap: up until now, we mostly inhabited
an ideal world. We assumed we could model phenomena and
cleanly gather insights. Here, we have our first impact with the
real world. How do networks look like when you gather them via
experiments and/or observations? Often, they don’t look at all like
the ones from your models. The only expectation that reality meets
is its inability to meet expectations. This part trains you in the art
of cleaning real world data to obtain something passable that can
be fed to your neat theories and analyses.
Part IX opens the Pandora’s Box of the level of analysis that is the
most interesting and probably the one with which you will strug-
gle most of the time: the mesoscale. The mesoscale is what lies
between local node properties and global network statistics. This
includes – but is not limited to – questions such as: does my net-
work have a hierarchical structure? Is there a densely connected
core surrounded by a sparsely connected periphery? Do nodes
consider other nodes’ properties to decide whether to connect to
them?
Part X continues the exploration of the mesoscale. It needs to be
split off Part IX because there is one mesoscale analysis that has
dominated all other subfields in network science: community
discovery. Community discovery is the network equivalent of
what clustering is for machine learning: the task of dividing
nodes in a network into groups. Nodes in the same groups are
densely connected to each other, more so than with nodes in
different groups. Or so people would lead you to believe. The fact
that there are literally thousands of papers proposing different
algorithms to tackle this problem should be a hint at the fact that
things might not be as simple.
Part XI takes a steep turn into the realm of computer science. It deals
with graph mining: a collection of techniques that allow you to

<!-- p.18 -->
18
the atlas for the aspiring network scientist
discover patterns in your graph structure, even if you are not sure
about what these patterns might look like or hint at. It is what we
would call “bottom-up” discovery. This is where you’ll find a deep
dive on graph neural networks, which is one of the fastest moving
subfields of network science at the moment.
Part XII comprises a branch of network science that deals with
analyzing the network structure as a whole. This is not simply
providing summary statistics about the entire network like you’d
find in Part III, but trying to embed the entire structure into a
more advanced analysis. For instance, you’d deal with networks
defining a complex non-Euclidean space.
Part XIII includes a few tips and tricks for an aspect of network sci-
ence that is rarely covered in other books: how to browse/explore
your network data and how to communicate your results. Specifi-
cally, I will show you some best practices in visualizing networks.
I am a visual thinker and, sometimes, patterns and ideas about
those patterns emerge much more clearly when you see them,
rather than scouting through summary statistics. Moreover, net-
work science papers thrive on visual communication and a good
looking network has an amazing chance of ending up in the cover
of the journal you’re publishing on. It is a mystery to me why you
would not spend some time in making sure that your network
figures are at least of passable quality. Moreover, even if we are
all primed to think dots and lines when it comes to visualizing a
graph, you should be aware of the situations in which there are
different ways to show your network.
Part XIV is a final collection of miscellanea that can help you to
venture out in the real world of network analysis. It contains a
quick discussion of the applications of network science I find most
interesting, and a repository of tools you might need to kickstart
your career.
1.5
What’s New in Version Two
This is the second edition of the book. I decided to update the book
because there were many things I found unsatisfactory with the
first edition. Here I’m letting you know what’s new besides making
the introduction slightly less tongue-in-cheek – so that, if you al-
ready read version one, you know where to check for what you have
missed.
The first thing I greatly expanded was the introductory part. In
version one, I only had a chapter on probability theory. The book
