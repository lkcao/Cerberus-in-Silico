# Introduction

Source: Bates, Machler, Bolker & Walker (2015) Fitting Linear Mixed-Effects Models Using lme4, Journal of Statistical Software 67(1). PDF pages 1-6. Cite as [JSSlme4/000_introduction.md p.N].

<!-- p.1 -->
JSS
Journal of Statistical Software
October 2015, Volume 67, Issue 1.
doi: 10.18637/jss.v067.i01
Fitting Linear Mixed-Eﬀects Models Using lme4
Douglas Bates
University of Wisconsin-Madison
Martin Mächler
ETH Zurich
Benjamin M. Bolker
McMaster University
Steven C. Walker
McMaster University
Abstract
Maximum likelihood or restricted maximum likelihood (REML) estimates of the pa-
rameters in linear mixed-eﬀects models can be determined using the lmer function in the
lme4 package for R. As for most model-ﬁtting functions in R, the model is described in
an lmer call by a formula, in this case including both ﬁxed- and random-eﬀects terms.
The formula and data together determine a numerical representation of the model from
which the proﬁled deviance or the proﬁled REML criterion can be evaluated as a function
of some of the model parameters. The appropriate criterion is optimized, using one of
the constrained optimization functions in R, to provide the parameter estimates. We de-
scribe the structure of the model, the steps in evaluating the proﬁled deviance or REML
criterion, and the structure of classes or types that represents such a model. Suﬃcient
detail is included to allow specialization of these structures by users who wish to write
functions to ﬁt specialized linear mixed models, such as models incorporating pedigrees or
smoothing splines, that are not easily expressible in the formula language used by lmer.
Keywords: sparse matrix methods, linear mixed models, penalized least squares, Cholesky
decomposition.
1. Introduction
The lme4 package (Bates, Maechler, Bolker, and Walker 2015) for R (R Core Team 2015)
provides functions to ﬁt and analyze linear mixed models, generalized linear mixed models
and nonlinear mixed models. In each of these names, the term “mixed” or, more fully, “mixed
eﬀects”, denotes a model that incorporates both ﬁxed- and random-eﬀects terms in a linear
predictor expression from which the conditional mean of the response can be evaluated. In this
paper we describe the formulation and representation of linear mixed models. The techniques

<!-- p.2 -->
2
Linear Mixed Models with lme4
used for generalized linear and nonlinear mixed models will be described separately, in a
future paper.
At present, the main alternative to lme4 for mixed modeling in R is the nlme package (Pin-
heiro, Bates, DebRoy, Sarkar, and R Core Team 2015). The main features distinguishing
lme4 from nlme are (1) more eﬃcient linear algebra tools, giving improved performance on
large problems; (2) simpler syntax and more eﬃcient implementation for ﬁtting models with
crossed random eﬀects; (3) the implementation of proﬁle likelihood conﬁdence intervals on
random-eﬀects parameters; and (4) the ability to ﬁt generalized linear mixed models (al-
though in this paper we restrict ourselves to linear mixed models). The main advantage of
nlme relative to lme4 is a user interface for ﬁtting models with structure in the residuals (var-
ious forms of heteroscedasticity and autocorrelation) and in the random-eﬀects covariance
matrices (e.g., compound symmetric models). With some extra eﬀort, the computational
machinery of lme4 can be used to ﬁt structured models that the basic lmer function cannot
handle (see Appendix A).
The development of general software for ﬁtting mixed models remains an active area of re-
search with many open problems. Consequently, the lme4 package has evolved since it was
ﬁrst released, and continues to improve as we learn more about mixed models. However,
we recognize the need to maintain stability and backward compatibility of lme4 so that it
continues to be broadly useful. In order to maintain stability while continuing to advance
mixed-model computation, we have developed several additional frameworks that draw on
the basic ideas of lme4 but modify its structure or implementation in various ways. These
descendants include the MixedModels package (Bates 2015) in Julia (Bezanson, Karpinski,
Shah, and Edelman 2012), the lme4pureR package (Bates and Walker 2013) in R, and the
ﬂexLambda development branch of lme4. The current article is largely restricted to describing
the current stable version of the lme4 package (1.1-10), with Appendix A describing hooks
into the computational machinery that are designed for extension development. The gamm4
(Wood and Scheipl 2014) and blme (Dorie 2015; Chung, Rabe-Hesketh, Dorie, Gelman, and
Liu 2013) packages currently make use of these hooks.
Another goal of this article is to contrast the approach used by lme4 with previous formu-
lations of mixed models. The expressions for the proﬁled log-likelihood and proﬁled REML
(restricted maximum likelihood) criteria derived in Section 3.4 are similar to those presented
in Bates and DebRoy (2004) and, indeed, are closely related to “Henderson’s mixed-model
equations” (Henderson Jr. 1982).
Nonetheless there are subtle but important changes in
the formulation of the model and in the structure of the resulting penalized least squares
(PLS) problem to be solved (Section 3.6). We derive the current version of the PLS problem
(Section 3.2) and contrast this result with earlier formulations (Section 3.5).
This article is organized into four main sections (Sections 2, 3, 4 and 5), each of which
corresponds to one of the four largely separate modules that comprise lme4. Before describing
the details of each module, we describe the general form of the linear mixed model underlying
lme4 (Section 1.1); introduce the sleepstudy data that will be used as an example throughout
(Section 1.2); and broadly outline lme4’s modular structure (Section 1.3).
1.1. Linear mixed models
Just as a linear model is described by the distribution of a vector-valued random response
variable, Y, whose observed value is yobs, a linear mixed model is described by the distribution

