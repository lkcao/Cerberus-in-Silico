# XI Graph Mining > Deep Graph Learning Models

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 654-654. Cite as [Atlas/343_deep_graph_learning_models.md p.N].

<!-- p.654 -->
1 Dzmitry Bahdanau, Kyunghyun
Cho, and Yoshua Bengio. Neural
machine translation by jointly learning
to align and translate. arXiv preprint
arXiv:1409.0473, 2014
45
Deep Graph Learning Models
45.1
Attention
In standard machine learning, “attention” is a strategy that allows
you to have embeddings that adapt to the situation1. The classical
case is natural language processing. Each word must have an em-
bedding, but problems arise when you have words with multiple
meanings. You have an example in this book part, with the awkward-
ness of the word “network”, which we use in this book to refer to an
object – for instance a social network – that is rather different from a
neural network. A world where the same word “network” can have
more than one embedding would be wonderful. Attention allows you
to do that.
In practice, with attention, the presence of a word in the same
sentence can change the embedding of the words that follow. That
makes sense: if I write “social” before “network” you immediately
know what I’m talking about, and you know it is different than
the network I’d be talking about had I written “neural” instead.
You can see this happening graphically in Figure 45.1: attention is
nothing more than taking a generic concept pointing to the general
idea of “network” and multiplying a different vector depending on
which words preceded “network”. The result is to point in a slightly
different direction, which is the more concrete embedding of which
meaning of the word we are actually referring to.
Mathematically this means that the Hl embeddings we use to
calculate the Hl+1 ones are not really really the Hl embeddings: they
are αl(Hl), i.e. the result of applying the attention function α to them
at layer l.
The same principle that works in NLP works in networks too.
When you receive messages from your neighbors, you might want
to pay attention more to some over others. For instance, in a paper
citation network, you might have hubs that are cited by everyone, or
interdisciplinary papers whose citations are ambiguous – because
