# Reference manual

Source: Ho, Imai, King & Stuart (2011) MatchIt: Nonparametric Preprocessing for Parametric Causal Inference, Journal of Statistical Software 42(8). PDF pages 15-28. Cite as [JSSmatchit/003_reference_manual.md p.N].

<!-- p.15 -->
Journal of Statistical Software
15
+
weighted.mean(m.data$re78[m.data$treat == 0],
+
m.data$weights[m.data$treat == 0])
[1] 807
R> zelig(re78 ~ treat, data = m.data, model = "ls",
+
weights = "weights")
Call:
zelig(formula = re78 ~ treat, model = "ls", data = m.data,
weights = "weights")
Coefficients:
(Intercept)
treat
5524
807
R> zelig(re78 ~ treat + black + hispan + educ, data = m.data,
+
model = "ls", weights = "weights")
Call:
zelig(formula = re78 ~ treat + black + hispan + educ, model = "ls",
data = m.data, weights = "weights")
Coefficients:
(Intercept)
treat
black
hispan
educ
314
807
-1882
258
657
4. Reference manual
4.1. matchit: Implementation of matching methods
Use matchit() to implement a variety of matching procedures including exact matching,
nearest neighbor matching, subclassiﬁcation, optimal matching, genetic matching, and full
matching. The output of matchit() can be analyzed via any standard R package, by exporting
the data for use in another program, or most simply via Zelig in R.
Syntax
m.out <- matchit(formula, data, method = "nearest", verbose = FALSE, ...)
Arguments for all matching methods
 formula: formula used to calculate the distance measure for matching (e.g., the propen-
sity score model). It takes the usual syntax of R formulas, treat ~ x1 + x2, where

<!-- p.16 -->
16
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
treat is a binary treatment indicator, and x1 and x2 are the pre-treatment covari-
ates.
Both the treatment indicator and pre-treatment covariates must be contained
in the same data frame, which is speciﬁed as data (see below).
All of the usual R
syntax for formulas work here. For example, x1:x2 represents the ﬁrst order interac-
tion term between x1 and x2, and I(x1 ^ 2) represents the square term of x1. See
help("formula") for details.
 data: the data frame containing the variables called in formula.
 method: the matching method (default = "nearest", nearest neighbor matching). Cur-
rently, "exact" (exact matching), "full" (full matching), "nearest" (nearest neigh-
bor matching), "optimal" (optimal matching), "subclass" (subclassiﬁcation), and
"genetic" (genetic matching) are available. Note that within each of these match-
ing methods, MatchIt oﬀers a variety of options. See below for more details.
 verbose: a logical value indicating whether to print the status of the matching algorithm
(default = FALSE).
Additional arguments for speciﬁcation of distance measures
The following arguments specify distance measures that are used for matching methods. These
arguments apply to all matching methods except exact matching.
 distance: the method used to estimate the distance measure (default = "logit",
logistic regression) or a numerical vector of user’s own distance measure. Before using
any of these techniques, it is best to understand the theoretical groundings of these
techniques and to evaluate the results. Most of these methods (such as logistic or probit
regression) deﬁne the distance by ﬁrst estimating the propensity score, deﬁned as the
probability of receiving treatment, conditional on the covariates. Available methods
include:
– "mahalanobis": the Mahalanobis distance measure.
– binomial generalized linear models with one of the following link functions:
* "logit": logistic link
* "linear.logit": logistic link with linear propensity score2
* "probit": probit link
* "linear.probit": probit link with linear propensity score
* "cloglog": complementary log-log link
* "linear.cloglog": complementary log-log link with linear propensity score
* "log": log link
* "linear.log": log link with linear propensity score
* "cauchit" Cauchy CDF link
* "linear.cauchit" Cauchy CDF link with linear propensity score
– Choose one of the following generalized additive models (see help("gam") for more
options).
2The linear propensity scores are obtained by transforming back onto a linear scale.

