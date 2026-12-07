# User's guide to MatchIt

Source: Ho, Imai, King & Stuart (2011) MatchIt: Nonparametric Preprocessing for Parametric Causal Inference, Journal of Statistical Software 42(8). PDF pages 5-15. Cite as [JSSmatchit/002_user_s_guide_to_matchit.md p.N].

<!-- p.5 -->
Journal of Statistical Software
5
may be dropped.)
The imputation from the model can be done in at least two ways. Recall that the model is
used to impute the value that the outcome variable would take among the treated units if those
treated units were actually controls. Thus, one reasonable approach would be to ﬁt a model
to the matched data and create simulated predicted values of the dependent variable for the
treated units with Ti switched counterfactually from 1 to 0. An alternative approach would be
to ﬁt a model without T by using only the outcomes of the matched control units (i.e., using
only observations where Ti = 0). Then, given this ﬁtted model, the missing outcomes Yi(0)
are imputed for the matched treated units by using the values of the explanatory variables for
the treated units. The ﬁrst approach will usually have lower variance, since all observations
are used, and the second may have less bias, since no assumption of constant parameters
across the models of the potential outcomes under treatment and control is needed. See Ho,
Imai, King, and Stuart (2007) for more details.
Other quantities of interest can also be computed at the parametric stage, following any
procedures you would have followed in the absence of matching. The advantage is that if
matching is done well your answers will be more robust to many small changes in parametric
speciﬁcation.
3. User’s guide to MatchIt
3.1. Preprocessing via matching
Quick overview
The main command matchit() implements the matching procedures. A general syntax is:
R> m.out <- matchit(treat ~ x1 + x2, data = mydata)
where treat is the dichotomous treatment variable, and x1 and x2 are pre-treatment co-
variates, all of which are contained in the data frame mydata. The dependent variable (or
variables) may be included in mydata for convenience but is never used by MatchIt or included
in the formula. This command creates the MatchIt object called m.out. Passing the name of
the object will produce a quick summary of the results:
R> m.out
Examples
To run any of the examples below, you ﬁrst must load the library and and data:
R> library("MatchIt")
R> data("lalonde")
Our example data set is a subset of the job training program analyzed in Lalonde (1986)
and Dehejia and Wahba (1999). MatchIt includes a subsample of the original data consisting

<!-- p.6 -->
6
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
of the National Supported Work Demonstration (NSW) treated group and the comparison
sample from the Population Survey of Income Dynamics (PSID).1 The variables in this data
set include participation in the job training program (treat, which is equal to 1 if participated
in the program, and 0 otherwise), age (age), years of education (educ), race (black which is
equal to 1 if black, and 0 otherwise; hispan which is equal to 1 if hispanic, and 0 otherwise),
marital status (married, which is equal to 1 if married, 0 otherwise), high school degree
(nodegree, which is equal to 1 if no degree, 0 otherwise), 1974 real earnings (re74), 1975 real
earnings (re75), and the main outcome variable, 1978 real earnings (re78).
Exact matching
The simplest version of matching is exact. This technique matches each treated unit to all
possible control units with exactly the same values on all the covariates, forming subclasses
such that within each subclass all units (treatment and control) have the same covariate values.
Exact matching is implemented in MatchIt using method = "exact". Exact matching will be
done on all covariates included on the right-hand side of the formula speciﬁed in the MatchIt
call. There are no additional options for exact matching. (Exact restrictions on a subset
of covariates can also be speciﬁed in nearest neighbor matching; see below.) The following
example can be run by typing demo("exact") at the R prompt,
R> m.out <- matchit(treat ~ educ + black + hispan, data = lalonde,
+
method = "exact")
Subclassiﬁcation
When there are many covariates (or some covariates can take a large number of values),
ﬁnding suﬃcient exact matches will often be impossible. The goal of subclassiﬁcation is to
form subclasses, such that in each the distribution (rather than the exact values) of covariates
for the treated and control groups are as similar as possible. Various subclassiﬁcation schemes
exist, including the one based on a scalar distance measure such as the propensity score
estimated using the distance option (see Section 4.1.3). Subclassiﬁcation is implemented in
MatchIt using method = "subclass".
The following example script can be run by typing demo("subclass") at the R prompt,
R> m.out <- matchit(treat ~ re74 + re75 + educ + black + hispan + age,
+
data = lalonde, method = "subclass")
The above syntax forms 6 subclasses, which is the default number of subclasses, based on a
distance measure (the propensity score) estimated using logistic regression. By default, each
subclass will have approximately the same number of treated units.
Subclassiﬁcation may also be used in conjunction with nearest neighbor matching described
below, by leaving the default of method = "nearest" but adding the option subclass. When
you choose this option, MatchIt selects matches using nearest neighbor matching, but after
the nearest neighbor matches are chosen it places them into subclasses, and adds a variable
to the output object indicating subclass membership.
1This data set, lalonde, was created using NSWRE74_TREATED.TXT and CPS3_CONTROLS.TXT.

