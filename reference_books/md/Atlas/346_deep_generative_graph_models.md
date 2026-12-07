# XI Graph Mining > Deep Graph Learning Models > Deep Generative Graph Models

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 657-661. Cite as [Atlas/346_deep_generative_graph_models.md p.N].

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

<!-- p.658 -->
658
the atlas for the aspiring network scientist
13 Diederik P Kingma and Max Welling.
Auto-encoding variational bayes. arXiv
preprint arXiv:1312.6114, 2013
Variational Autoencoders
To understand variational autoencoders13 we need to start by break-
ing down their name into its component parts: we start by under-
standing what an “encoder” is, what it means for it to be “auto”, and
what “variational” means.
The encoder part is the easiest. An encoder is a function that takes
and input and produces a code – a more succinct representation of
the same data that went in. You’ve already seen a bunch of encoders
up until now. Every time you produce a node embedding you’re
encoding it into a different representation. An autoencoder aims to
reconstruct the original data by passing it through an encoder and
then recovering it. This means we need a decoder that reconstructs
the original data. Figure 45.4 shows you the general structure of an
autoencoder.
H0
H1
H2
Encoder
Decoder
Figure 45.4: The structure of
an autoencoder: (left to right)
the input data (blue) is encoded
(purple) in an embedding
(green) then decoded (purple)
to a second layer embedding
(blue) which is as similar as
possible to the original data.
Both the encoder and the decoder can be learned, so that the loss
in reconstructing the original data is minimal. You might think it’s
pointless to try and reconstruct the original data – after all you have
it, so why bother regenerating it? – but the value is that now your
encoder and decoder have learned the key features of the data. At
this point, you don’t need the original data any more and you can
generate as much data as you want.
Why would we need a variational part? That’s what introduces ran-
domness. If you always reconstruct the input features H0, then you’re
going to always get the same embeddings from the autoencoder, as
you can see in Figure 45.5 – where I unpack the values inside H1. In
practice, the objective of an autoencoder is to learn directly the em-
beddings and use them to reconstruct the original adjacency matrix
A.
However, what you can do instead is to learn not the embeddings
themselves, but the distribution of their values. For instance, you
can assume the embeddings distribute normally, and then you use
two neural networks to learn the mean and standard deviations
of those distributions. This means that you treat the embeddings
as random variables, which can be more succinctly described by
the parameters of their distribution. Once you have learned such

<!-- p.659 -->
deep graph learning models
659
A
A
Encoder
Decoder
Figure 45.5: An autoencoder
working on an adjacency matrix
(in red). The encoder learns the
H1 embeddings (in green) and
the decoder reconstructs the
adjacency matrix.
A
A'
Encoder
Decoder
Mean
Std Dev
Figure 45.6: A variational
autoencoder working on an
adjacency matrix (in red). The
encoder learns the mean and
standard deviations behind the
true H1 embeddings (in green)
and the decoder first samples a
random embedding with those
means and standard deviations
and the uses it to reconstruct
the adjacency matrix.
14 Thomas N Kipf and Max Welling.
Variational graph auto-encoders. arXiv
preprint arXiv:1611.07308, 2016
15 Aditya Grover, Aaron Zweig, and
Stefano Ermon. Graphite: Iterative
generative modeling of graphs. In ICML,
pages 2434–2444, 2019
16 Martin Simonovsky and Nikos
Komodakis. Graphvae: Towards
generation of small graphs using
variational autoencoders. In ICANN,
pages 412–422. Springer, 2018
17 Shaosheng Cao, Wei Lu, and
Qiongkai Xu. Deep neural networks for
learning graph representations. In AAAI,
2016
18 Daixin Wang, Peng Cui, and Wenwu
Zhu. Structural deep network embed-
ding. In SIGKDD, pages 1225–1234,
2016a
parameters – in our case the mean and standard deviation – you
can generate random embeddings with those parameters. You’re
going to get a new random embedding for each node which looks
like the original one – because it has the same average and standard
deviation – but it’s different enough that can lead you to reconstruct
a different A.
You can see in Figure 45.6 how the variational part makes the
encoder and decoder more complex. The encoder cannot simply
reconstruct the embeddings, but needs to learn their distributions.
The decoder has the task of sampling from these distributions and
then use the sampled embeddings to reconstruct the data.
When it comes specifically to graphs, the main approaches are
whether you want to learn the parameters of the distributions for
each node separately14,15 – and so reconstruct node embeddings
from their own means and standard deviations – or if you want to
pool everything together and learn directly at the level of the entire
graph16 – reconstructing the entire adjacency matrix all at once.
Depending on how you build the embeddings, the autoencoder
can learn different things. For example, you can try to use the au-
toencoder to reconstruct the information present in random walks17,
and if you go high-order you can learn the first and second order
relationships between nodes at the same time18.

