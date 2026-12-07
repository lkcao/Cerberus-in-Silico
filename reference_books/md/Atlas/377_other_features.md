# XIII Visualization > Node Visual Attributes > Other Features

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 722-725. Cite as [Atlas/377_other_features.md p.N].

<!-- p.722 -->
722
the atlas for the aspiring network scientist
Figure 49.13: The linear color
palettes from Figure 49.12,
transformed in a grayscale.
From top to bottom: viridis
(Matplotlib), Gnuplot default,
and jet (Matlab).
should delve deeper in the literature I cited at the beginning of the
chapter.
Note that here I used node colors for communities. It seems that
I’m suggesting that you shouldn’t find more than nine communities
in your networks. That is not exactly what I’m saying. Of course,
when it comes to the analysis, you will find the number of communi-
ties that you will find. The sky is the limit there. It’s when it comes to
visualizing them that you should never show more than nine. If you
try to break that limit, you may as well not visualize anything. A fa-
mous motto in data visualization is: “emphasizing everything means
to emphasize nothing”. So you need to find a different solution,
maybe showing smaller extracts of your data.
As with node sizes, also in node colors – if you’re applying a
gradient – you’re best served using a (quasi)logarithmic scale to high-
light differences better and make color variance more meaningful.
49.3
Other Features
To wrap up this chapter, let’s see a few more things you can do
to your nodes. They both stem from the same idea: your nodes
represent something, and so you want to communicate this to your
viewers.
The first strategy involves node labels. If you want the audience to
know something, you simply tell them. You plaster some text on top
of your nodes and you call it a day. In my opinion, this is a desperate
move and it should be avoided if possible. Just as in movies, also
in data visualizations it’s better to “show, not tell”. In other words,
nobody wants to read your network. They want it to speak to them.
That is not to say that sometimes a good choice of node labels
can enhance your visualization. You can practically transform your
network into a glorified word cloud. I don’t love it, but I grudgingly
admit that sometimes it works. An example could be the one in Fig-
ure 49.14 – although in this case one should choose a less saturated
color for the nodes, because the current red goes in the way of the
readability of the label. My rule of the thumb is that the node label
font size should have a one-to-one correspondence to the node size. It
would look weird to have a gigantic label on top of a tiny node, and
vice versa.
The second visual attribute you could play with is the node’s

<!-- p.723 -->
node visual attributes
723
MOZ
IRN
MDG
LBR
EGY
BWA
IRQ
KAZ
UZB
TKM
NAM
MLT
AFG
COM
TUR
LTU
POL
GEO
MDA
ARM
ALB
BGR
UKR
BLR
ROM
SVK
MKD
CZE
LVA
SWE
EST
HUN
SVN
HRV
AUT
BIH
RUS
DEU
ITA
FRA
GBR
ISL
ESP
NOR
NLD
DNK
LUX
FIN
BEL
CYP
AZE
LBY
GRC
TUN
MUS
LSO
USA
GAB
NER
COG
SUR
PRY
CHL
SEN
CAF
GIN
TCD
URY
BOL
MRT
PER
CMR
VEN
BRA
ARG
MEX
HTI
BLZ
PAN
COL
GUY
DOM
ECU
TTO
NGA
CPV
IRL
MAR
DZA
ISR
PRT
ERI
CHE
CRI
NIC
GNQ
CUB
HND
JAM
SLV
GTM
CAN
QAT
AGO
BFA
BRN
CHN
ARE
BTN
KHM
MDV
BHR
NPL
KEN
SWZ
UGA
RWA
BDI
MWI
TZA
GMB
TGO
JPN
VNM
SLB
SLE
GNB
BEN
MLI
MNG
CIV
PNG
MYS
NZL
FJI
MMR
LAO
BHS
AUS
DJI
BGD
SAU
IDN
IND
KOR
SGP
KGZ
TJK
GHA
SDN
LKA
HKG
THA
YEM
PHL
SOM
KWT
OMN
LBN
SYR
ZWE
JOR
ZAF
ZMB
PAK
Figure 49.14: A network with
node labels conveying informa-
tion about a node’s importance.
In this trade network, it is
the country’s Gross Domestic
Product.
18 https://xeno.graphics/
border. This is an interesting one, because it could be used for quanti-
tative and qualitative attributes at the same time. For the node border,
you can both decide the color and the thickness. Again, you should
really ask yourself whether you really need to do it. Personally I
almost never touch node borders – I’d say that in 99% of my visu-
alization the border is invisible. If you already have node sizes and
colors, adding a border of a different size and color would just cause
information overload in your reader’s brain. You should only do it if
there are extremely clear patterns in your network, which involve no
more than a handful distinct values, and that can be easily parsed.
For instance, in Figure 49.15, we could have two nodes of same
size and color – perhaps these are two plants in the same country
(color) and employing the same number of people (size). However,
they process different products (border color) and they have differ-
ent throughput in number of products processed per day (border
thickness).
Figure 49.15: Two nodes with
same color and size, but with
borders of different thickness
and color.
Another strategy is more creative – and for this reason you should
apply tons of caution if you want to go this way. It involves xeno-
graphic18. This translates to “weird visualizations”, stuff that has
very specific and almost unique use cases, and thus it’s likely to
choose a style that people haven’t seen before. You can be creative
with what you put on your nodes, as long as you don’t abuse it and

