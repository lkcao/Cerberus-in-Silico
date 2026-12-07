# XIV Useful Resources > Data & Tools > Data

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 783-785. Cite as [Atlas/407_data.md p.N].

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

<!-- p.784 -->
784
the atlas for the aspiring network scientist
53 Dale F Lott. Dominance relations and
breeding rate in mature male american
bison. Zeitschrift für Tierpsychologie, 49(4):
418–432, 1979
54 Jermain Kaminski, Michael Schober,
Raymond Albaladejo, Oleksandr Zastu-
pailo, and Cesar Hidalgo. Moviegalaxies-
social networks in movies. 2018
55 http://vlado.fmf.uni-lj.si/pub/
networks/data/bio/foodweb/foodweb.
htm
56 http://wwwlovre.appspot.com/
support.jsp
57 A Clauset, E Tucker, and M Sainz. The
colorado index of complex networks,
2016
58 https://icon.colorado.edu/
59 Jérôme Kunegis. Konect: the koblenz
network collection. In Proceedings of the
22nd International Conference on World
Wide Web, pages 1343–1350, 2013
60 http://konect.cc/
any network you can put your hands on that fulfills some specific
constraints. This section should help you with this task.
There are many places where you can find networks directly
available for download, but I start with an index: the Colorado
Index of Complex Networks57,58 (ICON). This is quite possibly the
most comprehensive index of network datasets from all domains of
network science. Chances are that, if the network data is available
somewhere, you can find it via ICON.
However, this is an index of network datasets, not a dataset repos-
itory, like the ones that will follow. This means that ICON is not
hosting any network data itself. It rather contains the links to those
datasets. This has advantages and disadvantages. The advantage
is completeness: not all datasets can be moved from their original
source and hosted somewhere else. ICON can include those datasets,
while the other repositories cannot. The other side of the coin is the
dynamism of the Internet. Resources get moved all the time, and not
everybody does it properly via HTTP redirects – actually almost no
one does it. Thus it is possible to find dead links in ICON, because
the managers of the website cannot possibly constantly check that all
links are working.
ICON will point you to tons of resources from which you can
actually download your data, for instance Pajek’s and UCINET’s
websites. There you can find a collection of network datasets you can
download, which is a nice additional resource to the software. One
issue you might have with this solution is that they distribute data in
their own file formats, so you might need to convert them before you
can use them with another software.
Also SNAP provides network data. While there is a large overlap
between what you can find in Pajek and UCINET, SNAP’s focus
goes decisively more towards computer science. You will find very
large datasets there, sometimes larger than what you can handle –
at the time of writing this chapter, I believe the largest network is
from Friendster, which contains more than 1.8 billion edges. Just like
with the implemented functions in SNAP, also the datasets are very
much focused on the ones the Stanford research group used for their
publications.
Another interesting resource is Konect59,60. Konect is also a Mat-
lab package for network analysis. Since I do not use Matlab unless
someone is pointing a gun at me, I have no experience with it as
an analysis tool. However, I used to browse Konect daily to find
and download some interesting network data. The list of available
datasets, as far as I can tell, is a superset of what you can find in
the websites of Pajek and UCINET, and more. The web interface is
also well done, and you will be able to tell what are the main char-

<!-- p.785 -->
data & tools
785
61 http://networkrepository.com/
62 https://networks.skewed.de/
63 https://comunelab.fbk.eu/
64 Wayne W Zachary. An information
flow model for conflict and fission in
small groups. Journal of anthropological
research, 33(4):452–473, 1977
acteristics of a network before downloading it: if it’s bipartite, what
its degree distribution is, etc. I said “used to browse” because I be-
lieve the project might not be online any more, perhaps the Internet
Archive could help.
Network Repository61 is probably the largest repository with di-
rect network data download – thus excluding ICON. The interface
isn’t as good as Konect, but it’s free and it includes more network
data. Tiago Peixoto of graph-tool fame also launched his own net-
work data resource: Netzschleuder62, which rivals Network Repos-
itory in size. It mostly takes all the network data indexed by ICON
or Konect and provides a direct download in different formats. The
networks can also be directly imported in graph-tool via a function,
without worrying about having the network file saved on your hard
disk.
If you’re specifically interested in multilayer network data, one
cool resource is the Comune Lab63. Comune is a project owned by
the same people behind Muxviz and the two can be considered as
closely integrated.
53.4
Legendary Graphs
There are some graphs that are so widely used that you don’t really
need to look for them in an online repository. These are the pillars
on which the entire cathedral of network science is founded. They
are often directly included in software and libraries, and all online
self-respecting network data repositories have one or multiple copies
of them. I include a few here.
The first – and by far most popular – of these legendary graphs is
the Zachary Karate Club64. This is a network of members of a karate
club, connecting two members if they sparred against each other. It
is often used because the network focuses on two main nodes: the
coach and the president of the club. The club eventually split due to
a disagreement between the two, and one can reconstruct on which
side each member went by analyzing with whom they sparred. It is
a classical example of community discovery. Figure 53.4 shows this
beauty in all of its glory.
Aaron Clauset told me a fun fact about this network. Zachary’s
original paper contains a figure showing the undirected adjacency
matrix of the Karate Club network, except that it’s not fully undi-
rected! One edge appears in one direction, but not in the other. This
means that there are technically two Karate Club graphs, depending
on whether this edge is a typo or not, one with |E| = 77 edges and
one with |E| = 78 edges. The latter is the most common you’ll find
around, because it is the one that Mark Newman and Michelle Gir-