<!-- p.7 -->
Journal of Statistical Software
7
Nearest neighbor matching
Nearest neighbor matching selects the r (default = 1) best control matches for each individual
in the treatment group (excluding those discarded using the discard option). Matching is
done using a distance measure speciﬁed by the distance option (default = logit, i.e., a
logistic regression model is used to estimate the propensity score, deﬁned as the probability
of receiving treatment, conditional on the covariates). Matches are chosen for each treated
unit one at a time, with the order speciﬁed by the m.order command (default = largest to
smallest). At each matching step we choose the control unit that is not yet matched but is
closest to the treated unit on the distance measure.
Nearest neighbor matching is implemented in MatchIt using the method = "nearest" option.
The following example script can be run by typing demo("nearest"):
R> m.out <- matchit(treat ~ re74 + re75 + educ + black + hispan + age,
+
data = lalonde, method = "nearest")
Optimal matching
The default nearest neighbor matching method in MatchIt is “greedy” matching, where the
closest control match for each treated unit is chosen one at a time, without trying to minimize
a global distance measure. In contrast,“optimal”matching ﬁnds the matched samples with the
smallest average absolute distance across all the matched pairs. Gu and Rosenbaum (1993)
ﬁnd that greedy and optimal matching approaches generally choose the same sets of controls
for the overall matched samples, but optimal matching does a better job of minimizing the
distance within each pair. In addition, optimal matching can be helpful when there are not
many appropriate control matches for the treated units.
Optimal matching is performed with MatchIt by setting method = "optimal", which auto-
matically loads an add-on package called optmatch (Hansen 2004). The following example
can also be run by typing demo("optimal") at the R prompt. We conduct 2:1 optimal ratio
matching based on the propensity score from the logistic regression.
R> m.out <- matchit(treat ~ re74 + re75 + age + educ, data = lalonde,
+
method = "optimal", ratio = 2)
Full matching
Full matching is a particular type of subclassiﬁcation that forms the subclasses in an optimal
way (Rosenbaum 2002; Hansen 2004). A fully matched sample is composed of matched sets,
where each matched set contains one treated unit and one or more controls (or one control
unit and one or more treated units). As with subclassiﬁcation, the only units not placed into
a subclass will be those discarded (if a discard option is speciﬁed) because they are outside
the range of common support. Full matching is optimal in terms of minimizing a weighted
average of the estimated distance measure between each treated subject and each control
subject within each subclass.
Full matching can be performed with MatchIt by setting method = "full". Just as with
optimal matching, we use the optmatch package (Hansen 2004), which automatically loads
when needed. The following example with full matching (using the default propensity score
based on logistic regression) can also be run by typing demo("full") at the R prompt:

