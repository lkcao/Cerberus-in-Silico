# Imputation Models (part 1/3)

Source: van Buuren & Groothuis-Oudshoorn (2011) mice: Multivariate Imputation by Chained Equations in R, Journal of Statistical Software 45(3). PDF pages 15-24. Cite as [JSSmice/002_imputation_models_part_1_3.md p.N].

<!-- p.15 -->
Journal of Statistical Software
15
fmi lambda
(Intercept) 0.35
0.27
age
0.43
0.35
bmi
0.32
0.24
We ﬁnd that actually both age and chl are signiﬁcant eﬀects. This is the result that can be
reported.
3. Imputation models
3.1. Seven choices
The speciﬁcation of the imputation model is the most challenging step in multiple imputation.
What are the choices that we need to make, and in what order? There are seven main choices:
1. First, we should decide whether the missing at random (MAR) assumption (Rubin 1976)
is plausible. The MAR assumption is a suitable starting point in many practical cases,
but there are also cases where the assumption is suspect. Schafer (1997, pp. 20–23)
provides a good set of practical examples. MICE can handle both MAR and missing not
at random (MNAR). Multiple imputation under MNAR requires additional modeling
assumptions that inﬂuence the generated imputations. There are many ways to do this.
We refer to Section 6.2 for an example of how that could be realized.
2. The second choice refers to the form of the imputation model. The form encompasses
both the structural part and the assumed error distribution. Within MICE the form
needs to be speciﬁed for each incomplete column in the data. The choice will be steered
by the scale of the dependent variable (i.e., the variable to be imputed), and preferably
incorporates knowledge about the relation between the variables. Section 3.2 describes
the possibilities within mice 2.9.
3. Our third choice concerns the set of variables to include as predictors into the imputation
model. The general advice is to include as many relevant variables as possible including
their interactions (Collins et al. 2001).
This may however lead to unwieldy model
speciﬁcations that could easily get out of hand.
Section 3.3 describes the facilities
within mice 2.9 for selecting the predictor set.
4. The fourth choice is whether we should impute variables that are functions of other
(incomplete) variables. Many data sets contain transformed variables, sum scores, in-
teraction variables, ratio’s, and so on. It can be useful to incorporate the transformed
variables into the multiple imputation algorithm. Section 3.4 describes how mice 2.9
deals with this situation using passive imputation.
5. The ﬁfth choice concerns the order in which variables should be imputed.
Several
strategies are possible, each with their respective pro’s and cons. Section 3.6 shows how
the visitation scheme of the MICE algorithm within mice 2.9 is under control of the
user.

<!-- p.16 -->
16
mice: Multivariate Imputation by Chained Equations in R
Method
Description
Scale type
Default
pmm
Predictive mean matching
numeric
Y
norm
Bayesian linear regression
numeric
norm.nob
Linear regression, non-Bayesian
numeric
mean
Unconditional mean imputation
numeric
2L.norm
Two-level linear model
numeric
logreg
Logistic regression
factor, 2 levels
Y
polyreg
Multinomial logit model
factor, >2 levels
Y
polr
Ordered logit model
ordered, >2 levels
Y
lda
Linear discriminant analysis
factor
sample
Random sample from the observed data
any
Table 1: Built-in univariate imputation techniques. The techniques are coded as functions
named mice.impute.pmm(), and so on.
6. The sixth choice concerns the setup of the starting imputations and the number of
iterations. The convergence of the MICE algorithm can be monitored in many ways.
Section 4.3 outlines some techniques in mice 2.9 that assist in this task.
7. The seventh choice is m, the number of multiply imputed data sets. Setting m too low
may result in large simulation error, especially if the fraction of missing information is
high.
Please realize that these choices are always needed. The analysis in Section 2.4 imputed the
nhanes data using just a minimum of speciﬁcations and relied on mice defaults. However,
these default choices are not necessarily the best for your data. There is no magical setting
that produces appropriate imputations in every problem. Real problems need tailoring. It is
our hope that the software will invite you to go beyond the default settings.
3.2. Univariate imputation methods
In MICE one speciﬁes a univariate imputation model of each incomplete variable.
Both
the structural part of the imputation model and the error distribution need to be speciﬁed.
The choice will depend on, amongst others, the scale of the variable to be imputed. The
univariate imputation method takes a set of (at that moment) complete predictors, and returns
a single imputation for each missing entry in the incomplete target column. The mice 2.9
package supplies a number of built-in univariate imputation models. These all have names
mice.impute.name, where name identiﬁes the univariate imputation method.
Table 1 contains the list of built-in imputation functions. The default methods are indicated.
The method argument of mice() speciﬁes the imputation method per column and overrides
the default. If method is speciﬁed as one string, then all visited data columns (cf. Section 3.6)
will be imputed by the univariate function indicated by this string. So
R> imp <- mice(nhanes, method = "norm")
speciﬁes that the function mice.impute.norm() is called for all columns.
Alternatively,
method can be a vector of strings of length ncol(data) specifying the function that is applied
to each column. Columns that need not be imputed have method "". For example,