<!-- p.3 -->
Journal of Statistical Software
3
of two vector-valued random variables: Y, the response, and B, the vector of random eﬀects.
In a linear model the distribution of Y is multivariate normal,
Y ∼N(Xβ + o, σ2W −1),
(1)
where n is the dimension of the response vector, W is a diagonal matrix of known prior
weights, β is a p-dimensional coeﬃcient vector, X is an n×p model matrix, and o is a vector
of known prior oﬀset terms. The parameters of the model are the coeﬃcients β and the scale
parameter σ.
In a linear mixed model it is the conditional distribution of Y given B = b that has such a
form,
(Y|B = b) ∼N(Xβ + Zb + o, σ2W −1),
(2)
where Z is the n×q model matrix for the q-dimensional vector-valued random-eﬀects variable,
B, whose value we are ﬁxing at b. The unconditional distribution of B is also multivariate
normal with mean zero and a parameterized q × q variance-covariance matrix, Σ,
B ∼N(0, Σ).
(3)
As a variance-covariance matrix, Σ must be positive semideﬁnite. It is convenient to express
the model in terms of a relative covariance factor, Λθ, which is a q × q matrix, depending on
the variance-component parameter, θ, and generating the symmetric q×q variance-covariance
matrix, Σ, according to
Σθ = σ2ΛθΛ⊤
θ ,
(4)
where σ is the same scale factor as in the conditional distribution (2).
Although Equations 2, 3, and 4 fully describe the class of linear mixed models that lme4 can
ﬁt, this terse description hides many important details. Before moving on to these details,
we make a few observations:
• This formulation of linear mixed models allows for a relatively compact expression for
the proﬁled log-likelihood of θ (Section 3.4, Equation 34).
• The matrices associated with random eﬀects, Z and Λθ, typically have a sparse structure
with a sparsity pattern that encodes various model assumptions. Sections 2.3 and 3.7
provide details on these structures, and how to represent them eﬃciently.
• The interface provided by lme4’s lmer function is slightly less general than the model
described by Equations 2, 3, and 4. To take advantage of the entire range of possibili-
ties, one may use the modular functions (Sections 1.3 and Appendix A) or explore the
experimental ﬂexLambda branch of lme4 on Github.
1.2. Example
Throughout our discussion of lme4, we will work with a data set on the average reaction time
per day for subjects in a sleep deprivation study (Belenky et al. 2003). On day 0 the subjects
had their normal amount of sleep. Starting that night they were restricted to 3 hours of sleep
per night. The response variable, Reaction, represents average reaction times in milliseconds
(ms) on a series of tests given each Day to each Subject (Figure 1),