<!-- p.8 -->
8
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
R> m.out <- matchit(treat ~ age + educ + black + hispan + married +
+
nodegree + re74 + re75, data = lalonde, method = "full")
Genetic matching
Genetic matching automates the process of ﬁnding a good matching solution (Diamond and
Sekhon 2010).
The idea is to use a genetic search algorithm to ﬁnd a set of weights for
each covariate such that the a version of optimal balance is achieved after matching.
As
currently implemented, matching is done with replacement using the matching method of
Abadie and Imbens (2006) and balance is determined by two univariate tests, paired t-tests
for dichotomous variables and a Kolmogorov-Smirnov test for multinomial and continuous
variables, but these options can be changed.
Genetic matching can be performed with MatchIt by setting method = "genetic", which
automatically loads the Matching (Sekhon 2011) package. The following example of genetic
matching (using the estimated propensity score based on logistic regression as one of the
covariates) can also be run by typing demo("genetic"):
R> m.out <- matchit(treat ~ age + educ + black + hispan + married +
+
nodegree + re74 + re75, data = lalonde, method = "genetic")
3.2. Checking balance
Quick overview
To check balance, use summary(m.out) for numerical summaries and plot(m.out) for graph-
ical summaries.
The summary() command
The summary() command gives measures of the balance between the treated and control
groups in the full (original) data set, and then in the matched data set. If the matching
worked well, the measures of balance should be smaller in the matched data set (smaller
values of the measures indicate better balance).
The summary() output for subclassiﬁcation is the same as that for other types of matching,
except that the balance statistics are shown separately for each subclass, and the overall
balance in the matched samples is calculated by aggregating across the subclasses, where
each subclass is weighted by the number of units in the subclass. For exact matching, the
covariate values within each subclass are guaranteed to be the same, and so the measures of
balance are not output for exact matching; only the sample sizes in each subclass are shown.
 Balance statistics: The statistics the summary() command provides include means,
the original control group standard deviation (where applicable), mean diﬀerences, stan-
dardized mean diﬀerences, and (median, mean and maximum) quantile-quantile (Q-Q)
plot diﬀerences. In addition, the summary() command will report (a) the matched call,
(b) how many units were matched, unmatched, or discarded due to the discard option
(described below), and (c) the percent improvement in balance for each of the balance

<!-- p.9 -->
Journal of Statistical Software
9
measures, deﬁned as 100((|a| −|b|)/|a|), where a is the balance before and b is the bal-
ance after matching. For each set of units (original and matched data sets, with weights
used as appropriate in the matched data sets), the following statistics are provided:
1. Means Treated and Means Control show the weighted means in the treated and
control groups
2. SD Control is the standard deviation calculated in the control group (where ap-
plicable)
3. Mean Diff. is the diﬀerence in means between the groups
4. The ﬁnal three columns of the summary output give summary statistics of a Q-Q
plot (see below for more information on these plots). Those columns give the me-
dian, mean, and maximum distance between the two empirical quantile functions
(treated and control groups). Values greater than 0 indicate deviations between
the groups in some part of the empirical distributions. The plots of the two empiri-
cal quantile functions themselves, described below, can provide further insight into
which part of the covariate distribution has diﬀerences between the two groups.
 Additional options: Three options to the summary() command can also help with
assessing balance and respecifying the propensity score model, as necessary. First, the
interactions = TRUE option with summary() shows the balance of all squares and
interactions of the covariates used in the matching procedure.
Large diﬀerences in
higher order interactions usually are a good indication that the propensity score model
(the distance measure) needs to be respeciﬁed. Similarly, the addlvariables option
with summary() will provide balance measures on additional variables not included in the
original matching procedure. If a variable (or interaction of variables) not included in the
original propensity score model has large imbalances in the matched groups, including
that variable in the next model speciﬁcation may improve the resulting balance on that
variable. Because the outcome variable is not used in the matching procedure, a variety
of matching methods can be tried, and the one that leads to the best resulting balance
chosen. Finally, the standardize = TRUE option will print out standardized versions
of the balance measures, where the mean diﬀerence is standardized (divided) by the
standard deviation in the original treated group.
The plot() command
We can also examine the balance graphically using the plot() command, which provides
three types of plots: jitter plots of the distance measure, Q-Q plots of each covariate, and
histograms of the distance measure. For subclassiﬁcation, separate Q-Q plots can be printed
for each subclass. The jitter plot for subclassiﬁcation is the same as that for other types
of matching, with the addition of vertical lines indicating the subclass cut-points. With the
histogram option, 4 histograms are provided: the original treated and control groups and the
matched treated and control groups. For the Q-Q plots and the histograms, the weights that
result after matching are used to create the plots.
Three examples of the output from the plot() command are shown in Figure 1.
If the
empirical distributions are the same in the treated and control groups, the points in the Q-Q
plots would all lie on the 45 degree line (lower left panel of Figure 1). Deviations from the 45

