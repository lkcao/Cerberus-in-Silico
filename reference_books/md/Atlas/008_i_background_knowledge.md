# I Background Knowledge

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 21-22. Cite as [Atlas/008_i_background_knowledge.md p.N].

<!-- p.21 -->
Part I
Background Knowledge

<!-- p.22 -->
1 Willliam Feller. An introduction to
probability theory and its applications,
volume 2. John Wiley & Sons, 1968
2 Rick Durrett. Probability: theory and
examples, volume 49. Duxbury Press,
1996
2
Probability Theory
Before even mentioning networks, I need to lay the groundwork for
a basic understanding of a few concepts necessary to make you a
good network analyst. These concepts are part of four broad subjects:
probability theory, statistics, linear algebra, and machine learning.
We start with probability theory here, because that is the foundation
on top of which this pyramid is built. Then, we deal with more
specialized statistical concepts in Chapter 3, with machine learning in
Chapter 4, and linear algebra in Chapter 5.
These chapters deal with entire fields of human knowledge that
are much more vast a complicated than the extremely simplified
picture I present here. As with many other chapters, my coverage
of the subject is the bare minimum I can get away with. The wisest
course of action for you would be to skip this book part entirely
and take entire courses on these subjects and then come back to this
book and start directly with Part II. Alas, that’s not an option for
everybody, and that is why this book part covers the basics you need
to know to enjoy the rest of the book.
If you want to dive deep into probability theory, there are good
books on the subject you should check out1,2. I will attempt, where
possible, to give forward references to later topics in this book, to let
you know why understanding probability theory is important for a
network scientist.
2.1
Frequentism and Bayesianism
Probability theory is the branch of mathematics that allows you to
work with uncertain events. It gives you the tools to make inferences
in cases of uncertainty.
Probability theory is grounded in mathematical axioms. However,
there are different ways to interpret what we really mean with the
term “probability”. With a very broad brush, we can divide the main
interpretations into two camps: the frequentist and the Bayesian.