<!-- p.17 -->
Journal of Statistical Software
17
R> imp <- mice(nhanes, meth = c("", "norm", "pmm", "mean"))
applies diﬀerent methods for diﬀerent columns. The nhanes2 data frame contains one poly-
tomous, one binary and two numeric variables.
R> str(nhanes2)
'data.frame':
25 obs. of
4 variables:
$ age: Factor w/ 3 levels "20-39","40-59",..: 1 2 1 3 1 3 1 1 2 2 ...
$ bmi: num
NA 22.7 NA NA 20.4 NA 22.5 30.1 22 NA ...
$ hyp: Factor w/ 2 levels "no","yes": NA 1 1 NA 1 NA 1 1 1 NA ...
$ chl: num
NA 187 187 NA 113 184 118 187 238 NA ...
Imputations can be created as
R> imp <- mice(nhanes2, me = c("polyreg", "pmm", "logreg", "norm"))
where function mice.impute.polyreg() is used to impute the ﬁrst (categorical) variable age,
mice.impute.ppm() for the second numeric variable bmi, function mice.impute.logreg()
for the third binary variable hyp and function mice.impute.norm() for the numeric variable
chl. The me parameter is a legal abbreviation of the method argument.
Empty imputation method
The mice() function will automatically skip imputation of variables that are complete. One
of the problems in previous versions this function was that all incomplete data needed to
be imputed. In mice 2.9 it is possible to skip imputation of selected incomplete variables by
specifying the empty method "". This works as long as the incomplete variable that is skipped
is not being used as a predictor for imputing other variables. The mice() function will detect
this case, and automatically remove the variable from the predictor list. For example, suppose
that we do not want to impute bmi, but still want to retain in it the imputed data. We can
run the following
R> imp <- mice(nhanes2, meth = c("", "", "logreg", "norm"))
This statement runs because bmi is removed from the predictor list. When removal is not
possible, the program aborts with an error message like
Error in check.predictorMatrix(predictorMatrix, method, varnames,
nmis, : Variable bmi is used, has missing values, but is not imputed
Section 3.3 explains how to solve this problem.
Perfect prediction
Previous versions produced warnings like fitted probabilities numerically 0 or 1
occurred and algorithm did not converge on these data. These warnings are caused by
the sample size of 25 relative to the number of parameters. mice 2.9 implements more stable

<!-- p.18 -->
18
mice: Multivariate Imputation by Chained Equations in R
algorithms into mice.impute.logreg() and mice.impute.polyreg() based on augmenting
the rows prior to imputation (White et al. 2010).
Default imputation method
The mice package distinguishes between four types of variables: numeric, binary (factor with
2 levels), and unordered (factor with more than 2 levels) and ordered (ordered factor with
more than 2 levels). Each type has a default imputation method, which are indicated in
Table 1.
These defaults can be changed by the defaultMethod argument to the mice()
function. For example
R> mice(nhanes2, defaultMethod = c("norm", "logreg", "polyreg", "polr"))
applies the function mice.impute.norm() to each numeric variable in nhanes instead of
mice.impute.pmm(). It leaves the defaults for binary and categorical data unchanged. The
mice() function checks the type of the variable against the speciﬁed imputation method, and
produces a warning if a type mismatch is found.
Overview of imputation methods
The function mice.impute.pmm() implements predictive mean matching (Little 1988), a gen-
eral purpose semi-parametric imputation method. Its main virtues are that imputations are
restricted to the observed values and that it can preserve non-linear relations even if the
structural part of the imputation model is wrong. It is a good overall imputation method.
The functions mice.impute.norm() and mice.impute.norm.nob() impute according to a
linear imputation model, and are fast and eﬃcient if the model residuals are close to normal.
The second model ignores any sampling uncertainty of the imputation model, so it is only
appropriate for very large samples. The method mice.impute.mean() simply imputes the
mean of the observed data. Mean imputation is known to be a bad strategy, and the user
should be aware of the implications.
The function mice.impute.2L.norm() imputes according to the heteroscedastic linear two-
level model by a Gibbs sampler (Note: Interpret ‘2L’ as ‘two levels’, not as ‘twenty-one’). It
is new in mice 2.9. The method considerably improves upon standard methods that ignore
the clustering structure, or that model the clustering as ﬁxed eﬀects (van Buuren 2010). See
multilevel imputation in Section 3.3 for an example.
The function mice.impute.polyreg() imputes factor with two or more levels by the multi-
nomial model using the multinom() function in nnet (Venables and Ripley 2002) for the hard
work. The function mice.impute.polr() implements the ordered logit model, also known
as the proportional odds model. It calls polr from MASS (Venables and Ripley 2002). The
function mice.impute.lda() uses the MASS function lda() for linear discriminant analysis
to compute posterior probabilities for each incomplete case, and subsequently draws impu-
tations from these posteriors. This statistical properties of this method are not as good as
mice.impute.polyreg()(Brand 1999), but it is a bit faster and uses fewer resources. The
maximum number of categories these function handle is set to 50.
Finally, the function
mice.impute.sample() just takes a random draw from the observed data, and imputes these
into missing cells.
This function does not condition on any other variable.
mice() calls
mice.impute.sample() for initialization.

<!-- p.19 -->
Journal of Statistical Software
19
The univariate imputation functions are designed to be called from the main function mice(),
and this is by far the easiest way to invoke them. It is however possible to call them directly,
assuming that the arguments are all properly speciﬁed.
See the documentation for more
details.
3.3. Predictor selection
One of the most useful features of the MICE algorithm is the ability to specify the set of
predictors to be used for each incomplete variable. The basic speciﬁcation is made through
the predictorMatrix argument, which is a square matrix of size ncol(data) containing 0/1
data. Each row in predictorMatrix identiﬁes which predictors are to be used for the variable
in the row name. If diagnostics = TRUE (the default), then mice() returns a mids object
containing a predictorMatrix entry. For example, type
R> imp <- mice(nhanes, print = FALSE)
R> imp$predictorMatrix
age bmi hyp chl
age
0
0
0
0
bmi
1
0
1
1
hyp
1
1
0
1
chl
1
1
1
0
The row correspond to incomplete target variables, in the sequence as they appear in data.
Row and column names of the predictorMatrix are ignored on input, and overwritten by
mice() on output. A value of 1 indicates that the column variable is used as a predictor
to impute the target (row) variable, and a 0 means that it is not used. Thus, in the above
example, bmi is predicted from age, hyp and chl. Note that the diagonal is 0 since a variable
cannot predict itself. Since age contains no missing data, mice() silently sets all values in
the row to 0. The default setting of the predictorMatrix speciﬁes that all variables predict
all others.
Removing a predictor
The user can specify a custom predictorMatrix, thereby eﬀectively regulating the number of
predictors per variable. For example, suppose that bmi is considered irrelevant as a predictor.
Setting all entries within the bmi column to zero eﬀectively removes it from the predictor set,
e.g.,
R> pred <- imp$predictorMatrix
R> pred[, "bmi"] <- 0
R> pred
age bmi hyp chl
age
0
0
0
0
bmi
1
0
1
1
hyp
1
0
0
1
chl
1
0
1
0

<!-- p.20 -->
20
mice: Multivariate Imputation by Chained Equations in R
will not use bmi as a predictor, but still impute it. Using this new speciﬁcation, we create
imputations as
R> imp <- mice(nhanes, pred = pred, pri = FALSE)
This imputes the incomplete variables hyp and chl without using bmi as a predictor.
Skipping imputation
Suppose that we want to skip imputation of bmi, and leave it as it is. This can be achieved
by 1) eliminating bmi from the predictor set, and 2) setting the imputation method to "".
More speciﬁcally
R> ini <- mice(nhanes2, maxit = 0, pri = FALSE)
R> pred <- ini$pred
R> pred[, "bmi"] <- 0
R> meth <- ini$meth
R> meth["bmi"] <- ""
R> imp <- mice(nhanes2, meth = meth, pred = pred, pri = FALSE)
R> imp$imp$bmi
1
2
3
4
5
1
NA NA NA NA NA
3
NA NA NA NA NA
4
NA NA NA NA NA
6
NA NA NA NA NA
10 NA NA NA NA NA
11 NA NA NA NA NA
12 NA NA NA NA NA
16 NA NA NA NA NA
21 NA NA NA NA NA
The ﬁrst statement calls mice() with the maximum number of iterations maxit set to zero.
This is a fast way to create the mids object called ini containing the default settings. It
is then easy to copy and edit the predictorMatrix and method arguments of the mice()
function. Now mice() will impute NA into the missing values of bmi. In eﬀect, the original
bmi (with the missing values included) is copied into the multiply imputed data set. This
technique is not only useful for ‘keeping all the data together’, but also opens up ways to
performs imputation by nested blocks of variables. For examples where this could be useful,
see Shen (2000) and Rubin (2003).
Intercept imputation
Eliminating all predictors for bmi can be done by
R> pred <- ini$pred
R> pred["bmi", ] <- 0
R> imp <- mice(nhanes2, pred = pred, pri = FALSE, seed = 51162)
R> imp$imp$bmi

