# XIV Useful Resources > Data & Tools > Software

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 777-783. Cite as [Atlas/406_software.md p.N].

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

<!-- p.778 -->
778
the atlas for the aspiring network scientist
22 Paul Shannon, Andrew Markiel,
Owen Ozier, Nitin S Baliga, Jonathan T
Wang, Daniel Ramage, Nada Amin,
Benno Schwikowski, and Trey Ideker.
Cytoscape: a software environment
for integrated models of biomolecular
interaction networks. Genome research, 13
(11):2498–2504, 2003
23 https://cytoscape.org/
24 Michael Bostock and Jeffrey Heer.
Protovis: A graphical toolkit for visual-
ization. IEEE transactions on visualization
and computer graphics, 15(6):1121–1128,
2009
25 Michael Bostock, Vadim Ogievetsky,
and Jeffrey Heer. D3 data-driven
documents. IEEE transactions on
visualization and computer graphics, 17
(12):2301–2309, 2011
26 https://d3js.org/
27 Ulrik Brandes, Markus Eiglsperger,
Jürgen Lerner, and Christian Pich. Graph
markup language (GraphML). 2013
28 John Punin and Mukkai Krishnamoor-
thy. Xgmml (extensible graph markup
and modeling language), 2001
For Visualization
By far, the software I use the most is Cytoscape22,23. Mostly, I use it
for network visualization. The visual style of Cytoscape is based on
the Protovis Java library24, which is one of the ancestors of D325,26 –
and it shows. The visual style of Cytoscape is really good, and you
can customize a large quantity of visual attributes relatively easily.
Cytoscape supports some basic network analysis. You can calcu-
late a bunch of node, edge, and network statistics, the ones you’d
come up first in your exploratory data analysis phase – nothing too
fancy. This analytic capability is mostly there only to allow you to use
node and edge statistical properties to augment your visualization.
Since version 3.8, Cytoscape shows fewer plots. For instance you
cannot see any more the distribution of shortest path lengths. More-
over, I can’t seem to be able to show them in a log-log scale – it was
possible before. However, the graphical quality of the plots greatly
improved, and now they are interactive, allowing you to manipulate
them to select nodes in the networks.
Another major strength of Cytoscape is its good selection of plug-
ins. Just like Networkx, it supports a healthy ecosystems of contrib-
utors. The Cytoscape community skews heavily on the biological
network crowd: protein-protein networks, gene interactions, and
the like. Thus, if you’re part of that community, you will likely find
everything you need for Cytoscape. If you’re not part of that commu-
nity, the coverage is a bit more spotty.
Cytoscape comes with an API interface and a console. This means
that you can write your customized piece of code that can use Cy-
toscape as a utility to augment your visualizations. I haven’t tested
it myself, but it is a nice option to have, if you’re the tinkerer kind
of analyst. Moreover, Cytoscape understands relatively advanced
graph file formats such as GraphML27 and XGMML28. These are
XML dialects specifically developed for graphs. They allow you to
store a comprehensive list of node and edge attributes, which you
can use to directly encode how your graph is supposed to look like.
This means that you can transport your Cytoscape visualizations to
any other software which understands them.
Finally, on the downsides, two more quick notes. First, it is a bit
annoying to install, because at any given time it will rest on the pre-
vious long term support Java version (at the time of writing it is Java
11, but for most of 2020 you needed Java 8, which came out in 2014
– i.e. you were running 6 year old code). Second, I find Cytoscape
to be a bit on the buggy side, with random mouse focus fails when
selecting/editing text/nodes. This might be my personal experience
using it on Linux, which is probably not as well supported as the ver-

