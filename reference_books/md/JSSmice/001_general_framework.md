# General framework

Source: van Buuren & Groothuis-Oudshoorn (2011) mice: Multivariate Imputation by Chained Equations in R, Journal of Statistical Software 45(3). PDF pages 4-15. Cite as [JSSmice/001_general_framework.md p.N].

<!-- p.4 -->
4
mice: Multivariate Imputation by Chained Equations in R
Furthermore, this document introduces a new strategy to specify the predictor matrix in
conjunction with passive imputation.
The amount and scope of example code has been
expanded considerably.
All programming code used in this paper is available in the ﬁle
v45i03.R along with the manuscript and as doc/JSScode.R in the mice package.
The intended audience of this paper consists of applied researchers who want to address prob-
lems caused by missing data by multiple imputation. The text assumes basic familiarity with
R. The document contains hands-on analysis using the mice package. We do not discuss prob-
lems of incomplete data in general. We refer to the excellent books by Little and Rubin (2002)
and Schafer (1997). Theory and applications of multiple imputation have been developed in
Rubin (1987) and Rubin (1996). van Buuren (2012) introduces multiple imputation from an
applied perspective.
Package mice 2.9 was written in pure R using old-style S3 classes and methods. mice 2.9 was
written and tested in R 2.12.2. The package has a simple architecture, is highly modular, and
allows easy access to all program code from within the R environment.
2. General framework
To the uninitiated, multiple imputation is a bewildering technique that diﬀers substantially
from conventional statistical approaches.
As a result, the ﬁrst-time user may get lost in
a labyrinth of imputation models, missing data mechanisms, multiple versions of the data,
pooling, and so on. This section describes a modular approach to multiple imputation that
forms the basis of the architecture of mice. The philosophy behind the MICE methodology is
that multiple imputation is best done as a sequence of small steps, each of which may require
diagnostic checking. Our hope is that the framework will aid the user to map out the steps
needed in practical applications.
2.1. Notation
Let Yj with (j = 1, . . . , p) be one of p incomplete variables, where Y = (Y1, . . . , Yp). The
observed and missing parts of Yj are denoted by Y obs
j
and Y mis
j
, respectively, so Y obs =
(Y obs
1
, . . . , Y obs
p
) and Y mis = (Y mis
1
, . . . , Y mis
p
) stand for the observed and missing data in Y .
The number of imputation is equal to m ≥1. The hth imputed data sets is denoted as Y (h)
where h = 1, . . . , m. Let Y−j = (Y1, . . . , Yj−1, Yj+1, . . . , Yp) denote the collection of the p −1
variables in Y except Yj. Let Q denote the quantity of scientiﬁc interest (e.g., a regression
coeﬃcient). In practice, Q is often a multivariate vector. More generally, Q encompasses any
model of scientiﬁc interest.
2.2. Modular approach to multiple imputation
Figure 1 illustrates the three main steps in multiple imputation: imputation, analysis and
pooling. The software stores the results of each step in a speciﬁc class: mids, mira and mipo.
We now explain each of these in more detail.
The leftmost side of the picture indicates that the analysis starts with an observed, incom-
plete data set Yobs. In general, the problem is that we cannot estimate Q from Yobs without
making unrealistic assumptions about the unobserved data. Multiple imputation is a general
framework that several imputed versions of the data by replacing the missing values by plau-

<!-- p.5 -->
Journal of Statistical Software
5
incomplete data
imputed data
analysis results
pooled results
data frame
mids
mira
mipo
mice()
with()
pool()
Figure 1: Main steps used in multiple imputation.
sible data values. These plausible values are drawn from a distribution speciﬁcally modeled
for each missing entry. In mice this task is being done by the function mice(). Figure 1
portrays m = 3 imputed data sets Y (1), . . . , Y (3). The three imputed sets are identical for the
non-missing data entries, but diﬀer in the imputed values. The magnitude of these diﬀerence
reﬂects our uncertainty about what value to impute. The package has a special class for
storing the imputed data: a multiply imputed dataset of class mids.
The second step is to estimate Q on each imputed data set, typically by the method we
would have used if the data had been complete. This is easy since all data are now com-
plete. The model applied to Y (1), . . . , Y (m) is the generally identical. mice 2.9 contains a
function with.mids() that perform this analysis. This function supersedes the lm.mids()
and glm.mids(). The estimates ˆQ(1), . . . , ˆQ(m) will diﬀer from each other because their input
data diﬀer. It is important to realize that these diﬀerences are caused because of our uncer-
tainty about what value to impute. In mice the analysis results are collectively stored as a
multiply imputed repeated analysis within an R object of class mira.
The last step is to pool the m estimates ˆQ(1), . . . , ˆQ(m) into one estimate ¯Q and estimate its
variance. For quantities Q that are approximately normally distributed, we can calculate the
mean over ˆQ(1), . . . , ˆQ(m) and sum the within- and between-imputation variance according
to the method outlined in Rubin (1987, pp. 76–77). The function pool() contains methods
for pooling quantities by Rubin’s rules. The results of the function is stored as a multiple
imputed pooled outcomes object of class mipo.
2.3. MICE algorithm
The imputation model should
 Account for the process that created the missing data.
 Preserve the relations in the data.
 Preserve the uncertainty about these relations.
