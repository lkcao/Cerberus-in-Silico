# VII Link prediction > Designing an Experiment > Evaluating

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 359-365. Cite as [Atlas/190_evaluating.md p.N].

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

<!-- p.360 -->
360
the atlas for the aspiring network scientist
5 Stephen V Stehman. Selecting and
interpreting measures of thematic
classification accuracy. Remote sensing of
Environment, 62(1):77–89, 1997
correct or wrong. So there are four possible cases:
• True Positives (TP): you predict a link that really appeared;
• False Positives (FP): you predict a link that didn’t appear;
• True Negatives (TN): you correctly didn’t predict a link that, in
fact, didn’t appear;
• False Negatives (FN): you didn’t predict a link that appeared.
These are simple counts on which we can build several quality
measures. Two basic combinations of these counts are the True
Positive Rate (TPR) and False Positive Rate (FPR). TPR – also known
as sensitivity or recall – is the ratio between true positives and all
positives: TPR = TP/(TP + FN). It tells you how many times you got
it right over the maximum possible number of times you could. Or,
what’s the share of correct results you found.
FPR is defined similarly: FPR = FP/(FP + TN). This is the share
of your wrong answers over all the possible instances of a negative
prediction.
Confusion Matrix
Humans like single numbers, because seeing a number going up
tingles our pleasure centers (wait, what? You don’t feel inexplicable
arousal while maximizing scores? I question whether you’re in the
right line of work...). However, we should beware of what we call
“fixed threshold metrics”, i.e. everything that boils down a complex
phenomenon to a single number. Usually, to reduce everything to
a single measure you have to make a number of assumptions and
simplifications that may warp your perception of performance.
That is why one of the first thing you should look at is a confusion
matrix. A confusion matrix is simply a grid of four cells, putting
the four counts I just introduced in a nice pattern5. You can see an
example in Figure 25.4. Confusion matrices are nice because they
don’t attempt to reduce complexity, but at the same time you see
information in an easy-to-parse pattern.
By looking at two confusion matrices you can say surprisingly
sophisticated things about two different methods. The one in Figure
25.5(a) does a better job in making sure a positive prediction really
corresponds to a new link: there are very few false positives (one)
compared to the true positives (15). The one in Figure 25.5(b) mini-
mizes the number of false negatives, with the downside of having a
lot of false positives.

<!-- p.361 -->
designing an experiment
361
Actual
Yes 
No
Predicted
Yes
No
Figure 25.4: The schema of
a confusion matrix for link
prediction. From the top-left
corner, clockwise: true positives,
false positives, true negatives,
false negatives.
(a)
(b)
Figure 25.5: Two distinct con-
fusion matrices for different
predictors.
6 James A Hanley and Barbara J McNeil.
The meaning and use of the area under
a receiver operating characteristic (roc)
curve. Radiology, 143(1):29–36, 1982
7 Tom Fawcett. An introduction to roc
analysis. Pattern recognition letters, 27(8):
861–874, 2006
By combining the cells of a confusion matrix, you can easily de-
rive measures like TPR or FPR, or many others. They are simple
operations on the rows and columns.
If you didn’t balance your test set, the confusion matrix can end
up being irrelevant, as the vast majority of your observations will end
up in the true negative cell, obliterating all the rest.
Another disadvantage of the confusion matrix is that you have
to pick a threshold in your score. In other words, you predict the
appearance of a link if it obtains a score higher than the specific
threshold, otherwise you don’t. This is in itself a problematic choice,
thus it is common to show the evolution of your accuracy as you
change that threshold. For high values of the threshold you only
report high confidence predictions, which become less and less
confident as you decrease the threshold. This is the topic explored in
the rest of the chapter.
ROC Curves & AUC
The classic evaluation instrument for classification tasks is the Re-
ceiver Operating Characteristic (ROC) curve. This is a plot, with the
false positive rate on the x-axis and the true positive rate on the y-
axis (see Figure 25.6(a))6,7. We sort all our predictions by their score

<!-- p.362 -->
362
the atlas for the aspiring network scientist
False Positive Rate
True Positive Rate
( + )
/( + )
Highest score
2nd highest
(a)
FPR
TPR
1
1
Random guess
(b)
Figure 25.6: Schema of ROC
curves.
such that we look at the highest scores first. Then we keep track of
the evolution of TPR and FPR.
In a ROC curve, the 45 degree line corresponds to the random
guess (Figure 25.6(b)). Suppose 80% of possible links did not appear
and 20% did, and there are a total of 20 new links. If we make ten
random guesses, we’ll get eight false positives and two true positives.
The two true positives represent 10% of all the positives, so TPR =
2/20 = 0.1. On the other hand, we know that there are 80 negatives.
Since we got eight false positives, FPR = 8/80 = 0.1. This shows that
FPR and TPR grow at the same rate for a random predictor.
What we want to see is that our best guesses are more likely to be
true positives, and thus contribute to the y-axis more than they do to
the x-axis. Just like in the confusion matrix, there are multiple ways
for this to happen. We can be very precise at high scores, or at all
scores on average. The two classifiers in Figure 25.7 will be used in
different scenarios with different requirements.
FPR
TPR
More true
positives at
high scores
Fewer false positives
at low scores
Better if we want to avoid
false positives and don’t care
about missing many actual ones
Better if we want all actual
positives and don’t care about
getting a few false ones
Figure 25.7: An example of
ROC curves. The gray line cor-
responds to random guesses.
The blue and red lines corre-
spond to two different predic-
tors, with different behaviors at
different score levels.