<!-- p.21 -->
Journal of Statistical Software
21
1
2
3
4
5
1
20.4 27.2 22.0 25.5 27.4
3
27.4 22.5 24.9 22.7 33.2
4
20.4 20.4 24.9 27.2 27.5
6
22.5 27.5 26.3 20.4 24.9
10 27.2 20.4 27.2 26.3 22.7
11 22.7 22.5 22.7 29.6 25.5
12 29.6 28.7 22.5 33.2 27.4
16 27.4 22.5 35.3 22.7 20.4
21 30.1 27.4 24.9 20.4 27.2
Imputations for bmi are now sampled (by mice.impute.pmm()) under the intercept-only
model. Note that these imputations are appropriate only under the MCAR assumption.
Multilevel imputation
Imputation of multilevel data poses special problems. Most techniques have been developed
under the joint modeling perspective (Schafer and Yucel 2002; Yucel 2008; Goldstein et al.
2009). Some work within the context of FCS has been done (Jacobusse 2005), but this is still
an open research area. The mice 2.9 package include the mice.impute.2L.norm() function,
which can be used to impute missing data under a linear multilevel model. The function
was contributed by Roel de Jong, and implements the Gibbs sampler for the linear multilevel
model where the within-class error variance is allowed to vary (Kasim and Raudenbush 1998).
Heterogeneity in the variances is essential for getting good imputations in multilevel data.
The method is an improvement over simpler methods like ﬂat-ﬁle imputation or per-group
imputation (van Buuren 2010).
Using mice.impute.2L.norm() (or equivalently mice.impute.2l.norm()) deviates from other
univariate imputation functions in mice 2.9 in two respects. It requires the speciﬁcation of
the ﬁxed eﬀects, the random eﬀects and the class variable. Furthermore, it assumes that the
predictors contain a column of ones representing the intercept. Random eﬀects are coded
in the predictor matrix as a ‘2’. The class variable (only one is allowed) is coded by a ‘-2’.
The example below uses the popularity data of (Hox 2002). The dependent variable is pupil
popularity, which contains 848 missing values. There are two random eﬀects: const (in-
tercept) and sex (slope), one ﬁxed eﬀect, teacher experience (texp), and one class variable
(school). Imputations can be generated as
R> popmis[1:3, ]
pupil school popular sex texp const teachpop
1
1
1
NA
1
24
1
7
2
2
1
NA
0
24
1
7
3
3
1
7
1
24
1
6
R> ini <- mice(popmis, maxit = 0)
R> pred <- ini$pred
R> pred["popular", ] <- c(0, -2, 0, 2, 1, 2, 0)
R> imp <- mice(popmis, meth = c("", "", "2l.norm", "", "",
+
"", ""), pred = pred, maxit = 1, seed = 71152)