The hope is that adherence to these principles will yield imputations that are statistically

<!-- p.6 -->
6
mice: Multivariate Imputation by Chained Equations in R
correct as in Rubin (1987, Chapter 4) for a wide range in Q. Typical problems that may
surface while imputing multivariate missing data are
 For a given Yj, predictors Y−j used in the imputation model may themselves be incom-
plete.
 Circular dependence can occur, where Y1 depends on Y2 and Y2 depends on Y1 because
in general Y1 and Y2 are correlated, even given other variables.
 Especially with large p and small n, collinearity and empty cells may occur.
 Rows or columns can be ordered, e.g., as with longitudinal data.
 Variables can be of diﬀerent types (e.g., binary, unordered, ordered, continuous), thereby
making the application of theoretically convenient models, such as the multivariate
normal, theoretically inappropriate.
 The relation between Yj and Y−j could be complex, e.g., nonlinear, or subject to cen-
soring processes.
 Imputation can create impossible combinations (e.g., pregnant fathers), or destroy de-
terministic relations in the data (e.g., sum scores).
 Imputations can be nonsensical (e.g., body temperature of the dead).
 Models for Q that will be applied to the imputed data may not (yet) be known.
This list is by no means exhaustive, and other complexities may appear for particular data.
In order to address the issues posed by the real-life complexities of the data, it is convenient
to specify the imputation model separately for each column in the data. This has led by to
the development of the technique of chained equations. Speciﬁcation occurs on at a level that
is well understood by the user, i.e., at the variable level. Moreover, techniques for creating
univariate imputations have been well developed.
Let the hypothetically complete data Y be a partially observed random sample from the p-
variate multivariate distribution P(Y |θ). We assume that the multivariate distribution of Y
is completely speciﬁed by θ, a vector of unknown parameters. The problem is how to get the
multivariate distribution of θ, either explicitly or implicitly. The MICE algorithm obtains the
posterior distribution of θ by sampling iteratively from conditional distributions of the form
P(Y1|Y−1, θ1)
...
P(Yp|Y−p, θp).
The parameters θ1, . . . , θp are speciﬁc to the respective conditional densities and are not
necessarily the product of a factorization of the ‘true’ joint distribution P(Y |θ). Starting from
a simple draw from observed marginal distributions, the tth iteration of chained equations is
a Gibbs sampler that successively draws
θ∗(t)
1
∼
P(θ1|Y obs
1
, Y (t−1)
2
, . . . , Y (t−1)
p
)