<!-- p.17 -->
Journal of Statistical Software
17
* "GAMlogit": logistic link
* "GAMlinear.logit": logistic link with linear propensity score
* "GAMprobit": probit link
* "GAMlinear.probit": probit link with linear propensity score
* "GAMcloglog": complementary log-log link
* "GAMlinear.cloglog":
complementary log-log link with linear propensity
score
* "GAMlog": log link
* "GAMlinear.log": log link with linear propensity score,
* "GAMcauchit": Cauchy CDF link
* "GAMlinear.cauchit": Cauchy CDF link with linear propensity score
– "nnet": neural network model. See help("nnet") for more options.
– "rpart": classiﬁcation trees. See help("rpart") for more options.
 distance.options: optional arguments for estimating the distance measure. The in-
put to this argument should be a list. For example, if the distance measure is esti-
mated with a logistic regression, users can increase the maximum IWLS iterations by
distance.options = list(maxit = 5000). Find additional options for general lin-
ear models using help("glm") or help("family"), for general additive models using
help("gam"), for neutral network models help("nnet"), and for classiﬁcation trees
help("rpart").
 discard: speciﬁes whether to discard units that fall outside some measure of support
of the distance measure (default = "none", discard no units). Discarding units may
change the quantity of interest being estimated by changing the observations left in the
analysis. Enter a logical vector indicating which unit should be discarded or choose
from the following options:
– "none": no units will be discarded before matching. Use this option when the
units to be matched are substantially similar, such as in the case of matching
treatment and control units from a ﬁeld experiment that was close to (but not
fully) randomized (e.g., Imai 2005), when caliper matching will restrict the donor
pool, or when you do not wish to change the quantity of interest and the parametric
methods to be used post-matching can be trusted to extrapolate.
– "hull.both": all units that are not within the convex hull will be discarded. See
King and Zeng (2006, 2007) for information about the convex hull in this context
and as a measure of model dependence.
– "both": all units (treated and control) that are outside the support of the distance
measure will be discarded.
– "hull.control": only control units that are not within the convex hull of the
treated units will be discarded.
– "control": only control units outside the support of the distance measure of
the treated units will be discarded. Use this option when the average treatment
eﬀect on the treated is of most interest and when you are unwilling to discard
non-overlapping treatment units (which would change the quantity of interest).

<!-- p.18 -->
18
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
– "hull.treat": only treated units that are not within the convex hull of the control
units will be discarded.
– "treat": only treated units outside the support of the distance measure of the
control units will be discarded. Use this option when the average treatment eﬀect
on the control units is of most interest and when unwilling to discard control units.
 reestimate: If FALSE (default), the model for the distance measure will not be re-
estimated after units are discarded. The input must be a logical value. Re-estimation
may be desirable for eﬃciency reasons, especially if many units were discarded and so
the post-discard samples are quite diﬀerent from the original samples.
Additional arguments for subclassiﬁcation
 sub.by: criteria for subclassiﬁcation. Choose from: "treat" (default), the number of
treatment units; "control", the number of control units; or "all", the total number of
units. Changing the default will likely also signal a change in your quantity of interest
from the average treatment eﬀect on the treated to other quantities.
 subclass: either a scalar specifying the number of subclasses, or a vector of probabilities
bounded between 0 and 1, which create quantiles of the distance measure using the units
in the group speciﬁed by sub.by (default = subclass = 6).
Additional arguments for nearest neighbor matching
 m.order: the order in which to match treatment units with control units.
– "largest" (default): matches from the largest value of the distance measure to
the smallest.
– "smallest":
matches from the smallest value of the distance measure to the
largest.
– "random": matches in random order.
 replace: logical value indicating whether each control unit can be matched to more than
one treated unit (default = replace = FALSE, each control unit is used at most once
– i.e., sampling without replacement). For matching with replacement, use replace =
TRUE. After matching with replacement, the weights can be used to reﬂect the frequency
with which each control unit was matched.
 ratio: the number of control units to match to each treated unit (default = 1). If
matching is done without replacement and there are fewer control units than ratio
times the number of eligible treated units (i.e., there are not enough control units for
the speciﬁed method), then the higher ratios will have NA in place of the matching unit
number in match.matrix.