<!-- p.779 -->
data & tools
779
29 Mathieu Bastian, Sebastien Heymann,
Mathieu Jacomy, et al. Gephi: an open
source software for exploring and
manipulating networks. Icwsm, 8(2009):
361–362, 2009
30 https://gephi.org/
31 Manlio De Domenico, Mason A
Porter, and Alex Arenas. Muxviz: a tool
for multilayer analysis and visualization
of networks. Journal of Complex Networks,
3(2):159–176, 2015c
32 http://muxviz.net/
33 Seth Tisue and Uri Wilensky. Netlogo:
A simple environment for modeling
complexity. In International conference on
complex systems, volume 21, pages 16–21.
Boston, MA, 2004
34 https://ccl.northwestern.edu/
netlogo/
sions for other major OS platforms. In any case, things have greatly
improved over the years, so I like the directions in which it’s going.
Cytoscape is, in other words, Peter Jackson: he might not be perfect,
he might have defects, but boy are his movies nice to look at!
The main alternative to Cytoscape is Gephi29,30. In fact, calling
it an “alternative” might even be unfair: my sense is that Gephi is
actually more popular than Cytoscape among network scientists.
However, that is not what I started using during my PhD and so
I never ended up installing it. So I don’t have any specific way to
compare their relative strengths and weaknesses. Chances are that,
for 99% of visualization tasks you will find yourself doing, the two
programs can be considered equivalent. Gephi is like Guillermo Del
Toro: I am unable to tell him apart from Peter Jackson. Regarding the
topic of file formats, Networkx can read the GEXF file format, which
is the one Gephi uses to save your network visualizations.
Muxviz31,32 is another great piece of software. Muxviz covers
a slightly different angle from Cytoscape or Gephi. First, even if I
classify it in the visualization subsection, it is much more analysis-
oriented. In fact, it requires a lot of analytical power installed on your
machine (Octave and R for instance). And you might find yourself
using the command line interface more than the graphical interface.
In this sense, it could have been listed as a library in the previous
section.
More importantly, Muxviz is much more specialized. It has a
specific focus on multilayer networks (Section 7.2). Which is a good
thing, because Cytoscape is not very good for visualizing them.
As far as I know, with Cytoscape the only choice you have is to ei-
ther visualize them with a multigraph, or visualizing one layer at a
time and then use a lot of elbow grease to piece the layers together.
Muxviz, instead, supports them natively, and it is thus a very comple-
mentary choice if you want to be prepared for all the layers life will
throw at you.
Finally, there’s NetLogo33,34. I frankly don’t know where to clas-
sify it, because it is a weird mix of everything. First and foremost,
NetLogo is a programming language. It is explicitly designed to
facilitate the simulation of agent-based models. This includes all sorts
of models, not necessarily the ones involving a network. Thus it is a
more general tool, which allows you to do more than what this book
focuses on.
Secondarily, you can use NetLogo for visualizing the effects of
specific network processes. If you follow the link I provide, you can
access NetLogo Web, a collection of simulations programmed in
NetLogo that allows you to play with a bunch of different models.
For instance, you can run a SIR model (Section 20.3), modifying its

<!-- p.780 -->
780
the atlas for the aspiring network scientist
35 Wouter De Nooy, Andrej Mrvar, and
Vladimir Batagelj. Exploratory social
network analysis with Pajek. Cambridge
University Press, 2018
36 http://mrvar.fdv.uni-lj.si/pajek/
37 Stephen P Borgatti, Martin G Everett,
and Linton C Freeman. Ucinet for
windows: Software for social network
analysis. 2002
38 https://sites.google.com/site/
ucinetsoftware/home
parameters and tracking the effects of your actions. NetLogo is a
godsend for all visual thinkers who need to see things happening in
front of them to really understand them.
For Analysis
There are many pieces of software out there that will allow you
to perform network analysis and are commonly used by network
professionals. They are far more than I can include here. So I will
limit myself to those with which I had some personal experience.
The programs I talk about here are the ones that primarily pro-
vide analytic power. You can visualize networks with them, but
you should not do that. Their visualization capabilities are not the
main focus of the software, and are there mostly for you to get a
quick sense of what sort of analyses you should ask the program to
perform.
I think the program for network analysis I stumble the most upon
in the literature is Pajek35,36. Pajek allows you to perform a vast array
of network analysis, ranging from classical social science ones, to
more computer science-y ones – like community discovery. Pajek
comes in different versions: Pajek, Pajek XXL, and Pajek 3XL. The
main difference between the versions is the capability of handling
larger and larger networks. The idea is that you would perform
the memory-intense analyses on the XL versions of Pajek and then
import the results for further investigation in the standard version of
the program.
Pajek is such a popular program that its own specific file format
is compatible with most of the software libraries I mentioned earlier.
Both Networkx and iGraph have functions that will allow you to
import networks saved in Pajek’s file format. Pajek is Lars von Trier:
perfect for geeking out every possible detail, but not the prettiest
thing to look at.
A popular alternative from Pajek is UCINET37,38. UCINET’s
strength is in its deep dive into the social branch of social network
analysis. It is possibly the most comprehensive tool for social scien-
tists to use.
As a result, its coverage of the more computer science and physics
branches is less than optimal. UCINET works best with small net-
works, it is not particularly well optimized for large scale analysis,
and will lack some of the typical algorithms you might expect to find
after reading this book. However, my biggest gripe with it is prob-
ably the fact that – differently from almost everything I mentioned
so far – UCINET is not a free program. If you’re a full time student,
it will cost $40. UCINET is George Méliès: an immortal classic, but