<!-- p.7 -->
Journal of Statistical Software
7
Y ∗(t)
1
∼
P(Y1|Y obs
1
, Y (t−1)
2
, . . . , Y (t−1)
p
, θ∗(t)
1
)
...
θ∗(t)
p
∼
P(θp|Y obs
p
, Y (t)
1 , . . . , Y (t)
p−1)
Y ∗(t)
p
∼
P(Yp|Y obs
p
, Y (t)
1 , . . . , Y (t)
p , θ∗(t)
p
)
where Y (t)
j
= (Y obs
j
, Y ∗(t)
j
) is the jth imputed variable at iteration t. Observe that previous
imputations Y ∗(t−1)
j
only enter Y ∗(t)
j
through its relation with other variables, and not directly.
Convergence can therefore be quite fast, unlike many other MCMC methods. It is important
to monitor convergence, but in our experience the number of iterations can often be a small
number, say 10–20. The name chained equations refers to the fact that the MICE algorithm
can be easily implemented as a concatenation of univariate procedures to ﬁll out the missing
data.
The mice() function executes m streams in parallel, each of which generates one
imputed data set.
The MICE algorithm possesses a touch of magic. The method has been found to work well
in a variety of simulation studies (Brand 1999; Horton and Lipsitz 2001; Moons et al. 2006;
van Buuren et al. 2006b; Horton and Kleinman 2007; Yu et al. 2007; Schunk 2008; Drechsler
and Rassler 2008; Giorgi et al. 2008). Note that it is possible to specify models for which
no known joint distribution exits. Two linear regressions specify a joint multivariate normal
given speciﬁc regularity condition (Arnold and Press 1989). However, the joint distribution
of one linear and, say, one proportional odds regression model is unknown, yet very easy to
specify with the MICE framework. The conditionally speciﬁed model may be incompatible
in the sense that the joint distribution cannot exist. It is not yet clear what the consequences
of incompatibility are on the quality of the imputations. The little simulation work that is
available suggests that the problem is probably not serious in practice (van Buuren et al.
2006b; Drechsler and Rassler 2008). Compatible multivariate imputation models (Schafer
1997) have been found to work in a large variety of cases, but may lack ﬂexibility to ad-
dress speciﬁc features of the data. Gelman and Raghunathan (2001) remark that “separate
regressions often make more sense than joint models”. In order to bypass the limitations
of joint models, Gelman (2004, pp. 541) concludes: “Thus we are suggesting the use of a
new class of models—inconsistent conditional distributions—that were initially motivated by
computational and analytical convenience.” As a safeguard to evade potential problems by
incompatibility, we suggest that the order in which variable are imputed should be sensible.
This ordering can be speciﬁed in mice (cf. Section 3.6). Existence and uniqueness theorems
for conditionally speciﬁed models have been derived (Arnold and Press 1989; Arnold et al.
1999; Ip and Wang 2009). More work along these lines would be useful in order to identify
the boundaries at which the MICE algorithm breaks down. Barring this, the method seems
to work well in many examples, is of great importance in practice, and is easily applied.
2.4. Simple example
The section presents a simple example incorporating all three steps.
After installing the
R package mice from the Comprehensive R Archive Network (CRAN), load the package.
R> library("mice")
This paper uses the features of mice 2.9. The data frame nhanes contains data from Schafer

<!-- p.8 -->
8
mice: Multivariate Imputation by Chained Equations in R
(1997, p. 237). The data contains four variables: age (age group), bmi (body mass index),
hyp (hypertension status) and chl (cholesterol level). The data are stored as a data frame.
Missing values are represented as NA.
R> nhanes
age
bmi hyp chl
1
1
NA
NA
NA
2
2 22.7
1 187
3
1
NA
1 187
4
3
NA
NA
NA
5
1 20.4
1 113
...
Inspecting the missing data
The number of the missing values can be counted and visualized as follows:
R> md.pattern(nhanes)
age hyp bmi chl
13
1
1
1
1
0
1
1
1
0
1
1
3
1
1
1
0
1
1
1
0
0
1
2
7
1
0
0
0
3
0
8
9
10 27
There are 13 (out of 25) rows that are complete. There is one row for which only bmi is
missing, and there are seven rows for which only age is known. The total number of missing
values is equal to (7 × 3) + (1 × 2) + (3 × 1) + (1 × 1) = 27. Most missing values (10) occur
in chl.
Another way to study the pattern involves calculating the number of observations per patterns
for all pairs of variables. A pair of variables can have exactly four missingness patterns: both
variables are observed (pattern rr), the ﬁrst variable is observed and the second variable is
missing (pattern rm), the ﬁrst variable is missing and the second variable is observed (pattern
mr), and both are missing (pattern mm). We can use the md.pairs() function to calculate the
frequency in each pattern for all variable pairs as
R> p <- md.pairs(nhanes)
R> p
$rr
age bmi hyp chl
age
25
16
17
15
bmi
16
16
16
13