<!-- p.19 -->
Journal of Statistical Software
19
 exact: variables on which to perform exact matching within the nearest neighbor match-
ing (default = NULL, no exact matching). If exact is speciﬁed, only matches that exactly
match on the covariates in exact will be allowed. Within the matches that match on the
variables in exact, the match with the closest distance measure will be chosen. exact
should be entered as a vector of variable names (e.g., exact = c("X1", "X2")).
 caliper: the number of standard deviations of the distance measure within which to
draw control units (default = 0, no caliper matching). If a caliper is speciﬁed, a control
unit within the caliper for a treated unit is randomly selected as the match for that
treated unit. If caliper != 0, there are two additional options:
– calclosest: whether to take the nearest available match if no matches are avail-
able within the caliper (default = FALSE).
– mahvars: variables on which to perform Mahalanobis-metric matching within each
caliper (default = NULL). Variables should be entered as a vector of variable names
(e.g., mahvars = c("X1", "X2")). If mahvars is speciﬁed without caliper, the
caliper is set to 0.25.
 subclass and sub.by: See the options for subclassiﬁcation for more details on these
options. If a subclass is speciﬁed within method = "nearest", the matched units will
be placed into subclasses after the nearest neighbor matching is completed.
Additional arguments for optimal matching
 ratio: the number of control units to be matched to each treatment unit (default = 1).
 ...: additional inputs that can be passed to the fullmatch() function in the opt-
match package. See help("fullmatch") or http://www.stat.lsa.umich.edu/~bbh/
optmatch.html for details.
Additional arguments for full matching
See help("fullmatch") (part of this information is copied below) or http://www.stat.lsa.
umich.edu/~bbh/optmatch.html for details.
 min.controls: The minimum ratio of controls to treatments that is to be permitted
within a matched set: should be nonnegative and ﬁnite. If min.controls is not a whole
number, the reciprocal of a whole number, or zero, then it is rounded down to the
nearest whole number or reciprocal of a whole number.
 max.controls: The maximum ratio of controls to treatments that is to be permitted
within a matched set: should be positive and numeric. If max.controls is not a whole
number, the reciprocal of a whole number, or Inf, then it is rounded up to the nearest
whole number or reciprocal of a whole number.

<!-- p.20 -->
20
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
 omit.fraction: Optionally, specify what fraction of controls or treated subjects are to
be rejected. If omit.fraction is a positive fraction less than one, then fullmatch()
leaves up to that fraction of the control reservoir unmatched. If omit.fraction is a
negative number greater than −1, then fullmatch() leaves up to |omit.fraction| of
the treated group unmatched. Positive values are only accepted if max.controls >= 1;
negative values, only if min.controls <= 1. If omit.fraction is not speciﬁed, then only
those treated and control subjects without permissible matches among the control and
treated subjects, respectively, are omitted.
 ...: Additional inputs that can be passed to the fullmatch() function in the optmatch
package.
Additional arguments for genetic matching
The available options are listed below.
 ratio: the number of control units to be matched to each treatment unit (default = 1).
 ...: additional minor inputs that can be passed to the GenMatch() function in the
Matching package. See help("GenMatch") or
http://sekhon.polisci.berkeley.edu/library/Matching/html/GenMatch.html for
details.
Output values
Regardless of the type of matching performed, the matchit output object contains the fol-
lowing elements:3
 call: the original matchit() call.
 formula: the formula used to specify the model for estimating the distance measure.
 model: the output of the model used to estimate the distance measure.
summary(
m.out$model) will give the summary of the model where m.out is the output object
from matchit().
 match.matrix: an n1× ratio matrix where:
– the row names represent the names of the treatment units (which match the row
names of the data frame speciﬁed in data).
– each column stores the name(s) of the control unit(s) matched to the treatment
unit of that row.
For example, when the ratio input for nearest neighbor or
optimal matching is speciﬁed as 3, the three columns of match.matrix represent
the three control units matched to one treatment unit).
– NA indicates that the treatment unit was not matched.
3When inapplicable or unnecessary, these elements may equal NULL. For example, when exact matching,
match.matrix = NULL.

