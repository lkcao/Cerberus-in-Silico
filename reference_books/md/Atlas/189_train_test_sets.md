# VII Link prediction > Designing an Experiment > Train/Test Sets

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 356-359. Cite as [Atlas/189_train_test_sets.md p.N].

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

<!-- p.357 -->
designing an experiment
357
The test dataset is a set of examples used to assess performance.
When your model is done learning on the training dataset, it is
unleashed on the test dataset and will start making predictions.
Every time it gets it right you increase its performance, every time it
gets it wrong you decrease it.
Figure 25.1 shows an example of the difference between the two
sets. Figure 25.1(a) is the training dataset: it contains all the informa-
tion we can use to infer our scores. Figure 25.1(b) are the scores we
calculate based on the data from Figure 25.1(a). Specifically, for each
pair of nodes I calculate the number of common neighbors shared
by the two nodes. Figure 25.1(c) shows the test set in blue. These
are the actual new edges that appeared in the network. I include the
training set in gray because it makes it easier to put the new edges
into context – besides, when performing a prediction you need to
make sure you remember what was in the training set and discard
any prediction you might have done about those edges. For instance,
in this case, we need to throw away the (1, 2) edge prediction.
3
5
6
8
7
2
4
1
(a) Train
Edge
Score
1, 2
1
1, 3
2
1, 4
1
1, 5
1
1, 6
2
2, 4
2
. . .
. . .
(b) Scores
1
7
5
2
4
8
6
3
(c) Test
Figure 25.1: An example of
train and test sets for a network.
The information (a) we use to
build the score table (b), using
the common neighbor approach.
I highlight the test edges (c) in
blue.
In machine learning there is also what you’d call a “validation” set
(Section 4.1), but there is nothing special about the validation set for
link prediction. Just like in any other machine learning scenario, if
you worry about overfitting in your link prediction, you should have
a validation set. Since there is nothing special about link prediction
and validation sets, I simply refer you back to Chapter 4.
The fundamental tenet of machine learning also holds for link
prediction: you can never ever ever use the data that trained your
model to test it. In other words, training and test sets have to be
disjoint. If you test your method on the same data that trained it,
you’re going to grossly overestimate your actual performance in
the real world. You have only learned about your training set and
nothing about the general forces that shaped it the way it is.
What this means in link prediction is that you cannot claim to have
predicted a link that was already in your data. You have to focus
only on those pairs of nodes that were not connected in the training

<!-- p.358 -->
358
the atlas for the aspiring network scientist
Temporal
Info
Cross
Validation
t=1
t=1
t=2
Train
Test
Figure 25.2: Two approaches to
build your train and test sets
for link prediction. On the left
you have the input data. On the
right, the partition of links into
the two sets: train (green) and
test (blue).
2 Ron Kohavi et al. A study of cross-
validation and bootstrap for accuracy
estimation and model selection. In Ijcai,
volume 14, pages 1137–1145. Montreal,
Canada, 1995
set. That is why in Figure 25.1(c) the edges that were already in the
training set are gray rather than blue: we won’t make predictions on
those, because we already know they exist.
So now the problem is: how do you do that? If you have a net-
work, how do you divide it into training and test sets?
You have two options, as Figure 25.2 shows. If you have temporal
information on your edges you can use earlier edges to predict the
later ones. Meaning that your train set only contains links up to time
t, and the test set only contains links from time t + 1 on. If you don’t
have the luxury of time data, you have to do k-fold cross validation:
divide your dataset in a train and test set (say 90% of edges in train
and 10% in test) and then perform multiple runs of train-test by
rotating the test set so that each edge appears in it at least once2.
Specific Issues
Link prediction comes with a few peculiarities that might not be a
problem in other machine learning tasks. I focus on two: size of the
search space and sparsity of positives.
The first refers to the fact that, as we saw in Section 12.1, real
networks are sparse. I made the example of the Internet backbone:
with its 192, 244 nodes, the number of possible edges is |V|(|V| −
1)/2 = 18, 478, 781, 646. However, it only contains 609, 066 actual
edges. This means that, if you were to use its current state as a
train set, the score function would have to compute a result for
18, 478, 781, 646 −609, 066 = 18, 478, 172, 580 potential edges. That
is an unreasonable burden, both for computation time and memory
storage.
For this reason, when you perform link prediction you will often
sample your outputs. You will not calculate score(u, v) for every
possible u, v pair, but you will sample the pairs according to some
expectation criterion. Such criterion can be as hard to pin down as

<!-- p.359 -->
designing an experiment
359
3 Ryan N Lichtenwalter, Jake T Lussier,
and Nitesh V Chawla. New perspectives
and methods in link prediction. In
Proceedings of the 16th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 243–252,
2010
4 Ryan Lichtnwalter and Nitesh V
Chawla. Link prediction: fair and
effective evaluation. In 2012 IEEE/ACM
International Conference on Advances in
Social Networks Analysis and Mining,
pages 376–383. IEEE, 2012
the link prediction problem itself.
The second problem is intertwined with the first. Suppose that the
Internet backbone adds edges at a 5% rate per time step. That means
that, if at time t you had 609, 066 edges, at time t + 1 you will observe
609, 066 × .05 ∼30, 453 new edges. As we just saw, the number of
potential edges is just above 18B. Putting these two facts together
lets us reach an absurd conclusion: we can build a link prediction
method that will tell us that no new link will ever appear. If we do
so, we would be right 99.999% of the times. We would make 18B
correct predictions – no edge – and we would get it wrong only 30k
times. The accuracy of the “always negative” predictor in Figure 25.3
is ∼85%: not bad!
1
7
5
2
4
8
6
3
(a) Test
Edge
Prediction
Correct?
1, 3
0
1
1, 4
0
1
1, 5
0
1
1, 6
0
0
2, 4
0
1
2, 5
0
0
2, 6
0
1
. . .
. . .
(b) Scores
Figure 25.3: Estimating the
performance of the “always
negative” predictor on our test
set.
However that’s... kind of not the point? We’re in this business be-
cause we want to predict new links. Returning a negative prediction
for all possible cases is not helpful. The usual fix for this problem
is building your test set in a balanced way3,4. Rather than asking
about all possible new edges, you create a smaller test set. Half of
the edges in the test set is an actual new edge, and then you sample
an equal number of non-edges. This would make our Internet test
set containing 60k edges, not 18B. We called this sampling technique
“negative sampling” in Section 4.4.
25.2
Evaluating
Let’s assume that we have competently built our training and test
set. We made our model learn on the former. We now have two
things: prediction – the result of the model – and reality – the test
set. We want to know how much these two sets overlap. Since you
know what edges are in the test set, this is a supervised learning task
(Section 4.1) and we can focus on the loss/quality functions (Section
4.3) specific for this scenario. Even more narrowly, link prediction
is a binary task: you give a yes/no answer that is either completely
