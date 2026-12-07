# Overview

Source: Ho, Imai, King & Stuart (2011) MatchIt: Nonparametric Preprocessing for Parametric Causal Inference, Journal of Statistical Software 42(8). PDF pages 2-5. Cite as [JSSmatchit/001_overview.md p.N].

<!-- p.2 -->
2
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
causal inferences on commonly made, but hard-to-justify, statistical modeling assumptions
via the largest range of sophisticated matching methods of any software we know of. The
program includes most existing approaches to matching and even enables users to access
methods implemented in other programs through its single, uniﬁed, and easy-to-use interface.
In addition, we have written MatchIt so that adding new matching methods to the software
is as easy for anyone with the inclination as it is for us.
1.2. Software requirements
MatchIt works in conjunction with the R programming language and statistical software R
Development Core Team (2011) and will run on any platform where R is installed (Windows,
Unix, or Mac OS X). MatchIt is available from the Comprehensive R Archive Network at
http://CRAN.R-project.org/package=MatchIt. MatchIt has been tested on the most re-
cent version of R. A good way to learn R, if you do not know it already, is to learn Zelig which
includes a self-contained introduction to R and can be used to analyze the matched data after
running MatchIt (Imai, King, and Lau 2011, 2008a).
2. Overview
MatchIt is designed for causal inference with a dichotomous treatment variable and a set of
pretreatment control variables. Any number or type of dependent variables can be used. (If
you are interested in the causal eﬀect of more than one variable in your data set, run MatchIt
separately for each one; it is unlikely that any one parametric model will produce valid causal
inferences for more than one treatment variable at a time.) MatchIt can be used for other
types of causal variables by dichotomizing them, perhaps in multiple ways (see also Imai and
van Dyk 2004). MatchIt works for experimental data, but is usually used for observational
studies where the treatment variable is not randomly assigned by the investigator, or the
random assignment goes awry.
We adopt the same notation as in Ho, Imai, King, and Stuart (2007). Unless otherwise noted,
let i index the n units in the data set, n1 denote the number of treated units, n0 denote the
number of control units (such that n = n0 + n1), and xi indicate a vector of pretreatment
(or control) variables for unit i. Let ti = 1 when unit i is assigned treatment, and ti = 0
when unit i is assigned control. (The labels “treatment” and “control” and values 1 and 0
respectively are arbitrary and can be switched for convenience, except that some methods
of matching are keyed to the deﬁnition of the treated group.) Denote yi(1) as the potential
outcome of unit i under treatment — the value the outcome variable would take if ti were
equal to 1, whether or not ti in fact is 0 or 1 – and yi(0) the potential outcome of unit i
under control — the value the outcome variable would take if ti were equal to 0, regardless
of its value in fact. The variables yi(1) and yi(0) are jointly unobservable, and for each i, we
observe one yi = tiyi(1) + (1 −ti)yi(0), and not the other.
Also denote a ﬁxed vector of exogenous confounders (measured at pretreatment) as Xi. These
variables are deﬁned in the hope or under the assumption that conditioning on them appro-
priately will make inferences ignorable; see Ho, Imai, King, and Stuart (2007) for details.
Measures of balance should be computed with respect to all of X, even if some methods of
matching only use some components.