<!-- p.363 -->
designing an experiment
363
8 David Martin Powers. Evaluation:
from precision, recall and f-measure
to roc, informedness, markedness and
correlation. 2011
ROC curves are great – you might even say that they ROC – but,
at the end of the day, you might want to know which of the two
classifiers is better on average. ROC curves can be reduced to a single
number, a fixed threshold metric. Since we just said that the higher
the line on the ROC plot the better, one could calculate the Area
Under the Curve (AUC). The more area under that curve, the better
your classifier is, because for each corresponding FPR value, your
TPR is higher – thus encompassing more area.
You don’t need to know calculus to estimate the area under the
curve, because it’s such a standard metric that any machine learning
package will output it for you. The AUC is 0.5 for the random guess:
that’s the area under the 45 degree line. An AUC of 1 – which you’ll
never see and, if you do, it means you did something wrong – means
a perfect classifier.
Note that ROC curves and AUCs are unaffected if you sample
your test set randomly, namely if you only test potential edges at
random from the set of all potential edges – I discussed before how
this is a common thing to do because of the unmanageable size
of the real test set. However, that is not true if you perform a non-
random sampling. This means choosing potential edges according
to a specific criterion. If your criterion is “good”, meaning that your
sampling method is correlated with the actual edge appearance
likelihood, you’re going to see a different – lower – AUC value. That
is because, if you don’t sample, the vast number of easy-to-predict
false negatives increases your classifier’s accuracy.
Precision & Recall
Another way of putting a number to evaluate the quality of the
prediction is to look at Precision and Recall8. Precision means that,
when we predict that a link exists, it exists (even if we fail to predict
actual links). Recall means that there are very few existing links we
do not predict, even if we might have predicted many that didn’t ac-
tually exist. So Precision is true positives over all predicted positives
(including false positives): TP/(TP + FP). Recall is another name for
the True Positive Rate: TP/(TP + FN). Figure 25.8 shows a visual
example.
You can do a few things with precision and recall. First, you
can transform them into fixed threshold metrics. This is done by
calculating what we call “Precision@n”, defining n as the number of
predictions we want to make. For instance, in Precision@100 we only
consider as an actual prediction the 100 pairs of nodes that have the
highest scores. Everything else is classified as “no link”.
You can also combine precision and recall to generate a derived

<!-- p.364 -->
364
the atlas for the aspiring network scientist
Precise
Complete
( + )
( + )
“When I say positive
it’s a goddamn positive”
“When I say that’s all
it’s all goddamn positives”
Figure 25.8: A representation of
precision and recall.
score, balancing them out. This is known as the F1-score, which is
their harmonic mean: F1 = 2(Precision × Recall)/(Precision + Recall).
This is a single number, like AUC, capturing both types of errors:
failed predictions and failed non-predictions.
A powerful way to use precision and recall is by using them as an
alternative to ROC curves. The so-called Precision-Recall curves have
the recall on the x-axis and the precision on the y-axis (see Figure
25.9). They tell you how much your precision suffers as you want
to recover more and more of the actual new edges in the network.
Recall basically measures how much of the positive set your recover.
But, as you include more and more links in that set, you’re likely to
start finding lots of false positives. That will make your recall go up,
but precision go down.
Recall
Precision
Very few
results,
but all of
them positive!
Got all the
positives,
at the price
of having
many false
ones.
Figure 25.9: A representation of
precision-recall curves.

<!-- p.365 -->
designing an experiment
365
9 Carlo Vittorio Cannistraci, Gregorio
Alanis-Lobato, and Timothy Ravasi.
From link-prediction in brain connec-
tomes and protein interactomes to the
local-community-paradigm in complex
networks. Scientific reports, 3:1613, 2013
In a Precision-Recall plot, the random classifier is a horizontal line.
If you have 10 positive samples in a dataset of 100 entries, then the
horizontal line is at 10/100 = 0.1. That is because, if you’re making
random predictions, you always have a 10% chance of getting it right.
It is a horizontal line because you can achieve any recall value, as
long as you keep trying. You can make 100 predictions, which by
definition will get you all positives – and a recall of 1 – while the
precision will still be 0.1.
A final way to use precision for evaluating link prediction methods
is to use the prediction power9. This is a measure that compares the
precision of your classifier with the one you would obtain from a
random classifier returning random links without looking at the
network topology. If we say that your precision is P and the random
precision is Pr, then the prediction power PP is
PP = 10 log10
P
Pr
.
This is a decibel-like logscale: a PP = 1 implies your predictor
is ten times better than random, while PP = 2 means you are one
hundred times better than random. You can also create PP-curves by
having on the x-axis the share of links you remove from your training
set. By definition, the random predictor is an horizontal line at 0. The
more area your PP curve can make over the horizontal zero, the more
precise your predictor is.
In closing, I should also mention another popular measure: accu-
racy. This is simply (TP + TN)/(TP + TN + FP + FN): the number
of times you got it right over all the attempts. The lure of accuracy is
its straightforward intuition. However, it hides the difference between
type I and type II errors – false positives and false negatives – and
thus it should be handled with care.
25.3
Summary
1. To evaluate the quality of a link prediction you need to train your
algorithm and then test it. To do so, you need to divide the data in
mutually exclusive train and test sets.
2. If your data has temporal information you can decide a cutoff
date to divide the two sets. Otherwise you have to perform cross
validation: divide the data in ten blocks and rotate one block as
test set using the other nine as training, until you tested on all
data.
3. Since real networks are sparse, there are more non-edges than
edges. Thus a link prediction always predicting non-edge would