<!-- p.21 -->
Journal of Statistical Software
21
 discarded: a vector of length n that displays whether the units were ineligible for
matching due to common support restrictions. It equals TRUE if unit i was discarded,
and it is set to FALSE otherwise.
 distance: a vector of length n with the estimated distance measure for each unit.
 weights: a vector of length n with the weights assigned to each unit in the matching
process. Unmatched units have weights equal to 0. Matched treated units have weight
1. Each matched control unit has weight proportional to the number of treatment units
to which it was matched, and the sum of the control weights is equal to the number of
uniquely matched control units.
 subclass: the subclass index is an ordinal scale from 1 to the total number of subclasses
as speciﬁed in subclass (or the total number of subclasses from full or exact matching).
Unmatched units have NA.
 q.cut: the subclass cut-points that classify the distance measure.
 treat: the treatment indicator from data (the left-hand side of formula).
 X: the covariates used for estimating the distance measure (the right-hand side of
formula). When applicable, X is augmented by covariates contained in mahvars and
exact.
4.2. summary: Numerical summaries of balance
The summary() command returns numerical summaries of balance diagnostics.
Syntax
summary(object, interactions = FALSE, addlvariables = NULL,
standardize = FALSE, ...)
Arguments
 object: the output from matchit().
 interactions: an option to calculate summary statistics in sum.all and sum.matched
for all covariates, their squares, and two-way interactions when interactions = TRUE
and only the covariates themselves when interactions = FALSE, (default = FALSE).
 addlvariables: additional variables on which to calculate the diagnostic statistics
(in addition to the variables included in the matching procedure) (default = NULL).
addlvariables: a data frame containing additional variables whose balance is exam-
ined. The data should come with the same number of units and units in the same order
as in the data set used for matchit().

<!-- p.22 -->
22
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
 standardize: a logical variable indicating whether to standardize balance measures,
i.e., whether the diﬀerence in means should be divided by the standard deviation in the
original treated group. (default = FALSE)
Output values
The output from the summary() command includes the following elements, when applicable:
 The original assignment model call.
 sum.all: a data frame that contains variable names and interactions down the row
names, and summary statistics on all observations in each of the columns. The columns
in sum.all contain:
– means of all covariates X for treated and control units, where Means Treated=
µX|T=1 =
1
n1
P
T=1 Xi and Means Control= µX|T=0 =
1
n0
P
T=0 Xi,
– standard deviation in the control group for all covariates X, where applicable,
sx|T=0 =
sP
i∈{i:Ti=0}(Xi −µX|T=0)2
n0 −1
.
– balance statistics of the original data (before matching), which compare treated
and control covariate distributions. If standardize = FALSE, balance measures
will be presented on the original scale. Speciﬁcally, mean diﬀerences (Mean Diff.)
as well as the median, mean, and maximum value of diﬀerences in empirical quan-
tile functions for each covariate will be given (eQQ Med, eQQ Mean, and eQQ Max,
respectively). If standardize = TRUE, the balance measures will be standardized.
Standardized mean diﬀerences (Std. Mean Diff.), deﬁned as
µX|T =1−µX|T =0
sx|T =1
, as
well as the median, mean, and maximum value of diﬀerences in empirical cumula-
tive distribution functions for each covariate will be given (eCDF Med, eCDF Mean,
and eCDF Max, respectively).
 sum.matched: a data frame which contains variable names down the row names, and