<!-- p.3 -->
Journal of Statistical Software
3
2.1. Preprocessing via matching
If ti and Xi were independent, we would not need to control for Xi, and any parametric
analysis would eﬀectively reduce to a diﬀerence in means of Y for the treated and control
groups. The goal of matching is to preprocess the data prior to the parametric analysis so
that the actual relationship between ti and Xi is eliminated or reduced without introducing
bias and or increasing ineﬃciency too much.
When matching we select, duplicate, or selectively drop observations from our data, and we
do so without inducing bias as long as we use a rule that is a function only of ti and Xi and
does not depend on the outcome variable Yi. Many methods that oﬀer this preprocessing
are included here, including exact, subclassiﬁcation, nearest neighbor, optimal, and genetic
matching. For many of these methods the propensity score — deﬁned as the probability of
receiving the treatment given the covariates — is a key tool. In order to avoid changing the
quantity of interest, most MatchIt routines work by retaining all treated units and selecting
(or weighting) control units to include in the ﬁnal data set; this enables one to estimate the
average treatment eﬀect on the treated (the purpose of which is described in Section 2.3).
MatchIt implements and evaluates the choice of the rules for matching. Matching sometimes
increases eﬃciency by eliminating heterogeneity or deleting observations outside of an area
where a model can reasonably be used to extrapolate, but one needs to be careful not to lose
too many observations in matching or eﬃciency will drop more than the reduction in bias
that is achieved.
The simplest way to obtain good matches (as deﬁned above) is to use one-to-one exact match-
ing, which pairs each treated unit with one control unit for which the values of Xi are identi-
cal. However, with many covariates and ﬁnite numbers of potential matches, suﬃcient exact
matches often cannot be found. Indeed, many of the other methods implemented in MatchIt
attempt to balance the overall covariate distributions as much as possible, when suﬃcient
one-to-one exact matches are not available.
A key point in Ho, Imai, King, and Stuart (2007) is that matching methods by themselves are
not methods of estimation: every use of matching in the literature involves an analysis step
following the matching procedure, but almost all analyses use a simple diﬀerence in means.
This procedure is appropriate only if exact matching was conducted. In almost all other cases,
some adjustment is required, and there is no reason to degrade your inferences by using an
inferior method of analysis such as a diﬀerence in means even when improving your inferences
via preprocessing. Thus, with MatchIt, you can improve your analyses in two ways. MatchIt
analyses are “doubly robust” in that if either the matching analysis or the analysis model is
correct (but not necessarily both) your inferences will be statistically consistent. In practice,
the modeling choices you make at the analysis stage will be much less consequential if you
match ﬁrst.
2.2. Checking balance
The goal of matching is to create a data set that looks closer to one that would result from a
perfectly blocked (and possibly randomized) experiment. When we get close to attaining this
goal, we break the link between the treatment variable and the pre-treatment controls, which
makes the parametric form of the analysis model less relevant or irrelevant entirely. To break
this link, we need the distribution of covariates to be the same within the matched treated
and control groups.

<!-- p.4 -->
4
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
A crucial part of any matching procedure is, therefore, to assess how close the (empirical)
covariate distributions are in the two groups, which is known as “balance.” Because the
outcome variable is not used in the matching procedure, any number of matching methods
can be tried and evaluated, and the one matching procedure that leads to the best balance
can be chosen.
MatchIt provides a number of ways to assess the balance of covariates after matching, includ-
ing numerical summaries such as the mean Diff. (diﬀerence in means) or the diﬀerence in
means divided by the treated group standard deviation, and summaries based on quantile-
quantile plots that compare the empirical distributions of each covariate. The widely used
procedure of doing t-tests of the diﬀerence in means is highly misleading and should never be
used to assess balance; see Imai, King, and Stuart (2008b). These balance diagnostics should
be performed on all variables in X, even if some are excluded from one of the matching
procedures.
2.3. Conducting analyses after matching
The most common way that parametric analyses are used to compute quantities of interest
(without matching) is by (statistically) holding constant some explanatory variables, changing
others, and computing predicted or expected values and taking the diﬀerence or ratio, all by
using the parametric functional form. In the case of causal inference, this would mean looking
at the eﬀect on the expected value of the outcome variable when changing T from 0 to 1,
while holding constant the pretreatment control variables X at their means or medians. This,
and indeed any other appropriate analysis procedure, would be a perfectly reasonable way to
proceed with analysis after matching. If it is the chosen way to proceed, then either treated or
control units may be deleted during the matching stage, since the same parametric structure
is assumed to apply to all observations.
In other instances, researchers wish to reduce the assumptions inherent in their statistical
model and so want to allow for the possibility that their treatment eﬀect varies over observa-
tions. In this situation, one popular quantity of interest used is the average treatment eﬀect on
the treated (ATT). For example, for the treated group, the potential outcomes under control,
Yi(0), are missing, whereas the outcomes under treatment, Yi(1), are observed, and the goal
of the analysis is to impute the missing outcomes, Yi(0) for observations with Ti = 1. We
do this via simulation using a parametric statistical model such as linear regression, logit, or
others (as described below). Once those potential outcomes are imputed from the model, the
estimate of individual i’s treatment eﬀect is Yi(1) −bYi(0) where bYi(0) is a predicted value of
the dependent variable for unit i under the counterfactual condition where Ti = 0. The in-
sample average treatment eﬀect for the treated individuals can then be obtained by averaging
this diﬀerence over all observations i where in fact Ti = 1. Most MatchIt algorithms retain
all treated units, and choose some subset of or repeated units from the control group, so
that estimating the ATT is straightforward. If one chooses options that allow matching with
replacement, or any solution that has diﬀerent numbers of controls (or treateds) within each
subclass or strata (such as full matching), then the parametric analysis following matching
must accommodate these procedures, such as by using ﬁxed eﬀects or weights, as appropriate.
(Similar procedures can also be used to estimate various other quantities of interest such as
the average treatment eﬀect by computing it for all observations, but then one must be aware
that the quantity of interest may change during the matching procedure as some control units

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
