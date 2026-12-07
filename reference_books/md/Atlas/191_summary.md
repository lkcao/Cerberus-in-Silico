# VII Link prediction > Designing an Experiment > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 365-366. Cite as [Atlas/191_summary.md p.N].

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

<!-- p.366 -->
366
the atlas for the aspiring network scientist
have high performance. That is why you should balance your test
sets, having an equal number of edges and non-edges.
4. A classical evaluation strategy is the ROC curve, recording your
true positive rate against your false positive rate. The more area
under this curve (AUC) you have the better your prediction perfor-
mance.
5. Precision is the ability of returning only true positive results at
the price of missing some. Recall is the ability of returning all
positive results, at the price of returning also lots of false positives.
You can draw precision-recall curves, again with the objective of
maximizing their AUC.
25.4
Exercises
1. Divide the network at http://www.networkatlas.eu/exercises/
25/1/data.txt into train and test sets using a ten-fold cross vali-
dation scheme. Draw its confusion matrix after applying a jaccard
link prediction to it. Use 0.5 as you cutoff score: scores equal to or
higher than 0.5 are predicted to be an edge, anything lower is pre-
dicted to be a non-edge. (Hint: make heavy use of scikit-learn
capabilities of performing KFold divisions and building confusion
matrices)
2. Draw the ROC curves on the cross validation of the network used
at the previous question, comparing the following link predictors:
preferential attachment, jaccard, Adamic-Adar, and resource alloca-
tion. Which of those has the highest AUC? (Again, scikit-learn
has helper functions for you)
3. Calculate precision, recall, and F1-score for the four link predictors
as used in the previous question. Set up as cutoff point the nineti-
eth percentile, meaning that you predict a link only for the highest
ten percent of the scores in each classifier. Which method performs
best according to these measures? (Note: when scoring with the
scikit-learn function, remember that this is a binary prediction
task)
4. Draw the precision-recall curves of the four link predictors as used
in the previous questions. Which of those has the highest AUC?
