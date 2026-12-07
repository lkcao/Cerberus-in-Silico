# VII Link prediction > For Simple Graphs > Common Neighbor

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 329-330. Cite as [Atlas/175_common_neighbor.md p.N].

<!-- p.329 -->
for simple graphs
329
8 Mark EJ Newman. Clustering and
preferential attachment in growing
networks. Physical review E, 64(2):025102,
2001a
other. Our best guess is that they will connect soon. In practice, the
probability of connecting two nodes is directly proportional to their
current degree: score(u, v) = kukv, where ku and kv are u’s and v’s
degrees, respectively.
23.2
Common Neighbor
 
 
X
Figure 23.3: An example of a
Common Neighbor link predic-
tion. The hubs (Einstein and
Curie) do not share any connec-
tion, thus it’s less likely they
will connect to each other. But
they share a lot of connections
with other lower degree nodes.
CN will give the possibility of
linking to them a boost.
The preferential attachment example in Figure 23.2 has one defect:
its prediction is wrong, Curie and Einstein never collaborated. This
is because PA fails to consider the social element: it is more likely
to collaborate not only if one is good at collaborating, but also if the
two people are likely to meet. Given that Curie and Einstein are from
slightly different fields, it is difficult for a meeting between the two
to stick into a collaboration. On the other hand, they might have a lot
of common collaborators with other people in the same field: Curie
shared a Nobel prize with her husband Pierre Curie, and Einstein
owes a great debt to Mari´c – see Figure 23.3. Neither Pierre nor Mari´c
had as many collaborations as Curie or Einstein, but for the Common
Neighbor (CN) model the thing that matters most is the number of
neighbors they share with them.
Common Neighbor’s basic theory is that triangles close: the more
common neighbors u and v have, the more triangles we can close
with a single edge connecting u to v8. So the likelihood of connecting
two nodes is proportional to the number of shared elements in
their neighbor sets: score(u, v) = |Nu ∩Nv|, where Nu and Nv are
the set of neighbors of u and v, respectively. A variant controls
for how many neighbors the two nodes have: the same number of
common neighbors weighs more if it’s the total set of connections
the two neighbors have. This is the Jaccard variant: score(u, v) =
|Nu ∩Nv|/|Nu ∪Nv|.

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
