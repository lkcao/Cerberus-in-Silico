# XIV Useful Resources > Data & Tools > Libraries

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 770-777. Cite as [Atlas/405_libraries.md p.N].

<!-- p.770 -->
53
Data & Tools
A professional worker is only as good as the tools they have and
their mastery of them. Thus, knowing where to find the best tools is
the first necessary step for being a good network scientist. The tools
aren’t going to do the job for you, but without them you’re just a
person armed with lots of good intentions. The aim of this chapter is
to kickstart you to your career. I will give you a brief overview of the
software libraries and programs one can use to analyze and visualize
networks, point you to useful online resources – especially to find
new data sources –, and briefly discuss some of the most famous
graph data you will find in the literature.
You might have already seen some of these resources here and
there mentioned throughout the book. For instance, the vast majority
of the exercises rely on you using Networkx, while in Part XIII I
heavily relied on the knowledge of what Cytoscape and Gephi can do
for network visualization.
53.1
Libraries
It might be my bias as a computer scientist showing, but my opin-
ion is that, if you want to have a career in network science, the first
thing you have to look at is libraries that help you programming your
custom network analyses. There are many fully fledged software pro-
grams, with their graphical interfaces and ready-to-use implemented
analyses, but I don’t think you’re really going to be a complete net-
work scientist if you only rely on them. At some point, you will find
out something you cannot do with them, and you’ll need to roll up
your sleeves and get your hands dirty with programming. If you start
by learning the libraries, instead, you can always have the option of
lazily use another software for all the trivial tasks that don’t need any
specific customized contribution.

<!-- p.771 -->
data & tools
771
1 Aric Hagberg, Pieter Swart, and Daniel
S Chult. Exploring network structure,
dynamics, and function using networkx.
Technical report, Los Alamos National
Lab.(LANL), Los Alamos, NM (United
States), 2008
2 https://networkx.github.io/
Networkx
I start by dealing with Networkx1,2. Networkx is a Python library
implementing a vast array of network algorithms and analyses. Net-
workx is – as far as I can tell – the most popular choice for students
approaching network analysis tasks. I think it’s a generalist tool that
is not the best at anything specifically, but good enough at everything.
One downside is that it is the library struggling with computational
efficiency the most, but it is the most complete and popular. If this
were a chapter about cinema, Networkx would be Steven Spielberg:
everybody knows him, every movie he makes is good but not really
great, but it’s a bit of a boring choice as a favorite director.
10-1
100
101
102
103
LPA
FG
Running Time (s)
Algorithm
iGraph
Networkx
Figure 53.1: The running times
for different implementations
of community discovery algo-
rithms in Networkx (red) and
iGraph (blue).
As I mentioned, the biggest issue of Networkx is efficiency. Net-
workx is mostly implemented in Python, and it’s so large it is impos-
sible for the maintainers to guarantee high code standards through-
out the library. Thus you might end up waiting for hours – or days! –
for an operation that would take other libraries few seconds to com-
plete. For instance, Figure 53.1 compares the running times – on the
same network with ∼100k nodes and on the same machine – of the
label propagation and fast greedy modularity community discovery
algorithms between Networkx and iGraph. Note the logarithmic
scale on the y axis, and despair. Thus, for any analysis with a high
time complexity – for instance frequent pattern mining – you should
definitely look somewhere else.
Another downside I stumbled upon is buggyness. You will often
find that the most obscure network functions are sometimes not
implemented correctly. I found myself having to switch library
because the graph isomorphism functions on labeled multigraphs
were just returning the wrong results. This is to be expected for a
vast library like this: bugs take time to be noticed, and their fixes to
be incorporated.
That is not to say that things aren’t improving. I hope that the
bug I stumbled upon is now corrected. And other examples of slow