<!-- p.4 -->
4
Linear Mixed Models with lme4
Days of sleep deprivation
Average reaction time (ms)
200
250
300
350
400
450
G
G
G
G
GGGGGG
335
0 2 4 6 8
G
GGGGGGGGG
309
G
G
GGGG
G
GG
G
330
0 2 4 6 8
GG
G
GG
GG
G
G
G
331
GG
GGGG
G
GGG
310
0 2 4 6 8
G
G
GGG
G
G
G
G
G
351
GGG
GG
GG
G
G
G
333
0 2 4 6 8
GGGGGG
G
G
G
G
371
GG
G
GGG
G
G
G
G
332
0 2 4 6 8
GG
GG
G
GGG
GG
372
GGG
G
GG
G
GG
G
369
0 2 4 6 8
GG
GG
GG
G
GG
G
334
GGG
GG
GG
G
G
G
349
0 2 4 6 8
G
G
G
GGGGG
GG
352
GGGG
G
G
G
G
GG
370
0 2 4 6 8
GG
G
G
G
GGG
GG
337
GGGGG
G
G
G
GG
350
0 2 4 6 8
200
250
300
350
400
450
GGG
G
G
G
G
G
G
G
308
Figure 1: Average reaction time versus days of sleep deprivation by subject. Subjects ordered
(from left to right starting on the top row) by increasing slope of subject-speciﬁc linear
regressions.
R> str(sleepstudy)
'data.frame':
180 obs. of
3 variables:
$ Reaction: num
250 259 251 321 357 ...
$ Days
: num
0 1 2 3 4 5 6 7 8 9 ...
$ Subject : Factor w/ 18 levels "308","309","310",..: 1 1 1 1 1 1 1..
Each subject’s reaction time increases approximately linearly with the number of sleep-
deprived days. However, subjects also appear to vary in the slopes and intercepts of these
relationships, which suggests a model with random slopes and intercepts. As we shall see,
such a model may be ﬁtted by minimizing the REML criterion (Equation 39) using
R> fm1 <- lmer(Reaction ~ Days + (Days | Subject), sleepstudy)
The estimates of the standard deviations of the random eﬀects for the intercept and the slope
are 24.74 ms and 5.92 ms/day. The ﬁxed-eﬀects coeﬃcients, β, are 251.4 ms and 10.47 ms/day
for the intercept and slope. In this model, one interpretation of these ﬁxed eﬀects is that they
are the estimated population mean values of the random intercept and slope (Section 2.2).
We have chosen the sleepstudy example because it is a relatively small and simple example
to illustrate the theory and practice underlying lmer. However, lmer is capable of ﬁtting
more complex mixed models to larger data sets. For example, we direct the interested reader
to RShowDoc("lmerperf", package = "lme4") for examples that more thoroughly exercise
the performance capabilities of lmer.

<!-- p.5 -->
Journal of Statistical Software
5
Module
R function
Description
Formula
module
(Section 2)
lFormula
Accepts a mixed-model formula, data, and
other user inputs, and returns a list of objects
required to ﬁt a linear mixed model.
Objective
function
module
(Section 3)
mkLmerDevfun
Accepts the results of lFormula and returns a
function to calculate the deviance (or
restricted deviance) as a function of the
covariance parameters, θ.
Optimization
module
(Section 4)
optimizeLmer
Accepts a deviance function returned by
mkLmerDevfun and returns the results of the
optimization of that deviance function.
Output
module
(Section 5)
mkMerMod
Accepts an optimized deviance function and
packages the results into a useful object.
Table 1: The high-level modular structure of lmer.
1.3. High-level modular structure
The lmer function is composed of four largely independent modules. In the ﬁrst module, a
mixed-model formula is parsed and converted into the inputs required to specify a linear mixed
model (Section 2). The second module uses these inputs to construct an R function which
takes the covariance parameters, θ, as arguments and returns negative twice the log proﬁled
likelihood or the REML criterion (Section 3).
The third module optimizes this objective
function to produce maximum likelihood (ML) or REML estimates of θ (Section 4). Finally,
the fourth module provides utilities for interpreting the optimized model (Section 5).
To illustrate this modularity, we recreate the fm1 object by a series of four modular steps;
the formula module,
R> parsedFormula <- lFormula(formula = Reaction ~ Days + (Days | Subject),
+
data = sleepstudy)
the objective function module,
R> devianceFunction <- do.call(mkLmerDevfun, parsedFormula)
the optimization module,
R> optimizerOutput <- optimizeLmer(devianceFunction)
and the output module,
R> mkMerMod(rho = environment(devianceFunction), opt = optimizerOutput,
+
reTrms = parsedFormula$reTrms, fr = parsedFormula$fr)