<!-- p.781 -->
data & tools
781
39 Derek L Hansen, Ben Shneiderman,
and Marc A Smith. Analyzing social media
networks with NodeXL: Insights from a
connected world. Morgan Kaufmann, 2010
40 http://nodexlgraphgallery.org/
probably not the style you want to adopt in 2024.
Finally, I should mention NodeXL39,40. NodeXL is a weird animal,
which lives on the border between being a software analysis tool
with a graphical user interace like Pajek, and a library like NetworkX.
NodeXL is a graphical front-end that integrates network analysis
into Microsoft Excel. Excel is a phenomenal tool, easily the best and
most used software Microsoft has ever written. Excel allows you
to perform powerful and sophisticated analysis tasks. There are
people whose entire careers could be summed up by a handful of
painstakingly crafted Excel spreadsheets. So it is no wonder that
there is demand for integrating network analysis in Excel. NodeXL
fills that niche.
Community Discovery
I create this special subsection to focus exclusively of implementa-
tions of algorithms solving the community discovery problem. This is
easily the largest subfield of network analysis. Thus this subsection
satisfies two needs. First, it gives you an idea about the immense
wealth of code that cannot find space in generic libraries/software.
Second, it contains the necessary references to the algorithms I con-
sider in my algorithm similarity network that was included in Section
35.6.
The way this subsection works is as follows. Now I will list a
bunch of labels that are consistent with Figure 35.15. For each label,
I tell you where to find the implementation I used to build that
figure. The general disclaimer is that, of course, some of these links
are bound to break in the future. I accessed them last time around
November 2018, so the Internet Archive could help.
• edgebetween, fastgreedy, hrg, labelperc, leadeig, louvain, spinglass,
walktrap: igraph implementation in R (https://igraph.org/r/).
• mcl: https://www.micans.org/mcl/#source.
• tabu, extr: options #5 and #6 in http://deim.urv.cat/~sergio.
gomez/radatools.php.
• ganet, ganet+, moganet: http://staff.icar.cnr.it/pizzuti/
codes.html.
• ganxis: https://sites.google.com/site/communitydetectionslpa/.
• conclude: http://www.emilio.ferrara.name/code/conclude/.
• conga, copra, cliquemod, peacock: http://gregory.org/research/
networks/.

<!-- p.782 -->
782
the atlas for the aspiring network scientist
41 Santo Fortunato, Vito Latora, and
Massimo Marchiori. Method to
find community structures based on
information centrality. Physical review E,
70(5):056104, 2004
• mlrmcl: https://sites.google.com/site/stochasticflowclustering/.
• metis: http://glaros.dtc.umn.edu/gkhome/metis/hmetis/download.
• slpa, fluid, kerlin, kclique: networkx implementation in python
(https://networkx.github.io/documentation/stable/).
• pmm: http://leitang.net/heterogeneous_network.html.
• crossass: https://faculty.mccombs.utexas.edu/deepayan.chakrabarti/
software.html.
• demon: http://www.michelecoscia.com/?page_id=42.
• bigclam, agm: part of the SNAP library (https://snap.stanford.
edu/).
• hlc: http://barabasilab.neu.edu/projects/linkcommunities/.
• tiles: https://github.com/GiulioRossetti/TILES.
• oslom: https://sites.google.com/site/andrealancichinetti/
software.
• kmeans, dbscan, ward, agglomerative, spectral, meanshift, affinity,
birch: http://scikit-learn.org/stable/modules/classes.html#
module-sklearn.cluster.
• code-dense: https://link.springer.com/article/10.1007/
s10618-014-0373-y.
• moses, collapsed-sbm: https://sites.google.com/site/aaronmcdaid/
downloads.
• gce: https://sites.google.com/site/greedycliqueexpansion/.
• ilcd: http://cazabetremy.fr/rRessources/iLCD.html.
• svinet, mmsb: https://github.com/premgopalan/svinet.
• bnmtf: http://www.cse.ust.hk/~dyyeung/code/BNMTF.zip.
• rmcl: https://rdrr.io/github/DavidGilgien/ML.RMCL/man/ML_
RMCL.html.
• OLC: http://www-personal.umich.edu/~mejn/OverlappingLinkCommunities.
zip.
• cme-td, cme-bu: https://github.com/linhongseba/ContentMapEquation.
• edgeclust: http://homes.sice.indiana.edu/filiradi/Data/
radetal_algorithm.tgz.

<!-- p.783 -->
data & tools
783
42 Anand Narasimhamurthy, Derek
Greene, Neil Hurley, and Pádraig
Cunningham. Community finding in
large social networks through problem
decomposition. In Proc. 19th Irish
Conference on Artificial Intelligence and
Cognitive Science, AICS, volume 8, 2008
43 E Gabasova. The star wars so-
cial network. Evelina Gabasova’s
Blog. Data available at: https://github.
com/evelinag/StarWars-social-
network/tree/master/networks, 2015
44 Tom AB Snijders, Gerhard G Van de
Bunt, and Christian EG Steglich. In-
troduction to stochastic actor-based
models for network dynamics. Social
networks, 32(1):44–60, 2010
45 Gerhard G Van de Bunt, Marijtje AJ
Van Duijn, and Tom AB Snijders.
Friendship networks through time:
An actor-oriented dynamic statistical
network model. Computational &
Mathematical Organization Theory, 5(2):
167–192, 1999
46 CJ Rhodes and P Jones. Inferring
missing links in partially observed
social networks. In OR, Defence and
Security, pages 256–271. Springer, 2015
47 Karine Descormiers and Carlo
Morselli. Alliances, conflicts, and
contradictions in montreal’s street gang
landscape. International Criminal Justice
Review, 21(3):297–314, 2011
48 Siva R Sundaresan, Ilya R Fischhoff,
Jonathan Dushoff, and Daniel I Ruben-
stein. Network metrics reveal differences
in social organization between two
fission–fusion species, grevy’s zebra
and onager. Oecologia, 151(1):140–149,
2007
49 Martin W Schein and Milton H
Fohrman. Social dominance relation-
ships in a herd of dairy cattle. The British
Journal of Animal Behaviour, 3(2):45–55,
1955
50 A Gimenez-Salinas Framis. Illegal
networks or criminal organizations:
Power, roles and facilitators in four
cocaine trafficking structures. In Third
Annual Illicit Networks Workshop, 2011
51 Andrew Beveridge and Jie Shan.
Network of thrones. Math Horizons, 23
(4):18–22, 2016
52 Wouter De Nooy. A literary play-
ground: Literary criticism and balance
theory. Poetics, 26(5-6):385–404, 1999
• infocentr: my own implementation of the algorithm described in
the original paper41.
• msg, vm: http://www.biochem-caflisch.uzh.ch/node/385.
• ocg: http://tagc.univ-mrs.fr/tagc/index.php/software/ocg.
• savi: http://dsec.pku.edu.cn/~tieli/.
• mixnet: http://www.math-evry.cnrs.fr/logiciels/mixnet/
mixnet.
• vbmod: https://github.com/jhofman/vbmod_python.
• bridgebound, bagrowLocal, clausetLocal, lwplocal: https://
github.com/kleinmind/bridge-bounding.
• netcarto: http://seeslab.info/downloads/
network-cartography-netcarto/.
• infomap, infomap-overlap: http://www.mapequation.org/code.
html#Download-and-compile.
• graclus: http://www.cs.utexas.edu/users/dml/Software/
graclus.html.
• graclus2stage: my own implementation of the algorithm described
in the original paper42.
• fuzzyclust: https://github.com/ntamas/fuzzyclust.
• linecomms: https://sites.google.com/site/linegraphs/ (to
generate the line graph + igraph’s implementation of Louvain).
It’s now time to move to a section dedicated not to code, but to
data. However, before doing so, I’ll give you a small preview. In
the paper building the algorithm similarity network, I test all these
algorithms on 819 real world networks that I use as a benchmark.
These networks are taken from data kindly shared by the authors
of a bunch of papers43,44,45,46,47,48,49,50,51,52,53,54 and online web-
pages55,56.
53.3
Data
There’s more to life than just the software running on your computer
– or so I’m told. Many great resources that can make you a better
network analyst – or even just a better person overall – can be found
online. Specifically, here I focus on online network resources concern-
ing the first ingredient of every network paper: network data. You
need data to test your models, to run your algorithm, to make a com-
pelling case of why your paper is important. Often, your study will
start from a dataset you already have, or you will collect one specially
tailored for your purposes. In many other cases, you simply need