summary statistics on only the matched observations in each of the columns. Speciﬁcally,
the columns in sum.matched contain the following elements:
– weighted means for matched treatment units and matched control units of all co-
variates X and their interactions, where Means Treated= µwX|T=1 =
1
n1
P
T=1 wiXi
and Means Control= µwX|T=0 =
1
n0
P
T=0 wiXi,
– weighted standard deviations in the matched control group for all covariates X,
where applicable, where SD = swX =
q
1
n
P
i(wiXi −X∗)2, where X∗is the weighted
mean of X in the matched control group, and
– balance statistics of the matched data (after matching), which compare treated
and control covariate distributions. If standardize = FALSE, balance measures
will be presented on the original scale. Speciﬁcally, mean diﬀerences (Mean Diff.)
as well as the median, mean, and maximum value of diﬀerences in empirical quan-
tile functions for each covariate will be given (eQQ Med, eQQ Mean, and eQQ Max,

<!-- p.23 -->
Journal of Statistical Software
23
respectively). If standardize = TRUE, the balance measures will be standardized.
Standardized mean diﬀerences (Std. Mean Diff.), deﬁned as
µwX|T =1−µwX|T =0
sx|T =1
, as
well as the median, mean, and maximum value of diﬀerences in empirical cumula-
tive distribution functions for each covariate will be given (eCDF Med, eCDF Mean,
and eCDF Max, respectively).
where w represents the vector of weights.
 reduction: the percent reduction in the diﬀerence in means achieved in each of the
balance measures in sum.all and sum.matched, deﬁned as 100(|a| −|b|)/|a|, where a
was the value of the balance measure before matching and b is the value of the balance
measure after matching.
 nn: the sample sizes in the full and matched samples and the number of discarded units,
by treatment and control.
 q.table: an array that contains the same information as sum.matched by subclass.
 qn: the sample sizes in the full and matched samples and the number of discarded units,
by subclass and by treatment and control.
 match.matrix: the same object is contained in the output of matchit().
4.3. plot: Graphical summaries of balance
Plot options for the matchit object
The plot() command allows you to check the distributions of propensity scores and covariates
in the assignment model, squares, and interactions, and within each subclasses if speciﬁed.
Syntax
plot(m.out, discrete.cutoff = 5, type = "QQ", numdraws = 5000,
interactive = TRUE, which.xs = NULL, ...)
Arguments
 type: type of output graph. type = "QQ" (default) outputs empirical quantile-quantile
plots of each covariate to check balance of marginal distributions. Alternatively, type
= "jitter" outputs jitter plots of the propensity score for treated and control units.
Finally, type="hist" outputs histograms of the propensity score in the original treated
and control groups and weighted histograms of the propensity score in the matched
treated and control groups.
 discrete.cutoff: For quantile-quantile plots, discrete covariates that take 5 or fewer
values are jittered for visibility. This may be changed by setting this argument to any
other positive integer.
 interactive: If TRUE (default), users can identify individual units by clicking on the
graph with the left mouse button, and (when applicable) choose subclasses to plot.

<!-- p.24 -->
24
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
 which.xs: For quantile-quantile plots, speciﬁes particular covariate names in a character
vector to plot only a subset of the covariates.
 subclass: If interactive = FALSE, users can specify which subclass to plot.
Output values
 Empirical quantile-quantile plot: This graph plots covariate values that fall in (approx-
imately) the same quantile of treated and control distributions. Control unit quantile
values are plotted on the x-axis, and treated unit quantile values are plotted on the
y-axis. If values fall below the 45 degree line, control units generally take lower values
of the covariate. Data points that fall exactly on the 45 degree line indicate that the
marginal distributions are identical.
 Jitter plots: This graph plots jittered estimated propensity scores of treated and control
units. Dark diamonds indicate matched units and grey diamonds indicate unmatched
or discarded units. The area of the diamond is proportional to the weights. Vertical
lines are plotted if subclassiﬁcation is used.
 Histograms: This graph plots histograms of the estimated propensity scores in the
original treated and control groups and weighted histograms of the estimated propensity
scores in the matched treated and control groups. Plots can be compared vertically to
quickly check the balance before and after matching.
4.4. Plot options for the matchit summary object
You can also send a matchit summary object to the plot() command, to obtain a summary
of the balance on each covariate before and after matching. The summary() object must have
been created using the option standardize = TRUE. The idea for this plot came from the
twang package by McCaﬀrey, Ridgeway, and Morral.
Syntax
s.out <- summary(object, standardize = TRUE, ...)
plot(s.out, ...)
Arguments
 interactive: If TRUE (default), users can identify individual variables by clicking on
