# XI Graph Mining > Random Walk Embeddings > Basic Idea

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 622-625. Cite as [Atlas/329_basic_idea.md p.N].

<!-- p.622 -->
1 Tomas Mikolov, Kai Chen, Greg Cor-
rado, and Jeffrey Dean. Efficient estima-
tion of word representations in vector
space. arXiv preprint arXiv:1301.3781,
2013a
2 Tomas Mikolov, Ilya Sutskever, Kai
Chen, Greg S Corrado, and Jeff Dean.
Distributed representations of words
and phrases and their compositionality.
Advances in neural information processing
systems, 26:3111–3119, 2013b
43
Random Walk Embeddings
In this chapter we continue looking at how to build node and graph
embeddings. This time, we focus on doing so via random walks. I
split this chapter out from the previous one, because there are a ton
of random walk embedding methods. The reason is that making
embedding via random walks hits three seducing spots. First, it
is easy to do, there isn’t much easier than doing a random walk.
Second, it is flexible: there are many ways to bias your random
walks, which can lead to meaningfully different embeddings. Finally,
random walk embeddings work really well, they are very expressive.
Let’s take a look at them.
43.1
Basic Idea
The general approach of the embedding methods in the random walk
category is to generate embeddings of a node by performing several –
you guessed it – random walks. The embedding of node v is created
by starting a bunch of random walks from v and noting down which
nodes appear in these random walks.
We know this is useful, because it works in natural language
processing (NLP). In the famous Word2Vec approach1,2 we want to
make embeddings of words. To embed the word v we note down
the other words used in sentences where we use v. Two words, u
and v have similar embeddings if they are used around the same
words – that means they must share some semantic or syntactic
similarity. The reason why I’m describing Word2Vec is that this NLP
technique can be translated directly into network terms. In fact, if
you were a network supremacist (I know I am), you might even say
that Word2Vec is a network algorithm, and the NLP people are quiet
about it – just like in Section 42.2 we saw that image convolution is a
network algorithm specifically designed for simple grids. Let’s look
at Figure 43.1.
In Word2Vec you are basically saying that each word is a node

<!-- p.623 -->
random walk embeddings
623
Complex network analysis is easy
Network science is hard
network
analysis
is
easy
science
hard
complex
Figure 43.1: Representing two
sentences as a graph, show-
ing the connection between
Word2Vec and network science.
3 Bryan Perozzi, Rami Al-Rfou, and
Steven Skiena. Deepwalk: Online
learning of social representations. In
Proceedings of the 20th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 701–710.
ACM, 2014
and each sentence is a random walk. The random walk happens
on a network we don’t have, the one connecting each word to each
other because of their semantic and syntactic relationships. But not
having the network doesn’t matter, because all you need to create
the embeddings are the random walks. Similarly to the random walk
approach in community discovery (Section 35.2), we base this on the
assumption that random walks of two similar nodes will hit the same
neighbors.
Once you realize this, you can apply Word2Vec to your networks
and get node embeddings. This is quite literally what DeepWalk3
does. You simply perform a bunch of random walks – normally a cer-
tain number of random walks starting at a given node, with a given
length, and so on. The more two words co-appear in a random walk,
the more similar they are. Therefore, whatever your Z embeddings
are, they need to be a good approximation of the co-appearances
frequencies.
You can write this in mathematical form, all you need is to find
the right loss function (Section 4.3) – which in this case is the log-
likelihood. I’m going to simplify DeepWalk a bit, to help intuition.
Let’s assume W is the set of our random walks. We can say that
|Wu,v| is the number of random walks in which u and v co-appear.
Then, we can consider this log-likelihood function:
L = −∑
u,v∈W
|Wu,v| log (p(u|v)) ,
where p(u|v) is our estimation of the probability of observing
node u in a walk that touched node v. This is a likelihood function
because we’re summing logs of probabilities, which is equivalent to
multiply the probabilities themselves – see Section 4.3 for a refresher
with a simple case with coin tosses. We multiply each probability
with |Wu,v| because we want a probability to weigh more if the two
nodes co-appear in a random walk a lot of times. If that happens –
meaning |Wu,v| is high – we want p(u|v) to be high as well. This is
what Figure 43.2 shows for a random network.

