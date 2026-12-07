# I Background Knowledge > Statistics > Summary

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 53-54. Cite as [Atlas/026_summary.md p.N].

<!-- p.53 -->
statistics
53
MIxy = ∑
j∈y ∑
i∈x
pij log
 
pij
pipj
!
,
where pij is the joint probability of i and j. The meat of this equa-
tion is in comparing the joint probability of i and j happening with
what you would expect if i and j were completely independent. If
they are, then pij = pipj, which means we take the logarithm of one,
which is zero. But any time the happening of i and j is not indepen-
dent, we add something to the mutual information. That something
is the number of bits we save.
3.6
Summary
1. If you want to know what an average observation looks like in a
variable, you might want to calculate the mean or the median.
2. The average observation will deviate from the mean: to estimate
how far from the mean it will be on average, you can calculate the
variance or the standard deviation.
3. Data can be skewed, meaning it distributes asymmetrically around
the mean. There could be long or fat tails, depending how extreme
and uncommon outliers are. The more skewed your data is, the
more mean and median will disagree.
4. There are important distributions one should know: uniform,
where all values are equally likely; normal, where values clus-
ter around the mean; and various skewed distributions such as
exponential, lognormal, and power law.
5. A cumulative distribution tells you the probability of observing a
a values equal to or smaller than a given threshold.
6. The p-value tells you the probability of making a given observa-
tion under the null hypothesis (no change, no effect, nothing inter-
esting is happening). A low p-value can prove the null hypothesis
wrong but a high p-value does not prove the null hypothesis is
true.
7. If you do multiple experiments, you need to correct the p-values
you get otherwise you are going to misinterpret them.
8. When you have two variables, covariance tells you how much
the two change together. Correlation coefficients are normalized
covariances that do not change depending on the scale of the data.
If your variables have a non-linear relationship, you need to use a
correlation coefficient that can handle it.

<!-- p.54 -->
54
the atlas for the aspiring network scientist
9. Another approach to measure of how related two random vari-
ables are is mutual information. It tells you how many bits of
information you gain about the status of one variable by knowing
the other.
3.7
Exercises
1. Calculate the mean, median, and standard deviation of the two
variables at http://www.networkatlas.eu/exercises/3/1/data.
txt (one variable per column).
2. Make a scatter plot of the variables used in the previous exercise
– with one variable on the x axis and the other on the y axis. Do
you think that they are skewed or not? Calculate their skewness to
motivate your answer.
3. Draw the mass function and the cumulative distribution of the
following outcome probabilities:
Outcome
p
1
0.1
2
0.15
3
0.2
4
0.21
5
0.17
6
0.09
7
0.06
8
0.02
4. Which correlation coefficient should you use to calculate the corre-
lation between the variables used in the exercise 2? Motivate your
answer by calculating covariance, and the Pearson and Spearman
correlation coefficients (and their p-values). Does the Spearman
correlation coefficient agree with the Pearson correlation calculated
on log-transformed values?
5. How many bits do we need to independently encode v1 and v2
from http://www.networkatlas.eu/exercises/3/5/data.txt?
How much would we save in encoding v1 if we knew v2?