<!-- p.724 -->
724
the atlas for the aspiring network scientist
19 https://www.
informationisbeautiful.
net/visualizations/
best-in-show-whats-the-top-data-dog/
it has a meaningful relationship with your message.
One obvious way you can communicate differences in kind when
it comes to a node would be to represent it not as a dot, but as a fig-
ure. The classical case is by transforming the node’s shape. I already
used this approach in this book for bipartite networks. A classic way
to visualize them is to use one node shape for V1 nodes, and another
for V2 nodes. For instance they can be circles vs squares. Another
way is to use symbols. For instance, you could have a network of
dogs and use a silhouette of the dog’s appearance to encode its breed
– this is inspired by the beautiful “Top Dog” visualization19.
My favorite use case, instead, keeps the node’s shape constant, but
transforms it into a chart in itself. This involves the often-maligned
pie charts. Pie charts get a bad rep, often deservedly so, but can
be rather useful in specific instances. You can use them both in the
qualitative and in the quantitative use case, making them more
versatile than either node color or size.
(a)
(b)
Figure 49.16: (a) Using pie
charts on nodes to signify their
allegiance to multiple commu-
nities. (b) Using pie charts to
represent the relative centrality
of each node.
We know that communities in networks can share nodes (Chapter
38). If you’re using the node color to encode the community, what
do you do if a node belongs to more than one of them? You can
use a pie chart for that! Figure 49.16(a) shows an example. This
assumes that the node is not part of too many communities but, if
you have enough communities in your network to break a pie chart,
you shouldn’t use colors to encode them to begin with.
In the quantitative case, pie charts are more limited, but still work
in case you have “quantitative classes”. With that, I mean that you
have a quantitative attribute that can take very specific and very
different values, such as a centrality. In that case, distinguishing
between few very different pie charts is possible even for the human
brain, as you can see in Figure 49.16(b).
A final xenographic touch concerns playing with the alpha chan-
nel – i.e, the opacity of the node. In this paragraph, I consider the
extreme case of not showing the nodes at all. Normally, there’s no
point in having invisible nodes. After all, the nodes are what you
want to see in a network, so why making it impossible to look at
them? However, there are some use cases in which this rule can be

<!-- p.725 -->
node visual attributes
725
Figure 49.17: A network with
fully transparent nodes, where
all the topological information
is conveyed by the edge colors.
broken. I present one in Figure 49.17. I’m not arguing that the figure
is a good visualization: what I’m saying is that being able to see the
nodes would not make much of a difference, especially since they do
not have attributes of interest. Rather, the visualization allows you to
see where different types of edges create red and green clumps, and
which edge type keeps the network together in which branches. And
how to deal with edge visual attributes is exactly the topic of the next
chapter.
49.4
Summary
1. The first visual attribute of nodes is their size. Usually, you want
to show quantitative attributes via size – the degree, the capacity,
etc. Be aware that you should always manipulate the area of the
node, which is what your viewer perceives. If your software only
allows you to control a node’s radius, keep in mind that your area
will change quadratically for each linear change of the radius.
2. Second, you can control a node’s color. Usually, this is for qualita-
tive attribute, e.g. community affiliation. Use no more than nine
distinct colors, from a perceptual-aware space (not RGB rainbows!).
3. Gradients can be used for quantitative attribute: diverging ones
for quantities with a clear midpoint – e.g. correlations –, otherwise
sequential ones for quantities going from zero to an arbitrary
maximum.
4. You can augment your nodes with additional visual elements.
Labels could be used – sparingly – and their size should be locked
