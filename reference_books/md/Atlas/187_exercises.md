# VII Link prediction > For Multilayer Graphs > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 355-356. Cite as [Atlas/187_exercises.md p.N].

<!-- p.355 -->
for multilayer graphs
355
5. Other approaches rely on multilayer extensions of graph mining
and on the use of metapaths: paths connecting nodes across layers.
24.4
Exercises
1. You’re given the undirected signed network at http://www.
networkatlas.eu/exercises/24/1/data.txt. Count the number of
triangles of the four possible types.
2. You’re given the directed signed network at http://www.networkatlas.
eu/exercises/24/2/data.txt. Does this network follow social bal-
ance or social status? (Consider only reciprocal edges. For social
balance, the reciprocal edges should have the same sign. For social
status they should have opposite signs)
3. Consider the multilayer network at at http://www.networkatlas.
eu/exercises/24/3/data.txt. Calculate the Pearson correlation
between layers (each layer is a vector with an entry per edge. The
entry is 1 if the edge is present in the layer, 0 otherwise). What
does this tell you about multilayer link prediction? Should you
assume layers are independent and therefore apply a single layer
link prediction to each layer?

<!-- p.356 -->
1 Yang Yang, Ryan N Lichtenwalter,
and Nitesh V Chawla. Evaluating link
prediction methods. Knowledge and
Information Systems, 45(3):751–782, 2015
25
Designing an Experiment
As the name of the problem suggests, link prediction is fundamen-
tally a task that involves making claims about the future. Evaluating
the performance of an oracle in getting things right is harder than
it might seem. There are surprising ways to get it wrong. Luckily,
making predictions is the bread and butter of machine learning. Thus
we have a large set of best practices we can follow. In Chapter 4 we
saw the general architecture of a machine learning framework. This
chapter is a crash course on how to adapt that general pipeline to the
specific problems of link prediction. This is mostly taken from the
literature1, which you should check out to get a deeper view on the
problem.
The chapter is divided in two parts. First, we have to figure out
how to perform the test (Section 25.1). Since link prediction is about
the future, one option would be to just wait until new data comes in.
This is often not ideal, because you don’t really know when you’ll
get new information, and you want to publish your paper right now.
So you have to work with the data you have. Once you make your
prediction, you have to then evaluate how well you perform (Section
25.2).
25.1
Train/Test Sets
The Basics
When it comes to evaluate your prediction algorithm, you have to
distinguish between the training and the test datasets. The training
dataset is what your model uses to learn the patterns it is supposed
to predict. For instance, if you’re doing a common neighbor link
predictor, the training dataset is what you use to count the number of
shared connections between two nodes. Once you’re done examining
the input data, you have generated the results of the score(u, v)
function for all possible pairs of u, v inputs.
