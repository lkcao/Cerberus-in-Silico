# XIV Useful Resources > Data & Tools > Legendary Graphs

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 785-789. Cite as [Atlas/408_legendary_graphs.md p.N].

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

<!-- p.786 -->
786
the atlas for the aspiring network scientist
President
Coach
Figure 53.4: The Zachary Karate
Club network. I label the nodes
representing the coach and
the president. The node color
indicates whom the member
followed after the club split up.
65 https://www.zazzle.co.uk/
zachary_karate_club_with_label_
t_shirt-235415254499870147, the label
says: “If your method doesn’t work on
this network, then go home”.
66 https://networkkarate.tumblr.com/
67 https://netscisociety.net/
award-prizes/er-prize
68 https://netscisociety.net/
award-prizes/euler-award
69 Donald Ervin Knuth. The Stanford
GraphBase: a platform for combinatorial
computing. AcM Press New York, 1993
70 https://bost.ocks.org/mike/
miserables/
71 https://figshare.com/articles/
American_College_Football_Network_
Files/93179
van used for their paper, which arguably launched the Karate Club
network in the Olympus of network science.
Network scientists are obsessed with this network. It has its own
t-shirt65. They even created the Zachary Karate Club Club66: the club
of network scientists who are the first using the Zachary network as
an example in their presentation at a network science conference. If
you do so, you become the current holder of the Zachary Karate Club
Trophy and you are responsible for handing it at the next conference
you attend. This is fiercely competitive, and often you’ll see this prize
awarded at satellites events happening before the conference itself,
because people will use the network as an example as soon as they
can, to get their hands on the trophy.
The Network Science Society hands many prestigious awards: the
Erd˝os-Rényi prize67, to the career of the most outstanding network
scientist under the age of forty; or the Euler award68, to the authors
of paradigm-changing publications in network science. But don’t get
fooled. The Zachary Karate Club Trophy is where it’s at.
Another commonly used network is the one obtained from Victor
Hugo’s novel Les Miserables69. In the network, each node is a char-
acter, and two characters are connected together if they appear in
the same chapter. Also in this case the classical application is for
community discovery, given that there are sets of characters closely
interacting with each other that never appear in chapters with other
groups of characters. Figure 53.5 shows an example. This is one of
those graphs that even non-network scientist would use for examples
related to other fields, for instance data visualization70. The likely
reason is the inclusion of this network in Knuth’s popular book.
The college football network71 is another network commonly
used for community discovery – I’m sensing a pattern here. Figure
53.6 shows it. The reason it works well is due to the way sports

<!-- p.787 -->
data & tools
787
Figure 53.5: The Les Miser-
ables network. The node color
follows the community assign-
ment from a label percolation
community discovery
72 Ronald L Breiger and Philippa E
Pattison. Cumulated social roles: The
duality of persons and their algebras.
Social networks, 8(3):215–256, 1986
73 Allison Davis, Burleigh Bradford
Gardner, and Mary R Gardner. Deep
South: A social anthropological study of
caste and class. Univ of South Carolina
Press, 1941
are organized in the United States. Usually, teams are divided in
conferences and divisions. A team will play with all other teams
in their division, but only with a selected number of teams in the
same conference and almost no team from the other conference. This
creates a nice hierarchical community structure. There is also an
overlap, as the most successful teams will then access to the finals
and thus play a significant number of matches with teams from the
other conference.
Figure 53.6: The Football net-
work. The node color follows
the community assignment
from a label percolation com-
munity discovery
Other examples of networks I’m not going to discuss in details are:
• Florentine families72: each node is a family from Renaissance
Florence, and families are connected if there is a marriage tie
between them (I used this network in Section 19.2 when talking
about ERGMs);
• Davis Southern women social network73: a bipartite network,
connecting 18 women to 14 informal social events they attended;
• C. Elegans: this is not a single graph, it is actually multiple. We

<!-- p.788 -->
788
the atlas for the aspiring network scientist
have extracted all possible ways to represent this poor little worm
in networks forms, from a neural network to protein-protein
interaction networks.

<!-- p.789 -->
54
Glossary
A
Actor: The entity to which nodes in different layers in a multilayer
network refer to. It can be considered as the connected component
formed when using exclusively inter-layer couplings.
Acyclic Graph: See Tree.
Adjacency Matrix: A matrix where each row and column correspond
to a node in the graph. The Auv entry of the matrix is one if nodes u
and v are connected, zero otherwise.
Adjusted Mutual Information: A uniform random variable will have
some mutual information with a non-random variable. In AMI, by
definition, if there is no relation between the two variables the result
will be zero. Thus, AMI is mutual information adjusted for chance.
Arborescence: A directed tree in which all nodes have in-degree of
one, except the root, which has in-degree of zero.
Arborescence Forest: A graph with multiple weakly connected com-
ponents, each one of them being an arborescence.
Assortativity: The tendency of nodes to connect with other nodes
carrying similar attributes. Synonym of homophily.
Arc: See Edge.
Average Path Length: The sum of the lengths of all shortest paths in a
network over the total number of such paths.