<!-- p.772 -->
772
the atlas for the aspiring network scientist
3 Tiago P Peixoto. The graph-tool python
library. figshare, 2014b
4 https://graph-tool.skewed.de/
implementations are actually on par with state of the art implemen-
tation. It used to take impossibly long to generate LFR benchmarks
on Networkx, but when I checked on the current version at the time
of writing this chapter, I noticed no runtime difference with the
C binary provided by the original authors of the paper. Kudos to
Networkx on this!
Networkx comes with big strengths as well. First, it is very
pythonic, which means intuitive and easy to use – well, at least to
me and to all who are comfortable with Python’s style of doing stuff.
Second, as mentioned, it has really a broad coverage. You can tell
this was a tool made by network scientists. The array of functions
included in Networkx has no peers in any other library that I know.
Finally, it has a relatively decent ecosystem. Of course, not everything
can be implemented in Networkx. The developers need to choose
what to focus on. But it is a tool on which it is relatively easy to build.
Thus you can easily find packages expanding Networkx’s capabilities.
For instance, Networkx doesn’t have a way to find temporal commu-
nities, but researchers have built a library on top of Networkx to do
so.
graph-tool
If you want to stay in the domain of Python, the obvious alternative
to Networkx is graph-tool3,4 by Tiago Peixoto. Graph-tool is, to some
extent, the opposite of Networkx in almost every respect. For this
reason, it represents a perfect complementary tool.
Graph-tool has several weaknesses. Many are connected to its
strengths. For instance, one major strength of graph-tool is its effi-
ciency: it is really fast in computing almost anything. This is due to
the fact that it is one of the very few libraries I know that actually
has parallel implementations of the network algorithms. This means
that, if you are on a machine with multiple cores – which is to say,
your computer is not older than fifteen years –, your analyses are
going to run much faster because each of your cores will be involved
in the computation. This comes at the downside of requiring some
non-trivial technical expertise when dealing with it. I have had stu-
dents who had to give up on some parts of their projects because
they could not install graph-tool.
The other weakness is its incompleteness. Graph-tool is nowhere
near Networkx when it comes to offering network analysis tools. This
is due to the fact that graph-tool is practically a one man show. Tiago
has made a godly amount of work for one person, but he is still one
human. On the other hand, this is linked to a strength as well. There
might not be many functions implemented in graph-tool, but the

<!-- p.773 -->
data & tools
773
5 Gabor Csardi and Tamas Nepusz. The
igraph software package for complex
network research. InterJournal, Complex
Systems, 1695(5):1–9, 2006
6 https://igraph.org/
ones that are there benefit from having a single mind behind them.
The aforementioned issue I had with the bugs in labeled multigraph
isomorphism was solved by simply using graph-tool.
Moreover, getting into Tiago’s frame of mind is necessary to use
graph-tool. You need to understand the way he does things in order
to be able to do them as well. Things like function naming, object
types, parameter passing – what you call the interface of the library –
are not as pythonic and intuitive as in Networkx.
Figure 53.2: A network vi-
sualization generated with
graph-tool.
The final strength of graph-tool is in visualization. I typically use
other programs to visualize graphs, but it is undeniable that graph-
tool is lightyears ahead any other library you can think of. Figure
53.2 is an example of what you can do with only minimal effort.
If you want to stay in Python and have performance and a bundle
of graph utilities – rather than a hand-holding library who thinks for
you, but also limits you – graph-tool is the way to go. Graph-tool is,
in my movie director analogy, Werner Herzog. Extremely prolific and
productive, but you already know that everything you’re going to see
will be heavily influenced by his charming accent.
iGraph
Among all the alternatives, iGraph5,6 is certainly the most versatile
tool. It combines the strengths – and weaknesses – of Networkx and
graph-tool. On the one hand, it is a surprisingly complete tool with
lots of implemented functions – just like Networkx –, and it is pretty
efficiently written – like graph-tool. Other advantages reside in the
fact that the library is available on a vast array of platforms: you can
use it both in Python and in R. You can even import it directly as a
C library. Thus, if you are capable of writing in C, you can probably
cook up a customized analysis using the power of iGraph that cannot

