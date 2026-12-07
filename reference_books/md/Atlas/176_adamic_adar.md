# VII Link prediction > For Simple Graphs > Adamic-Adar

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 330-330. Cite as [Atlas/176_adamic_adar.md p.N].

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
