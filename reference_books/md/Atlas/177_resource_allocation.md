# VII Link prediction > For Simple Graphs > Resource Allocation

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 330-331. Cite as [Atlas/177_resource_allocation.md p.N].

<!-- p.330 -->
330
the atlas for the aspiring network scientist
9 Lada A Adamic and Eytan Adar.
Friends and neighbors on the web. Social
networks, 25(3):211–230, 2003
10 Tao Zhou, Linyuan Lü, and Yi-Cheng
Zhang. Predicting missing links via
local information. The European Physical
Journal B, 71(4):623–630, 2009
23.3
Adamic-Adar
 
Figure 23.4: An example of a
Adamic-Adar link prediction.
As a hub, Hamilton (top) does
not have enough time to intro-
duce all possible pairs of her
many collaborators. Thus it’s
less likely Johnson (middle
bottom) can connect to Boehm
(left bottom) than she can con-
nect to Vaughan (right bottom),
with whom she shares com-
mon connections with fewer
collaborators than Hamilton.
Common Neighbor has a problem which is bandwidth. Even
if you have Hamilton as a collaborator, she has collaborated with
so many other people that the likelihood of Johnson to connect to
Boehm – both Hamilton’s collaborators – is low, because Hamilton
does not have enough bandwidth to make the introduction. On the
other hand, few common collaborators, if they have few connections,
can represent a stronger attraction between two people. In this case,
they are more likely to make the introduction, because they have the
time to do so. Thus they make the new collaboration happen, as is
the case for Johnson and Vaughan – see Figure 23.4.
In Adamic-Adar (AA)9 we say that common neighbors are im-
portant, but the hubs contribute less to the link prediction than two
common neighbors with no other links, because the hubs do not have
enough bandwidth to make the introduction. In AA, our score func-
tion discounts the contribution of each node with the logarithm of its
degree: score(u, v) =
∑
z∈Nu∩Nv
1
log kz
. The formula says that, for each
common neighbor, instead of counting one – as we do in Common
Neighbor when we look at the intersection –, we count one over the
common neighbor’s degree (log-transformed).
23.4
Resource Allocation
The Resource Allocation index10 is almost identical to Adamic-Adar.
It stems from the very same principle: nodes have bandwidth. The
likelihood of u connecting to v is proportional to the amount of
resources u can send to v and vice versa. Thus we have score(u, v) =

<!-- p.331 -->
for simple graphs
331
11 Aaron Clauset, Cristopher Moore,
and Mark EJ Newman. Hierarchical
structure and the prediction of missing
links in networks. Nature, 453(7191):98,
2008
∑
z∈Nu∩Nv
1
kz
. The only difference with Adamic-Adar is that the scaling
is assumed to be linear rather than logarithmic. Thus, Resource
Allocation punishes the high-degree common neighbors more heavily
than Adamic-Adar. You can see that the difference between kz and
log kz is practically nil for low values of kz, but balloons when kz is
high.
One could make a more complex version of the Resource Alloca-
tion index by assuming that the bandwidth of each node and of each
link is not fixed. Thus the amount of resources u sends can change,
and the amount of resources that can pass through the (u, v) link can
also be different from the one passing through other edges.
23.5
Hierarchical Random Graphs
With the Hierarchical Random Graph (HRG) model11 we start to look
at different approaches to link prediction. Its main difference with
what we saw so far is that in HRG we’re not just looking at pairs of
nodes and their neighbors, but at the entire network. First we look
at all connections and we create a hierarchical representation of it
that fits the data. In practice, we want to group nodes in the same
part of the hierarchy if they have a high chance of connecting. In our
recurring example, the field of study of the scientist is a good way to
group nodes. Then we say that it is more likely for nodes in the same
part of the hierarchy to connect in the future if they haven’t done so
yet. Making a long path through this hierarchy to establish a new
connection is less likely – see Figure 23.5.
Radioactivity
Physics
Human
Computers
NASA
STEM
Likely
Unlikely
Figure 23.5: An example of a
Hierarchical Random Graph
link prediction. The hierarchy
fits the observed connections,
showing that researchers in the
same field are more likely to
connect. Then HRG looks at
pairs of nodes in the same part
of the hierarchy that are not yet
connected, and gives them a
higher score.
In HRG we’re basically saying that communities matter: it is more
likely for nodes in the same community to connect. Thus we fit the
hierarchy and then we say that the likelihood of nodes to connect is
proportional to the edge density of the group in which they both are.
If the nodes are very related, the group containing both nodes might