the graph with the left mouse button.
Output values
 Line plot of standardized diﬀerences in means before and after matching.
Numbers
plotted are those output by the summary() command in the sum.all and sum.matched
objects.

<!-- p.25 -->
Journal of Statistical Software
25
4.5. match.data: Extracting the matched data set
Usage
To extract the matched data set for subsequent analyses from the output object (as described
in Section 3.3), we provide the function match.data(). This is used as follows:
m.data <- match.data(object, group = "all", distance = "distance",
weights = "weights", subclass = "subclass")
The output of the function match.data() is the original data frame where additional infor-
mation about matching (i.e., distance measure as well as resulting weights and subclasses) is
added, restricted to units that were matched.
4.6. Arguments
match.data() takes the following inputs:
1. object is the output object from matchit(). This is a required input.
2. group speciﬁes for which matched group the user wants to extract the data. Available
options are "all" (all matched units), "treat" (matched units in the treatment group),
and "control" (matched units in the control group). The default is "all".
3. distance speciﬁes the variable name used to store the distance measure. The default
is "distance".
4. weights speciﬁes the variable name used to store the resulting weights from matching.
The default is "weights". See Section 3.3.2 for more details on the weights.
5. subclass speciﬁes the variable name used to store the subclass indicator. The default
is "subclass".
4.7. Examples
Here, we present examples for using match.data(). Users can run these commands by typing
demo("match.data") at the R prompt. First, we load the Lalonde data,
data("lalonde")
The next line performs nearest neighbor matching based on the estimated propensity score
from the logistic regression,
R> m.out1 <- matchit(treat ~ re74 + re75 + age + educ, data = lalonde,
+
method = "nearest", distance = "logit")
To obtain matched data, type the following command,
R> m.data1 <- match.data(m.out1)

<!-- p.26 -->
26
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
It is easy to summarize the resulting matched data,
R> summary(m.data1)
To obtain matched data for the treatment or control group, specify the option group as
follows,
R> m.data2 <- match.data(m.out1, group = "treat")
R> summary(m.data2)
R> m.data3 <- match.data(m.out1, group = "control")
R> summary(m.data3)
We can also use the function to return unmatched data:
R> unmatched.data <-
+
lalonde[!row.names(lalonde) %in% row.names(match.data(m.out1)), ]
We can also specify diﬀerent names for the subclass indicator, the weight variable, and the
estimated distance measure. The following example ﬁrst does a subclassiﬁcation method,
obtains the matched data with speciﬁed names for those three variables, and then print out
the names of all variables in the resulting matched data.
R> m.out2 <- matchit(treat ~ re74 + re75 + age + educ, data = lalonde,
+
method = "subclass")
R> m.data4 <- match.data(m.out2, subclass = "block", weights = "w",
+
distance = "pscore")
R> names(m.data4)
Acknowledgments
We thank Olivia Lau for helpful suggestions about incorporating MatchIt into Zelig and
Michael Donnelly, Allie Dunworth, and Olga Zverovich for research assistance. Many thanks
also for ﬁnancial support from the National Science Foundation (SES-0550873, SES-0752050),
the National Institute of Mental Health and the National Institute on Drug Abuse (MH066247),
and the Princeton University Committee on Research in the Humanities and Social Sciences.
References
Abadie A, Imbens GW (2006). “Large Sample Properties of Matching Estimators for Average
Treatment Eﬀects.” Econometrica, 74(1), 235–267.
Dehejia RH, Wahba S (1999). “Causal Eﬀects in Nonexperimental Studies: Re-Evaluating
the Evaluation of Training Programs.” Journal of the American Statistical Association,
94(448), 1053–62.