<!-- p.9 -->
Journal of Statistical Software
9
hyp
17
16
17
14
chl
15
13
14
15
$rm
age bmi hyp chl
age
0
9
8
10
bmi
0
0
0
3
hyp
0
1
0
3
chl
0
2
1
0
$mr
age bmi hyp chl
age
0
0
0
0
bmi
9
0
1
2
hyp
8
0
0
1
chl
10
3
3
0
$mm
age bmi hyp chl
age
0
0
0
0
bmi
0
9
8
7
hyp
0
8
8
7
chl
0
7
7
10
Thus, for pair (bmi,chl) there are 13 completely observed pairs, 3 pairs for which bmi is
observed but hyp not, 2 pairs for which bmi is missing but with hyp observed, and 7 pairs
with both missing bmi and hyp. Note that these numbers add up to the total sample size.
The R package VIM (Templ et al. 2011) contains functions for plotting incomplete data. The
margin plot of the pair (bmi,chl) can be plotted by
R> library("VIM")
R> marginplot(nhanes[, c("chl", "bmi")], col = mdc(1:2), cex = 1.2,
+
cex.lab = 1.2, cex.numbers = 1.3, pch = 19)
Figure 2 displays the result. The data area holds 13 blue points for which both bmi and chl
were observed. The plot in Figure
2 requires a graphic device that supports transparent
colors, e.g., pdf(). To create the plot in other devices, change the col = mdc(1:2) argument
to col = mdc(1:2, trans = FALSE). The three red dots in the left margin correspond to
the records for which bmi is observed and chl is missing. The points are drawn at the known
values of bmi at 24.9, 25.5 and 29.6. Likewise, the bottom margin contain two red points with
observed chl and missing bmi. The red dot at the intersection of the bottom and left margin
indicates that there are records for which both bmi and chl are missing. The three numbers
at the lower left corner indicate the number of incomplete records for various combinations.
There are 9 records in which bmi is missing, 10 records in which chl is missing, and 7 records
in which both are missing. Furthermore, the left margin contain two box plots, a blue and
a red one. The blue box plot in the left margin summarizes the marginal distribution of bmi
of the 13 blue points. The red box plot summarizes the distribution of the three bmi values

<!-- p.10 -->
10
mice: Multivariate Imputation by Chained Equations in R
G G
G
G
9
7
150
200
250
20
25
30
35
chl
bmi
Figure 2: Margin plot of bmi versus chl as drawn by the marginplot() function in the VIM
package. Observed data in blue, missing data in red.
with missing chl. Under MCAR, these distribution are expected to be identical. Likewise,
the two colored box plots in the bottom margin summarize the respective distributions for
chl.
Creating imputations
Creating imputations can be done with a call to mice() as follows:
R> imp <- mice(nhanes, seed = 23109)
iter imp variable
1
1
bmi
hyp
chl
1
2
bmi
hyp
chl
1
3
bmi
hyp
chl
1
4
bmi
hyp
chl
1
5
bmi
hyp
chl
2
1
bmi
hyp
chl
2
2
bmi
hyp
chl
...
where the multiply imputed data set is stored in the object imp of class mids. Inspect what
the result looks like
R> print(imp)

<!-- p.11 -->
Journal of Statistical Software
11
Multiply imputed data set
Call:
mice(data = nhanes, seed = 23109)
Number of multiple imputations:
5
Missing cells per column:
age bmi hyp chl
0
9
8
10
Imputation methods:
age
bmi
hyp
chl
"" "pmm" "pmm" "pmm"
VisitSequence:
bmi hyp chl
2
3
4
PredictorMatrix:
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
Random generator seed value:
23109
Imputations are generated according to the default method, which is, for numerical data, pre-
dictive mean matching (pmm). The entries imp$VisitSequence and imp$PredictorMatrix
are algorithmic options that will be discusses later. The default number of multiple imputa-
tions is equal to m = 5.
Diagnostic checking
An important step in multiple imputation is to assess whether imputations are plausible.
Imputations should be values that could have been obtained had they not been missing.
Imputations should be close to the data. Data values that are clearly impossible (e.g., negative
counts, pregnant fathers) should not occur in the imputed data. Imputations should respect
relations between variables, and reﬂect the appropriate amount of uncertainty about their
‘true’ values. Diagnostic checks on the imputed data provide a way to check the plausibility
of the imputations. The imputations for bmi are stored as
R> imp$imp$bmi
1
2
3
4
5
1
29.6 27.2 29.6 27.5 29.6
3
29.6 26.3 29.6 30.1 28.7
4
20.4 29.6 27.2 24.9 21.7
6
21.7 25.5 27.4 21.7 21.7
10 20.4 22.0 28.7 29.6 22.5
11 22.0 35.3 35.3 30.1 29.6
12 20.4 28.7 27.2 27.5 25.5
16 22.0 35.3 30.1 29.6 28.7
21 27.5 33.2 22.0 35.3 22.0