<!-- p.10 -->
10
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
Distribution of Propensity Scores
Propensity Score
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
Unmatched Treatment Units
Matched Treatment Units
Matched Control Units
Unmatched Control Units
QQ Plots
All
Matched
Control Units
Treated Units
I(re74/1000)
0
10
20
30
I(re75/1000)
0
5
15
25
educ
0
5
10
15
Raw Treated
Propensity Score
Density
0.0
0.2
0.4
0.6
0
4
8
Matched Treated
Propensity Score
Density
0.0
0.2
0.4
0.6
0
4
8
12
Raw Control
Propensity Score
Density
0.0
0.2
0.4
0.6
0
1
2
3
4
Matched Control
Propensity Score
Density
0.0
0.2
0.4
0.6
0
4
8
Figure 1: Examples of the three types of output from the plot command resulting from
matching on the lalonde data set based on real earnings in 1974 (re74) divided by 1000, real
earnings in 1975 (re75) divided by 1000, years of education (educ), Hispanic (hispan) and
marital status (married). Observations in both the treated and the control groups outside
the support of the distance measure were discarded. The upper plot shows the jitter plot of
the distance measure. The lower left plot shows the QQ plots for the ﬁrst three covariates
(I(re74/1000), I(re75/1000), educ).
The lower right plot shows the histograms of the
density of propensity scores for observations before and after matching.
degree line indicate diﬀerences in the empirical distribution. The jitter plot (top panel) shows
the overall distribution of propensity scores in the treated and control groups. In the jitter
plot, which can be created by setting type = "jitter", the size of each point is proportional
to the weight given to that unit. Observation names can be interactively identiﬁed by clicking
the ﬁrst mouse button near the units. The histograms (lower right panel) can be plotted by
setting type = "hist".

<!-- p.11 -->
Journal of Statistical Software
11
3.3. Conducting analyses after matching
Any software package may be used for parametric analysis following MatchIt. This includes
any of the relevant R packages, or other statistical software by exporting the resulting matched
data sets using R commands such as write.csv() and write.table() for ASCII ﬁles or
write.dta() in the foreign package for a Stata binary ﬁle.
When variable numbers of treated and control units have been matched to each other (e.g.,
through exact matching, full matching, or k:1 matching with replacement), the weights created
by MatchIt should be used (e.g., in a weighted regression) to ensure that the matched treated
and control groups are weighted up to be similar.
Users should also remember that the
weights created by MatchIt estimate the average treatment eﬀect on the treated, with the
control units weighted to resemble the treated units. See below for more detail on the weights.
With subclassiﬁcation, estimates should be obtained within each subclass and then aggregated
across subclasses. When it is not possible to calculate an eﬀect within each subclass, again
the weights can be used to weight the matched units.
In this section, we show how to use Zelig with MatchIt.Zelig (Imai, King, and Lau 2011) is
an R package that implements a large variety of statistical models (using numerous existing R
packages) with a single easy-to-use interface, gives easily interpretable results by simulating
quantities of interest, provides numerical and graphical summaries, and is easily extensible to
include new methods.
Quick overview
The general syntax is as follows. First, we use match.data() to create the matched data from
the MatchIt output object (m.out) by excluding unmatched units from the original data, and
including information produced by the particular matching procedure (i.e., primarily a new
data set, but also information that may result such as weights, subclasses, or the distance
measure).
R> m.data <- match.data(m.out)
where m.data is the resulting matched data. Zelig analyses all use three commands — zelig,
setx, and sim. For example, the basic statistical analysis is performed ﬁrst:
R> z.out <- zelig(Y ~ treat + x1 + x2, model = mymodel, data = m.data)
where Y is the outcome variable, mymodel is the selected model, and z.out is the output
object from zelig. This output object includes estimated coeﬃcients, standard errors, and
other typical outputs from your chosen statistical model. Its contents can be examined via
summary(z.out) or plot(z.out), but the idea of Zelig is that these statistical results are
typically only intermediate quantities needed to compute your ultimate quantities of interest,
which in the case of matching are usually causal inferences. To get these causal quantities, we
use Zelig’s other two commands. Thus, we can set the explanatory variables at their means
(the default) and change the treatment variable from a 0 to a 1:
R> x.out0 <- setx(z.out0, treat = 0)
R> x1.out0 <- setx(z.out0, treat = 1)
and ﬁnally compute the resulting estimates of the causal eﬀects and examine a summary:

