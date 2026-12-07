# VII Link prediction > Designing an Experiment > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 366-367. Cite as [Atlas/192_exercises.md p.N].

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

<!-- p.367 -->
Part VIII
The Hairball