<!-- p.22 -->
22
mice: Multivariate Imputation by Chained Equations in R
iter imp variable
1
1
popular
1
2
popular
1
3
popular
1
4
popular
1
5
popular
The extension to the multivariate case will be obvious, but relatively little is known about
the statistical properties.
Advice on predictor selection
The predictorMatrix argument is especially useful when dealing with data sets with a large
number of variables. We now provide some advice regarding the selection of predictors for
large data, especially with many incomplete data.
As a general rule, using every bit of available information yields multiple imputations that
have minimal bias and maximal certainty (Meng 1995; Collins et al. 2001). This principle
implies that the number of predictors should be chosen as large as possible. Including as many
predictors as possible tends to make the MAR assumption more plausible, thus reducing the
need to make special adjustments for NMAR mechanisms (Schafer 1997).
However, data sets often contain several hundreds of variables, all of which can potentially
be used to generate imputations. It is not feasible (because of multicollinearity and computa-
tional problems) to include all these variables. It is also not necessary. In our experience, the
increase in explained variance in linear regression is typically negligible after the best, say,
15 variables have been included. For imputation purposes, it is expedient to select a suitable
subset of data that contains no more than 15 to 25 variables. van Buuren et al. (1999) provide
the following strategy for selecting predictor variables from a large data base:
1. Include all variables that appear in the complete-data model, i.e., the model that will
be applied to the data after imputation.
Failure to do so may bias the complete-
data analysis, especially if the complete-data model contains strong predictive relations.
Note that this step is somewhat counter-intuitive, as it may seem that imputation
would artiﬁcially strengthen the relations of the complete-data model, which is clearly
undesirable.
If done properly however, this is not the case.
On the contrary, not
including the complete-data model variables will tend to bias the results towards zero.
Note that interactions of scientiﬁc interest also need to be included into the imputation
model.
2. In addition, include the variables that are related to the nonresponse. Factors that
are known to have inﬂuenced the occurrence of missing data (stratiﬁcation, reasons for
nonresponse) are to be included on substantive grounds. Others variables of interest are
those for which the distributions diﬀer between the response and nonresponse groups.
These can be found by inspecting their correlations with the response indicator of the
variable to be imputed. If the magnitude of this correlation exceeds a certain level, then
the variable is included.
3. In addition, include variables that explain a considerable amount of variance.
Such