<!-- p.774 -->
774
the atlas for the aspiring network scientist
be beaten in terms of running time.
That said, iGraph is not the be all end all of network analysis. As
I mentioned, it is available on R. In fact, I’d venture the guess that it
was developed primarily for R. And I am personally incompatible
with R – some people love it, others like me cannot really understand
it. To me, the interface of the library makes no sense. Function names,
parameter passing, how things are stored and retrieved from objects:
it is all in R style, which my brain unfortunately translates to “in-
comprehensible randomness”. The fact that it is possible to import
iGraph in Python should not fool you: it is not pythonic at all, and
the Python code you end up writing while using iGraph doesn’t even
look like Python (for some it is a plus, but not for me). You’ve been
warned.
An ironic note of merit to the documentation. Writing documen-
tations is hard. Reading and understanding them is, at least for a
dense researcher like me, even harder. Luckily, sometimes iGraph’s
documentation brightens your day with timeless comedic gems such
as:
layout_on_sphere places the vertices (approximately) uniformly on
the surface of a sphere, this is thus a 3d layout. It is not clear however
what “uniformly on a sphere” means.
Gee, thank you, it’s refreshing to see that not even who developed
this function knows what the function is doing. Continuing my
movie directors analogy, iGraph is David Lynch: probably the only
one able to do what he is doing, but good luck knowing what’s going
on when you look at something made by him.
The fact that I’m badmouthing iGraph so hard and yet I am includ-
ing it in the book and I use it should really convince you that it is a
fundamental tool. If I could live without it – trust me – I would. But I
can’t, because sometimes it is the only thing that will save you.
Julia
Julia is a more recent alternative to Python. Like Python, it is a
general purpose programming language, but it is particularly geared
towards numerical analysis and so it is useful for data science. I
call this section “Julia” rather than using the specific name of the
library because Julia’s library design is minimalist and modular. Each
library will implement only a very specific set of things and you will
find yourself having to import several libraries to make a complete
network analysis pipeline. The libraries you’d find yourself using
most often for your tasks are:
• Graphs.jl (https://juliagraphs.org/Graphs.jl/stable/) for
basic graph models and operations;

<!-- p.775 -->
data & tools
775
7 Pauli Virtanen, Ralf Gommers,
Travis E Oliphant, Matt Haberland,
Tyler Reddy, David Cournapeau, Ev-
geni Burovski, Pearu Peterson, Warren
Weckesser, Jonathan Bright, et al. Scipy
1.0: fundamental algorithms for sci-
entific computing in python. Nature
methods, pages 1–12, 2020
8 https://www.scipy.org/
9 https://pandas.pydata.org/
• GraphIO.jl (https://github.com/JuliaGraphs/GraphIO.jl) to
read/write graphs to/from memory;
• A bunch of libraries for plotting (https://juliagraphs.org/
Graphs.jl/stable/first_steps/plotting/);
• A bunch of libraries if you want to have weighted or heteroge-
neous graphs (https://juliagraphs.org/Graphs.jl/stable/
ecosystem/graphtypes/);
• Laplacians.jl (https://danspielman.github.io/Laplacians.jl/
dev/) for some specific advanced linear algebra operations;
• And others that you can find in the JuliaGraphs GitHub repository
collection (https://github.com/orgs/JuliaGraphs/repositories).
The advantages of Julia are that, in general, code will run faster
than Python, all things being equal – I’ll show an example later.
Also, some of the code that has been implemented in Julia cannot be
found anywhere else – at least that I know of. For instance, I know
of no other way to get Laplacian solvers than using Laplacians.jl
(unless I were to implement them myself, obviously). Julia comes
at the disadvantages that it compiles on the fly, so the first time you
run a piece of code it might take a long time, while you wait for
the compilation. Also, Julia’s programming logic is different than
Python. If you come from Python you will sometimes be surprised
by the behavior of Julia, findings in your variables unexpected values
because of how and where they were initialized. Julia for me is like
Ari Aster: the hot new kid on the block who’s doing amazing stuff,
but you wonder whether you’ve become too old for that.
Torch Geometric
One thing you should always remember is that networks and graphs
are, at the end of the day, matrices – remember Chapter 8. I try
to ignore this fact as much as I can, but it is an undeniable truth.
Sometimes, the best thing you can do is to treat them as such, and
to start doing some good old linear algebra. Which means that your
toolbox can include specialized software like Matlab or Octave. There
are in fact, network scientists who are able to do everything they
need to do exclusively in these programming environments. I always
look at them in awe, not knowing if I do so out of being fascinated or
terrified by them.
If you are using Python, you cannot live without learning at least
the basics of Numpy and Scipy7,8, especially when it comes to use
sparse matrices. Pandas9 is a good tool as well, because you can

<!-- p.776 -->
776
the atlas for the aspiring network scientist
use it to pivot effortlessly between dealing with networks as edge
lists and as matrices. Networkx can convert to and from its data
structures into Numpy, Scipy, and Pandas.
However, the real game changes is the ability of performing ma-
trix operations on GPUs. If the algorithm you’re running can be
expressed as a series of matrix multiplications, then you should
load your graph onto your graphic card using PyTorch Geometric
(https://pytorch-geometric.readthedocs.io/en/latest/) and get
it done stupendously efficiently. The downside is that you need to get
the whole GPU computing stack to work: get Torch to work, install
your GPU compute libraries (such as CUDA) and so on. This can be
daunting, but the rewards are incredible.
To give you an idea, I tried to calculate the effective resistance on
a graph of 3, 000 nodes in all the frameworks I could. Figure 53.3
shows you how much time they took. I don’t include graph-tool
because it doesn’t have a native way of calculating effective resistance
and so you’d do it in numpy/scipy anyway. The runtimes I include
here are only for the calculation of the matrix, and they do not take
into account the read/write time nor the building of the basic data
structure – but it does count the calculation of the Laplacian.
10-1
100
101
102
103
Octave
Networkx
R
Numpy
Julia
Torch (GPU)
Torch (CPU)
Running Time (s)
Approach
Figure 53.3: The running times
(y axis) to compute the effective
resistance matrix in different
frameworks (x axis and bar
color).
Note that the figure has a logarithmic y axis. This shouldn’t be
taken as a formal benchmark, you know this operation might be a bit
weird because the CPU version of torch geometric was faster than the
GPU one. Another reason is that, normally, Octave is good for matrix
operations, but its pseudoinverse is very slow, taking 3 minutes.
However, just to give an idea, Networkx takes 60 seconds, but you
can cut that by a factor of ten to 6 second with a pure numpy/scipy
operation – or working with Julia, which has a slight edge over
numpy. You can cut by another factor of ten to 0.6 seconds (!!) using
torch geometric.
So working with torch geometric is like watching an Alex Garland
movie: you know you’re going into the deep end, Ex Machina style.

<!-- p.777 -->
data & tools
777
10 Jure Leskovec and Rok Sosiˇc. Snap: A
general-purpose network analysis and
graph-mining library. ACM Transactions
on Intelligent Systems and Technology
(TIST), 8(1):1–20, 2016
11 https://snap.stanford.edu/
12 Matteo Magnani, Luca Rossi, and
Davide Vega. Analysis of multiplex
social networks with r
13 https://cran.r-project.org/web/
packages/multinet/index.html
14 https://pypi.org/project/uunet/
15 Jeff Alstott and Dietmar Plenz Bull-
more. powerlaw: a python package for
analysis of heavy-tailed distributions.
PloS one, 9(1), 2014
16 https://github.com/jeffalstott/
powerlaw
17 Giulio Rossetti, Letizia Milli, and
Rémy Cazabet. Cdlib: a python library
to extract, compare and evaluate
communities from complex networks.
Applied Network Science, 4(1):52, 2019
18 http://cdlib.readthedocs.io
19 Giulio Rossetti, Letizia Milli, Salvatore
Rinzivillo, Alina Sîrbu, Dino Pedreschi,
and Fosca Giannotti. Ndlib: a python
library to model and analyze diffusion
processes over complex networks.
International Journal of Data Science and
Analytics, 5(1):61–79, 2018
20 http://ndlib.readthedocs.io
21 http://dynetx.readthedocs.io
Other
Networkx, graph-tool, iGraph, and Torch Geometric are the four
horsemen of network analysis: most of the times, if you need a
library, one of them will cover you. That is not to say they are the
only things you should know. Here I group a bunch of miscellanea
that could come in handy sooner of later.
There are a few competing libraries for doing network analysis.
Stanford Network Analysis Project10,11 (SNAP) comes to mind. This
is another C++ library, thus it competes more directly with iGraph.
It is owned by a research group at Stanford, which is both a blessing
and a curse. It contains mostly implementations of the analyses
developed in that research group, which are great and extremely
useful. This, however, comes to the cost of completeness. It is very
focused.
Specializing on multilayer networks, there’s the Multinet pack-
age12. This will help you deal with this complex data format, and it
has versions for both R13 and Python14.
Then there are packages that provide specialized utilities. There
are probably more out there than I can count, so I’m making only
one example to make you aware of the wealth of useful things that
you could find. The powerlaw package15,16 allows you to perform
statistical testing to verify whether your degree distribution is really
a power law and cannot be explained by more mundane generating
processes. It is what we rely on in Section 9.4.
Other notable libraries include:
• CDlib17,18, specializing on implementing community discovery
algorithms. It includes more than 50 of them, plus around 30
quality functions you can use to evaluate them (Chapter 36);
• NDlib19,20, focusing on models of epidemics/spreading events on
networks (Part VI);
• DyNetX21, which extends networkx adding to it the ability of
dealing with temporal/dynamic networks.
53.2
Software
So far, we’ve seen software libraries: additional packages for pro-
graming languages that you can use to code your own solutions to
network analysis problems. Sometimes, you instead want a fully-
fledged software, possibly with a graphical user interface, to operate
a set of standard operations. This is what we deal with in this sec-
tion.
