# XI Graph Mining > Random Walk Embeddings

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 622-622. Cite as [Atlas/328_random_walk_embeddings.md p.N].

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