<!-- p.27 -->
Journal of Statistical Software
27
Diamond A, Sekhon J (2010). “Genetic Matching for Estimating Causal Eﬀects: A General
Multivariate Matching Method for Achieving Balance in Observational Studies.” URL
http://sekhon.berkeley.edu/papers/GenMatch.pdf.
Gu X, Rosenbaum PR (1993). “Comparison of Multivariate Matching Methods: Structures,
Distances, and Algorithms.” Journal of Computational and Graphical Statistics, 2(4), 405–
420.
Hansen BB (2004). “Full Matching in an Observational Study of Coaching for the SAT.”
Journal of the American Statistical Association, 99(467), 609–618.
Ho D, Imai K, King G, Stuart E (2007). “Matching as Nonparametric Preprocessing for
Reducing Model Dependence in Parametric Causal Inference.” Political Analysis, 15(3),
199–236.
Imai K (2005). “Do Get-Out-The-Vote Calls Reduce Turnout? The Importance of Statistical
Methods for Field Experiments.” American Political Science Review, 99(2), 283–300.
Imai K, King G, Lau O (2008a). “Toward a Common Framework for Statistical Analysis and
Development.” Journal of Computational and Graphical Statistics, 17(4), 1–22.
Imai K, King G, Lau O (2011). Zelig: Everyone’s Statistical Software. R package version 3.5,
URL http://CRAN.R-project.org/package=Zelig.
Imai K, King G, Stuart E (2008b). “Misunderstandings among Experimentalists and Obser-
vationalists about Causal Inference.” Journal of the Royal Statistical Society A, 171(2),
481–502.
Imai K, van Dyk DA (2004). “Causal Inference with General Treatment Treatment Regimes:
Generalizing the Propensity Score.”
Journal of the American Statistical Association,
99(467), 854–866.
King G, Zeng L (2006). “The Dangers of Extreme Counterfactuals.” Political Analysis, 14(2),
131–159.
King G, Zeng L (2007). “When Can History Be Our Guide? The Pitfalls of Counterfactual
Inference.” International Studies Quarterly, pp. 183–210.
Lalonde R (1986). “Evaluating the Econometric Evaluations of Training Programs.” American
Economic Review, 76(4), 604–620.
R Development Core Team (2011). R: A Language and Environment for Statistical Computing.
R Foundation for Statistical Computing, Vienna, Austria. ISBN 3-900051-07-0, URL http:
//www.R-project.org/.
Rosenbaum PR (2002). Observational Studies. 2nd edition. Springer-Verlag, New York.
Sekhon JS (2011). “Multivariate and Propensity Score Matching Software with Automated
Balance Optimization: The Matching Package for R.” Journal of Statistical Software, 42(7),
1–52. URL http://www.jstatsoft.org/v42/i07/.

<!-- p.28 -->
28
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
Aﬃliation:
Daniel E. Ho
Stanford Law School
559 Nathan Abbott Way
Stanford, CA 94305, United States of America
E-mail: dho@law.stanford.edu
URL: http://dho.stanford.edu/
Telephone: +1-650-723-9560
Fax: +1-650-725-0253
Kosuke Imai
Department of Politics
Princeton University
Princeton, NJ 08544, United States of America
E-mail: kimai@Princeton.Edu
URL: http://imai.princeton.edu/
Telephone: +1-609-258-6601
Fax: +1-609-258-1110
Gary King
Department of Government
Harvard University
1737 Cambridge Street
Cambridge, MA 02138, United States of America
E-mail: king@harvard.edu
URL: http://gking.harvard.edu/
Telephone: +1-617-495-2027
Fax: +1-617-812-8581
Elizabeth A. Stuart
Departments of Mental Health and Biostatistics
Johns Hopkins Bloomberg School of Public Health
624 North Broadway, Room 804
Baltimore, MD 21205, United States of America
E-mail: estuart@jhsph.edu
URL: http://faculty.jhsph.edu/default.cfm?faculty_id=1792
Telephone: +1-410-502-6222
Fax: +1-410-955-9088
Journal of Statistical Software
http://www.jstatsoft.org/
published by the American Statistical Association
http://www.amstat.org/
Volume 42, Issue 8
Submitted: 2006-07-28
June 2011
Accepted: 2008-01-17