<!-- p.23 -->
Journal of Statistical Software
23
predictors help to reduce the uncertainty of the imputations. They are crudely identiﬁed
by their correlation with the target variable.
4. Remove from the variables selected in steps 2 and 3 those variables that have too
many missing values within the subgroup of incomplete cases. A simple indicator is the
percentage of observed cases within this subgroup, the percentage of usable cases.
Most predictors used for imputation are incomplete themselves. In principle, one could apply
the above modeling steps for each incomplete predictor in turn, but this may lead to a cascade
of auxiliary imputation problems. In doing so, one runs the risk that every variable needs to be
included after all. In practice, there is often a small set of key variables, for which imputations
are needed, which suggests that steps 1 through 4 are to be performed for key variables only.
This was the approach taken in van Buuren et al. (1999), but it may miss important predictors
of predictors. A safer and more eﬃcient, though more laborious, strategy is to perform the
modeling steps also for the predictors of predictors of key variables. This is done in Oudshoorn
et al. (1999). We expect that it is rarely necessary to go beyond predictors of predictors. At
the terminal node, we can apply a simply method like mice.impute.sample() that does not
need any predictors for itself.
Quick predictor selection
Correlations for the strategy outlined above can be calculated with the standard function
cor(). For example,
R> round(cor(nhanes, use = "pair"), 3)
age
bmi
hyp
chl
age
1.000 -0.372 0.506 0.507
bmi -0.372
1.000 0.051 0.373
hyp
0.506
0.051 1.000 0.429
chl
0.507
0.373 0.429 1.000
calculates Pearson correlations using all available cases in each pair of variables. Similarly,
R> round(cor(y = nhanes, x = !is.na(nhanes), use = "pair"),
+
3)
age
bmi
hyp
chl
age
NA
NA
NA
NA
bmi
0.086
NA
0.139 0.053
hyp
0.008
NA
NA 0.045
chl -0.040 -0.012 -0.107
NA
calculates the mutual correlations between the data and the response indicators. The warning
can be safely ignored and is caused by the fact that age contains no missing data.
The proportion of usable cases measures how many cases with missing data on the target
variable actually have observed values on the predictor. The proportion will be low if both