<!-- p.6 -->
6
Linear Mixed Models with lme4
2. Formula module
2.1. Mixed-model formulas
Like most model-ﬁtting functions in R, lmer takes as its ﬁrst two arguments a formula spec-
ifying the model and the data with which to evaluate the formula. This second argument,
data, is optional but recommended and is usually the name of an R data frame. In the R
lm function for ﬁtting linear models, formulas take the form resp ~ expr, where resp deter-
mines the response variable and expr is an expression that speciﬁes the columns of the model
matrix. Formulas for the lmer function contain special random-eﬀects terms,
R> resp ~ FEexpr + (REexpr1 | factor1) + (REexpr2 | factor2) + ...
where FEexpr is an expression determining the columns of the ﬁxed-eﬀects model matrix, X,
and the random-eﬀects terms, (REexpr1 | factor1) and (REexpr2 | factor2), determine
both the random-eﬀects model matrix, Z (Section 2.3), and the structure of the relative co-
variance factor, Λθ (Section 2.3). In principle, a mixed-model formula may contain arbitrarily
many random-eﬀects terms, but in practice the number of such terms is typically low.
2.2. Understanding mixed-model formulas
Before describing the details of how lme4 parses mixed-model formulas (Section 2.3), we
provide an informal explanation and then some examples. Our discussion assumes familiarity
with the standard R modeling paradigm (Chambers 1993).
Each random-eﬀects term is of the form (expr | factor). The expression expr is evaluated
as a linear model formula, producing a model matrix following the same rules used in standard
R modeling functions (e.g., lm or glm). The expression factor is evaluated as an R factor.
One way to think about the vertical bar operator is as a special kind of interaction between
the model matrix and the grouping factor. This interaction ensures that the columns of the
model matrix have diﬀerent eﬀects for each level of the grouping factor. What makes this a
special kind of interaction is that these eﬀects are modeled as unobserved random variables,
rather than unknown ﬁxed parameters. Much has been written about important practical
and philosophical diﬀerences between these two types of interactions (e.g., Henderson Jr.
1982; Gelman 2005). For example, the random-eﬀects implementation of such interactions
can be used to obtain shrinkage estimates of regression coeﬃcients (e.g., Efron and Morris
1977), or account for lack of independence in the residuals due to block structure or repeated
measurements (e.g., Laird and Ware 1982).
Table 2 provides several examples of the right-hand-sides of mixed-model formulas.
The
ﬁrst example, (1 | g), is the simplest possible mixed-model formula, where each level of
the grouping factor, g, has its own random intercept. The mean and standard deviation of
these intercepts are parameters to be estimated. Our description of this model incorporates
any nonzero mean of the random eﬀects as ﬁxed-eﬀects parameters. If one wishes to specify
that a random intercept has a priori known means, one may use the offset function as in
the second model in Table 2. This model contains no ﬁxed eﬀects, or more accurately the
ﬁxed-eﬀects model matrix, X, has zero columns and β has length zero.
We may also construct models with multiple grouping factors. For example, if the observations
are grouped by g2, which is nested within g1, then the third formula in Table 2 can be used
