# XI Graph Mining > Deep Graph Learning Models > Transformers

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 656-657. Cite as [Atlas/345_transformers.md p.N].

<!-- p.656 -->
656
the atlas for the aspiring network scientist
3
4
5
6
7
1
2
(a)
5
4
3
2
1
7
6
(b)
5
4
3
2
1
7
6
(c)
Figure 45.2: (a) The original
network. (b) The network after
the ˆD−1/2(I
+
A) ˆD−1/2 oper-
ation, leading to a GCN. The
thickness of an edge is propor-
tional to the weight it gets as a
result of the transformation. (c)
The network after an arbitrary
transformation determined by a
learned α function, leading to a
GAT.
5 Xiao Wang, Houye Ji, Chuan Shi,
Bai Wang, Yanfang Ye, Peng Cui, and
Philip S Yu. Heterogeneous graph
attention network. In The world wide web
conference, pages 2022–2032, 2019
6 Chenhan Zhang, JQ James, and Yi Liu.
Spatial-temporal graph attention
networks: A deep learning approach
for traffic forecasting. IEEE Access, 7:
166246–166256, 2019
7 Junjie Huang, Huawei Shen, Liang
Hou, and Xueqi Cheng. Signed graph
attention networks. In ICANN 2019:
Workshop and Special Sessions, pages
566–577. Springer, 2019
8 Ashish Vaswani, Noam Shazeer, Niki
Parmar, Jakob Uszkoreit, Llion Jones,
Aidan N Gomez, Łukasz Kaiser, and
Illia Polosukhin. Attention is all you
need. Advances in neural information
processing systems, 30, 2017
9 I’m now told that puppet robots don’t
count in machine learning, although
I’m pretty sure Megatron is too evil not
to be the product of some sort of rogue
AI.
best possible one to minimize our loss.
Using attention, you realize why you might want to have multiple
layers. Once you change the embedding of the word “network”
because you saw the word “social” before, then every word following
“network” might want to pay more (or less) attention to it.
Further refinements of this model are able to tackle heteroge-
neous networks with different node and edge types5, deal with data
embedded in space and time6, with signed networks7 and more.
45.2
Transformers
Ever since a seminal paper came out8, transformers became all the
rage in neural networks, even though I’ve been playing with them
since the 80s9. In fact, the T in the popular Chat-GPT algorithm
actually stands for Transformer. So, of course the graph neural
network literature took a good look at them.
Conceptually, the important part of a transformer is not all that
difficult. It is merely a parallel attention mechanism. Instead of
having a single αl function per layer, you have many: αl
1, αl
2, ... , αl
k.
These are all trained independently, so they are free to learn different
things. Then, the representation you get can be any combination
of these newly learned representations – more often than not it is a
linear combination and/or you stitch them together by concatenating
the various matrices. If you want to learn the lingo, each of the αl
k
independent attention is called an attention “head”.
One can apply this strategy exactly as written to GATs, leading
to graph transformers. In fact, the paper proposing GATs for the
first time – which I described in the previous section – already de-
fines graph transformers. Figure 45.3 shows you what happens in
each layer l of a graph transformer. The various attention heads
are trained independently, they each operate on the Hl−1 and Wl

<!-- p.657 -->
deep graph learning models
657
3
4
5
6
7
1
2
5
4
3
2
1
7
6
2
3
4
5
6
7
1
2
3
4
5
6
7
1
Wl
Hl-1
Wl
Hl-1
Wl
Hl-1
Hl
Figure 45.3: What happens
in the layer l of a graph trans-
former.
10 Seongjun Yun, Minbyul Jeong, Rae-
hyun Kim, Jaewoo Kang, and Hyun-
woo J Kim. Graph transformer networks.
Advances in neural information processing
systems, 32, 2019
11 Erxue Min, Runfa Chen, Yatao Bian,
Tingyang Xu, Kangfei Zhao, Wenbing
Huang, Peilin Zhao, Junzhou Huang,
Sophia Ananiadou, and Yu Rong.
Transformer for graphs: An overview
from architecture perspective. arXiv
preprint arXiv:2202.08455, 2022
12 Devin Kreuzer, Dominique Beaini,
Will Hamilton, Vincent Létourneau, and
Prudencio Tossou. Rethinking graph
transformers with spectral attention.
Advances in Neural Information Processing
Systems, 34:21618–21629, 2021
matrices, then the result is combined to produce Hl.
This can be seen as a further generalization away from GCNs. In
GATs we decided we wanted to learn the attention weights with
a function, rather than having fixed ones like in GCNs. In graph
transformers we ask: why limiting ourselves to learning a single
attention function? And so we learn an arbitrary number of them.
Of course there are different ways to make more sophisticated
graph transformers10,11. And, following Section 44.4, one can ditch
the spatial approach to GATs and graph transformers to embrace the
spectral one12.
45.3
Deep Generative Graph Models
One cool thing you can do with graph neural networks is to learn
how to generate a graph that looks like a real one. This is arguably
something we already discussed in Part V, so this section could fit in
there – and I gave you a teaser of some deep generative approaches
in Section 18.4. However there are a couple of reasons why this
section is here. First, it relies on advanced graph neural network con-
cepts that we could not introduce before Part V. More importantly,
the mechanism here is rather different. Rather than fixing a handful
of key parameter and let a fixed algorithm – such as preferential
attachment – to do the rest, here we actually learn from many graphs
how the algorithm should wire the network. Exponential random
graphs and the configuration model get closer to this approach, but
they too only learn from a single graph.