<!-- p.24 -->
24
mice: Multivariate Imputation by Chained Equations in R
target and predictor are missing on the same cases. If so, the predictor contains only little
information to impute the target variable, and could be dropped from the model, especially
if the bivariate relation is not primary scientiﬁc interest. The proportion of usable cases can
be calculated as
R> p <- md.pairs(nhanes)
R> round(p$mr/(p$mr + p$mm), 3)
age bmi
hyp
chl
age NaN NaN
NaN
NaN
bmi
1 0.0 0.111 0.222
hyp
1 0.0 0.000 0.125
chl
1 0.3 0.300 0.000
For imputing hyp only 1 out of 8 cases was observed in predictor chl. Thus, predictor chl
does not contain much information to impute hyp, despite the substantial correlation of 0.42.
If the relation is of no further scientiﬁc interest, omitting predictor chl from the model to
impute hyp will only have a small eﬀect. Note that proportion of usable cases is asymmetric.
mice 2.9 contains a new function quickpred() that calculates these quantities, and combines
them automatically in a predictorMatrix that can be used to call mice(). The quickpred()
function assumes that the correlation is a sensible measure for the data at hand (e.g., order
of factor levels should be reasonable). For example,
R> quickpred(nhanes)
age bmi hyp chl
age
0
0
0
0
bmi
1
0
1
1
hyp
1
0
0
1
chl
1
1
1
0
yields a predictorMatrix for a model that includes all predictors with an absolute correlation
with the target or with the response indicator of at least 0.1 (the default value of the mincor
argument). Observe that the predictor matrix need not always be symmetric. In particular,
bmi is not a predictor of hyp, but hyp is a predictor of bmi here. This can occur because the
correlation of hyp with the response indicator of bmi (0.139) exceeds the threshold.
The quickpred() function has arguments that change the minimum correlation, that allow
to select predictor based on their proportion of usable cases, and that can specify variables
that should always be included or excluded. It is also possible to specify thresholds per target
variable, or even per target-predictor combination. See the help ﬁles for more details.
It is easy to use the function in conjunction with mice(). For example,
R> imp <- mice(nhanes, pred = quickpred(nhanes, minpuc = 0.25,
+
include = "age"))
imputes the data from a model where the minimum proportion of usable cases is at least 0.25
and that always includes age as a predictor.