<!-- p.12 -->
12
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
R> s.out0 <- sim(z.out1, x = x.out1)
R> summary(s.out0)
Examples
We now give four examples using the Lalonde data. They are meant to be read sequentially.
You can run these example commands by typing demo("analysis"). Although we use the
linear least squares model in these examples, a wide range of other models are available
in Zelig (for the list of supported models, see http://gking.harvard.edu/zelig/docs/
Models_Zelig_Can.html).
To load the Zelig package after installing it, type
R> library("Zelig")
Model-based estimates In our ﬁrst example, we conduct a standard parametric analysis
and compute quantities of interest in the most common way. We begin with nearest
neighbor matching with a logistic regression-based propensity score, discarding with the
hull.control option (King and Zeng 2006, 2007):
R> m.out0 <- matchit(treat ~ age + educ + black + hispan + nodegree +
+
married + re74 + re75, method = "nearest", discard = "hull.control",
+
data = lalonde)
Then we check balance using the summary and plot procedures (which we do not show
here). When the best balance is achieved, we run the parametric analysis (two variables
are dropped because they are exactly matched):
R> z.out0 <- zelig(re78 ~ treat + age + educ + black + nodegree +
+
re74 + re75, data = match.data(m.out0), model = "ls")
and then set the explanatory variables at their means (the default) and change the
treatment variable from a 0 to a 1:
R> x.out0 <- setx(z.out0, treat = 0)
R> x1.out0 <- setx(z.out0, treat = 1)
and ﬁnally compute the result and examine a summary:
R> s.out0 <- sim(z.out0, x = x.out0, x1 = x1.out0)
R> summary(s.out0)
Average treatment eﬀect on the treated We illustrate now how to estimate the average
treatment eﬀect on the treated in a way that is quite robust. We do this by estimating
the coeﬃcients in the control group alone.
We begin by conducting nearest neighbor matching with a logistic regression-based
propensity score:
R> m.out1 <- matchit(treat ~ age + educ + black + hispan + nodegree +
+
married + re74 + re75, method = "nearest", data = lalonde)