<!-- p.624 -->
624
the atlas for the aspiring network scientist
12
9
6
13
15
14
7
5
4
3
2
1
0
11
10
8
0
200
400
600
800
1000
1200
(5,6)
(1,6)
(3,9)
(2,15)
(12,13)
Node Pair
Figure 43.2: (Left) A graph.
(Right) The graph’s frequency
of node co-appearance in a ran-
dom walk (y axis) per node pair
(x axis) sorted in descending
order. Node pairs on the left of
the frequency plot should get as
similar embedding as possible.
4 Yoav Goldberg and Omer Levy.
word2vec explained: deriving mikolov
et al.’s negative-sampling word-
embedding method. arXiv preprint
arXiv:1402.3722, 2014
5 Sami Abu-El-Haija, Bryan Perozzi,
Rami Al-Rfou, and Alexander A
Alemi. Watch your step: Learning
node embeddings via graph attention.
Advances in neural information processing
systems, 31, 2018
Ok, so the question left unanswered is: how do we estimate
p(u|v)? That’s the job of our embeddings Z. If we find a really good
Z, we can get high p(u|v) for each high |Wu,v|. We already know that
the embedding similarity of u and v is ZT
u Zv, but the unfortunate
thing is that this isn’t a probability. No problem, we have the softmax
function (Section 4.2) whose superpower is to transform anything
into a probability. So:
p(u|v) = so f tmax(Zu, Zv) =
eZTu Zv
∑
w∈V
eZTu Zw .
Note that this is not computationally efficient. In the softmax
function, for the denominator, we need to loop over all the nodes
in the network. To avoid that, we can approximate the softmax
normalization via negative sampling, i.e. estimating the similarity
of two nodes that co-appear in a random walk with a sample of the
similarities of the nodes that don’t co-appear with them. Since we’re
sampling, we can choose a suitably low number of samples, reducing
computational complexity. Since this is all about random walks,
you can perform the negative sampling with a random walk as well
(Section 29.3), which basically means to pick nodes in the negative
sample with a probability proportional to their degree.
While using negative sampling technically gives you a function
that is not softmax, it approximates it well enough to be considered
the same4.
Note that approaches in this family require you to set a lot of
parameters. You need to decide how many walks per node you want
to do, how long the random walks should be, etc. I don’t know about
you, but I don’t like to think and to make lots of decisions. Some
methods cover your back and can learn the optimal values for those
parameters for you5.

<!-- p.625 -->
random walk embeddings
625
6 Aditya Grover and Jure Leskovec.
node2vec: Scalable feature learning for
networks. In Proceedings of the 22nd
ACM SIGKDD international conference
on Knowledge discovery and data mining,
pages 855–864. ACM, 2016
43.2
Variants on Simple Graphs
If we wanted to improve over DeepWalk, what would we do? For
now, let’s keep things simple and assume we only deal with simple
graphs – graphs with a single edge type. We deal with heterogeneous
/ multilayer network later. We have a few options, the most common
being to deploy high order random walks. This is popular because,
depending on how the high order is implemented, you can get node
embeddings with radically different meanings and properties.
Node2Vec
Node2vec6 notices that DeepWalk uses uniform random walks,
picking the next step of the walk completely at random. However,
there is something to gain by performing higher order random walks
(Chapter 34). Figure 43.3 shows you an example.
3
4
1
2
1/p
1
1/q
Figure 43.3: The biased random
walk implemented in Node2Vec.
The gray arrow is the step we
just took. The colored arrows
show the reweighting of the
various possibilities, with the
p and q parameters. Blue for
backtrack, green for common
neighbor, purple for not shared
neighbors.
In a high order random walk what matters is not only the node
you’re currently in, but also the node you come from. Node2Vec uses
two parameters to exploit this information, p and q. In practice, it
tries to modulate between a BFS-like strategy and a DFS-like one
(Section 13.1). In Figure 43.3 you just followed the gray arrow to go
from node 2 to node 1. How do you pick the next step?
Parameter p tells us how much we hate to backtrack. The step
bringing you back to node 2 is weighted 1/p. So if p is high, 1/p
is low, and so it is unlikely we backtrack. But if p is below 1, it is
more likely to backtrack, which is what a BFS exploration would do.
Parameter q, instead, tells us how much we hate to explore parts of
the network we haven’t seen yet. Among all of node 1’s neighbors,
those that are not also neighbor with node 2 will get a 1/q weight
to be explored. With low q we’re trying to get as far from node 2 as
possible – which is how DFS would behave. With high q we’re more
likely to explore a common neighbor between nodes 1 and 2.
DeepWalk is equal to Node2Vec when we set p = q = 1, so
each neighbor of node 1 is treated equally. But setting p and q with
various combinations leads to different random walks and, as a con-
sequence, different embeddings Z which privilege some information
about the network over some other.