<!-- p.12 -->
12
mice: Multivariate Imputation by Chained Equations in R
Each row corresponds to a missing entry in bmi. The columns contain the multiple impu-
tations.
The completed data set combines the observed and imputed values.
The (ﬁrst)
completed data set can be obtained as
R> complete(imp)
age
bmi hyp chl
1
1 29.6
1 238
2
2 22.7
1 187
3
1 29.6
1 187
4
3 20.4
1 186
5
1 20.4
1 113
...
The complete() function extracts the ﬁve imputed data sets from the imp object as a long
(row-stacked) matrix with 125 records. The missing entries in nhanes have now been ﬁlled by
the values from the ﬁrst (of ﬁve) imputation. The second completed data set can be obtained
by complete(imp, 2). For the observed data, it is identical to the ﬁrst completed data set,
but it may diﬀer in the imputed data.
It is often useful to inspect the distributions of original and the imputed data. One way of
doing this is to use the function stripplot() in mice 2.9, an adapted version of the same
function in the package lattice (Sarkar 2008). The stripplot in Figure 3 is created as
R> stripplot(imp, pch = 20, cex = 1.2)
The ﬁgure shows the distributions of the four variables as individual points. Blue points are
observed, the red points are imputed. The panel for age contains blue points only because
age is complete. Furthermore, note that the red points follow the blue points reasonably well,
including the gaps in the distribution, e.g., for chl.
The scatterplot of chl and bmi for each imputed data set in Figure 4 is created by
R> xyplot(imp, bmi ~ chl | .imp, pch = 20, cex = 1.4)
The ﬁgure redraws ﬁgure 2, but now for the observed and imputed data. Imputations are
plotted in red. The blue points are the same across diﬀerent panels, but the red point vary.
The red points have more or less the same shape as blue data, which indicates that they could
have been plausible measurements if they had not been missing. The diﬀerences between the
red points represents our uncertainty about the true (but unknown) values.
Under MCAR, univariate distributions of the observed and imputed data are expected to
be identical.
Under MAR, they can be diﬀerent, both in location and spread, but their
multivariate distribution is assumed to be identical. There are many other ways to look at
the completed data, but we defer of a discussion of those to Section 4.5.
Analysis of imputed data
Suppose that the complete-data analysis of interest is a linear regression of chl on age and
bmi. For this purpose, we can use the function with.mids(), a wrapper function that applies
the complete data model to each of the imputed data sets:

<!-- p.13 -->
Journal of Statistical Software
13
Imputation number
1.0
1.5
2.0
2.5
3.0
0
1
2
3
4
5
age
20
25
30
35
0
1
2
3
4
5
bmi
1.0
1.2
1.4
1.6
1.8
2.0
0
1
2
3
4
5
hyp
150
200
250
0
1
2
3
4
5
chl
Figure 3: Stripplot of four variables in the original data and in the ﬁve imputed data sets.
Points are slightly jittered. Observed data in blue, imputed data in red.
R> fit <- with(imp, lm(chl ~ age + bmi))
The fit object has class mira and contains the results of ﬁve complete-data analyses. These
can be pooled as follows:
R> print(pool(fit))
Call: pool(object = fit)
Pooled coefficients:
(Intercept)
age
bmi
-34.158914
34.330666
6.212025
Fraction of information about the coefficients missing due to nonresponse:
(Intercept)
age
bmi
0.5747265
0.7501284
0.4795427
More detailed output can be obtained, as usual, with the summary() function, i.e.,
R> round(summary(pool(fit)), 2)

<!-- p.14 -->
14
mice: Multivariate Imputation by Chained Equations in R
chl
bmi
20
25
30
35
0
150
200
250
1
2
150
200
250
3
4
150
200
250
20
25
30
35
5
Figure 4: Scatterplot of cholesterol (chl) and body mass index (bmi) in the original data
(panel 0), and ﬁve imputed data sets. Observed data in blue, imputed data in red.
est
se
t
df Pr(>|t|)
lo 95
hi 95 nmis
fmi
(Intercept) -34.16 76.07 -0.45 6.81
0.67 -215.05 146.73
NA 0.57
age
34.33 14.86
2.31 4.04
0.08
-6.76
75.42
0 0.75
bmi
6.21
2.21
2.81 8.80
0.02
1.20
11.23
9 0.48
lambda
(Intercept)
0.47
age
0.65
bmi
0.37
After multiple imputation, we ﬁnd a signiﬁcant eﬀect bmi. The column fmi contains the
fraction of missing information as deﬁned in Rubin (1987), and the column lambda is the
proportion of the total variance that is attributable to the missing data (λ = (B + B/m)/T).
The pooled results are subject to simulation error and therefore depend on the seed argument
of the mice() function. In order to minimize simulation error, we can use a higher number
of imputations, for example m=50. It is easy to do this as
R> imp50 <- mice(nhanes, m = 50, seed = 23109)
R> fit <- with(imp50, lm(chl ~ age + bmi))
R> round(summary(pool(fit)), 2)
est
se
t
df Pr(>|t|)
lo 95
hi 95 nmis
(Intercept) -35.53 63.61 -0.56 14.46
0.58 -171.55 100.49
NA
age
35.90 10.48
3.42 12.76
0.00
13.21
58.58
0
bmi
6.15
1.97
3.13 15.13
0.01
1.96
10.35
9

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