<!-- p.13 -->
Journal of Statistical Software
13
Then we check balance using the summary and plot procedures (which we do not show
here). We reestimate the matching procedure until we achieve the best balance possible.
The running examples here are meant merely to illustrate, not to suggest that we’ve
achieved the best balance. Then we go to Zelig, and in this case choose to ﬁt a linear
least squares model to the control group only:
R> z.out1 <- zelig(re78 ~ age + educ + black + hispan + nodegree +
+
married + re74 + re75, data = match.data(m.out1, "control"),
+
model = "ls")
where the "control" option in match.data() extracts only the matched control units
and ls speciﬁes least squares regression. In a smaller data set, this example should prob-
ably
be
changed
to
include
all
the
data
in
this
estimation
(using
data =
match.data(m.out1) for the data) and by including the treatment indicator (which
is excluded in the example since its a constant in the control group.) Next, we use the
coeﬃcients estimated in this way from the control group, and combine them with the
values of the covariates set to the values of the treated units. We do this by choosing
conditional prediction (which means use the observed values) in setx(). The sim()
command does the imputation.
R> x.out1 <- setx(z.out1, data = match.data(m.out1, "treat"),
+
cond = TRUE)
R> s.out1 <- sim(z.out1, x = x.out1)
Finally, we obtain a summary of the results by
R> summary(s.out1)
Average treatment eﬀect (overall) To estimate the average treatment eﬀect, we continue
with the previous example and ﬁt the linear model to the treatment group:
R> z.out2 <- zelig(re78 ~ age + educ + black + hispan + nodegree +
+
married + re74 + re75, data = match.data(m.out1, "treat"),
+
model = "ls")
We then conduct the same simulation procedure in order to impute the counterfactual
outcome for the control group,
R> x.out2 <- setx(z.out2, data = match.data(m.out1, "control"),
+
cond = TRUE)
R> s.out2 <- sim(z.out2, x = x.out2)
In this calculation, Zelig is computing the diﬀerence between observed and the expected
values. This means that the treatment eﬀect for the control units is the eﬀect of con-
trol (observed control outcome minus the imputed outcome under treatment from the
model). Hence, to combine treatment eﬀects just reverse the signs of the estimated
treatment eﬀect of controls.
R> ate.all <- c(s.out1$qi$att.ev, -s.out2$qi$att.ev)
The point estimate, its standard error, and the 95% conﬁdence interval is given by

<!-- p.14 -->
14
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
R> mean(ate.all)
R> sd(ate.all)
R> quantile(ate.all, c(0.025, 0.975))
Subclassiﬁcation In subclassiﬁcation, the average treatment eﬀect estimates are obtained
separately for each subclass, and then aggregated for an overall estimate. Estimating
the treatment eﬀects separately for each subclass, and then aggregating across sub-
classes, can increase the robustness of the ultimate results since the parametric analysis
within each subclass requires only local rather than global assumptions. However, fewer
observations are obviously available within each subclass, and so this option is normally
chosen for larger data sets.
We begin this example by conducting subclassiﬁcation with four subclasses,
R> m.out2 <- matchit(treat ~ age + educ + black + hispan + nodegree +
+
married + re74 + re75, data = lalonde, method = "subclass",
+
subclass = 4)
When balance is as good as we can get it, we then ﬁt a linear regression within each
subclass by controlling for the estimated propensity score (called distance) and other
covariates. In most software, this would involve running four separate regressions and
then combining the results. In Zelig, however, all we need to do is to use the by option:
R> z.out3 <- zelig(re78 ~ re74 + re75 + distance, data =
+
match.data(m.out2, "control"), model = "ls", by = "subclass")
The same set of commands as in the ﬁrst example are used to do the imputation of the
counterfactual outcomes for the treated units:
R> x.out3 <- setx(z.out3, data = match.data(m.out2, "treat"), fn = NULL,
+
cond = TRUE)
R> s.out3 <- sim(z.out3, x = x.out3)
R> summary(s.out3)
It is also possible to get the summary result for each subclass. For example, the following
command summarizes the result for the second subclass.
R> summary(s.out3, subset = 2)
How adjustment after exact matching has no eﬀect Regression adjustment after ex-
act one-to-one exact matching gives the identical answer as a simple, unadjusted diﬀer-
ence in means. General exact matching, as implemented in MatchIt, allows one-to-many
matches, so to see the same result we must weight when adjusting. In other words:
weighted regression adjustment after general exact matching gives the identical answer
as a simple, unadjusted weighted diﬀerence in means. For example:
R> m.out <- matchit(treat ~ educ + black + hispan, data = lalonde,
+
method = "exact")
R> m.data <- match.data(m.out)
R> weighted.mean(m.data$re78[m.data$treat == 1],
+
m.data$weights[m.data$treat == 1]) -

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