<!-- p.660 -->
660
the atlas for the aspiring network scientist
19 Ian Goodfellow, Jean Pouget-Abadie,
Mehdi Mirza, Bing Xu, David Warde-
Farley, Sherjil Ozair, Aaron Courville,
and Yoshua Bengio. Generative
adversarial nets. Advances in neural
information processing systems, 27, 2014
20 Antonia Creswell, Tom White, Vincent
Dumoulin, Kai Arulkumaran, Biswa
Sengupta, and Anil A Bharath. Genera-
tive adversarial networks: An overview.
IEEE signal processing magazine, 35(1):
53–65, 2018
21 Nicola De Cao and Thomas Kipf.
Molgan: An implicit generative model
for small molecular graphs. arXiv
preprint arXiv:1805.11973, 2018
22 Aleksandar Bojchevski, Oleksandr
Shchur, Daniel Zügner, and Stephan
Günnemann. Netgan: Generating graphs
via random walks. In International
Conference on Machine Learning, pages
609–618, 2018
23 Jiaxuan You, Rex Ying, Xiang Ren,
William Hamilton, and Jure Leskovec.
Graphrnn: Generating realistic graphs
with deep auto-regressive models. In
International Conference on Machine
Learning, pages 5694–5703, 2018
24 Renjie Liao, Yujia Li, Yang Song, Shen-
long Wang, Will Hamilton, David K
Duvenaud, Raquel Urtasun, and
Richard Zemel. Efficient graph gener-
ation with graph recurrent attention
networks. Advances in neural information
processing systems, 32, 2019a
25 Wengong Jin, Regina Barzilay, and
Tommi Jaakkola. Junction tree varia-
tional autoencoder for molecular graph
generation. In International conference
on machine learning, pages 2323–2332.
PMLR, 2018
Generative Adversarial Networks
The idea behind Generative Adversarial Networks (GANs) is rela-
tively simple19,20: we employ a two step strategy. First, we create a
generator – of any type, with any algorithm – that can generate some
realistic-looking data. Then we pass it to a classifier, whose task is to
learn how to distinguish real data from randomly generated one. The
two are the adversaries: the generator is trying to fool the classifier,
and the classifier is trying to spot the generator’s outputs.
Graph versions of GANs are what you expect them to be. Both the
generator and the classifier need to be some sort of neural network
architecture that can generate adjacency matrices and use them as
input for the classification21,22.
Autoregressive Models
Autoregressive models can be used in combination with VAEs and
GANs to augment them – because they can be used as decoder for a
VAE or as the generator for a GAN. But they can also be their own
thing, just generating the networks without a subsequent step in the
VAE or GAN architecture.
Their main objective is to relax a key assumption VAEs and GANs
make: that edges are generated independently. We know that’s not
true: high clustering coefficients mean that the friend of my friend
is more likely to be my friend. This means that edge generation
is not independent. Autoregressive models solve the problem by
reducing the generation of the adjacency matrix as the generation of
a linear sequence of zeroes and ones. The next entry on the sequence
is dependent on the sequence we have generated so far – so here’s
the dependency.
I already explained how one of these methods work – without
using too much deep learning lingo – in Section 18.4, where I showed
you GraphRNN23. In this case, we’re still operating on an edge-by-
edge basis – even if we use all the previously generated edges to
make a new one. An alternative approach looks at general descrip-
tive statistics of a graph – such as degree distribution, the spectrum
of the Laplacian, and more – and use those as points of comparison
to generate the new graph24.
The advantage of this approach is that it can be generic – working
on properties that any graph has – but it can also be specific. If you
know what these graphs represent and what peculiar statistics they
might have – for instance, some physical and chemical properties that
must be respected when generating graphs representing molecules25
–, you can integrate that information in the generation process.

<!-- p.661 -->
deep graph learning models
661
26 Manzil Zaheer, Satwik Kottur, Siamak
Ravanbakhsh, Barnabas Poczos, Russ R
Salakhutdinov, and Alexander J Smola.
Deep sets. NeurIPS, 30, 2017
27 Charles R Qi, Hao Su, Kaichun Mo,
and Leonidas J Guibas. Pointnet:
Deep learning on point sets for 3d
classification and segmentation. In
CVPR, pages 652–660, 2017
45.4
Alternative Message-Passing Techniques
So far I’ve only discussed the same type of message-passing tech-
nique. This is the case where the messages from all nodes are aggre-
gated in discrete steps and summed up in a single-valued summary.
For instance, consider Figure 45.7. Here node v aggregates the mes-
sages from the neighbors by averaging them with its own embedding.
There are a couple of ways to challenge this approach.
v
[1, 0]
[0.8, 0.2]
[0.7, 0.3]
[0, 1]
(a)
v
[0.625, 0.375]
(b)
Figure 45.7: (a) A network with
2D node embeddings next to
their corresponding nodes. (b)
The resulting embedding for
node v, using average as the
aggregation function.
The first is by using set aggregators. In practice, this replaces the
average function we just used. You take the three embeddings as
a set and you use a function that, given a set, produces an output.
One example of such function is the hash we used for the Weisfeiler-
Lehman isomorphism test. To give you an idea of how it might work,
Figure 45.8(a) shows you a stupid set aggregator. Here we simply
say that the result of the message-passing for node v is a list of two
unordered sets. Unordered means that, in this case, {0, 1, 0.8, 0.7}
would be identical to {0.7, 1, 0, 0.8} – and any possible permutation.
We need this property because the message-passing still needs to be
a permutation-invariant operation – it doesn’t matter the order in
which we look at the neighbors.
There are, of course, smarter way to define set aggregators26,27.
And, with Janossy pooling, you can actually use a function that is not
v
[{0, 1, 0.8, 0.7},
{1, 0, 0.2, 0.3}]
(a)
v
[0.5, 0.5]
(b)
Figure 45.8: (a) The resulting
embedding for node v from
Figure 45.7(a), using a set ag-
gregation function. (b) Same as
(a), but by using a continuous
aggregation function.
