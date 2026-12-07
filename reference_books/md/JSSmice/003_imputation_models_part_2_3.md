# Imputation Models (part 2/3)

Source: van Buuren & Groothuis-Oudshoorn (2011) mice: Multivariate Imputation by Chained Equations in R, Journal of Statistical Software 45(3). PDF pages 25-34. Cite as [JSSmice/003_imputation_models_part_2_3.md p.N].

<!-- p.25 -->
Journal of Statistical Software
25
Any interactions of interest need to be appended to the data before using quickpred(). For
large data, the user can experiment with the mincor, minpuc, include and exclude argu-
ments to trim the imputation problem to a reasonable size. The application of quickpred()
can substantially cut down the time needed to specify the imputation model for data with
many variables.
3.4. Passive imputation
There is often a need for transformed, combined or recoded versions of the data.
In the
case of incomplete data, one could impute the original, and transform the completed original
afterwards, or transform the incomplete original and impute the transformed version.
If,
however, both the original and the transform are needed within the imputation algorithm,
neither of these approaches work because one cannot be sure that the transformation holds
between the imputed values of the original and transformed versions.
mice implements a special mechanism, called passive imputation, to deal with such situ-
ations.
Passive imputation maintains the consistency among diﬀerent transformations of
the same data.
The method can be used to ensure that the transform always depends
on the most recently generated imputations in the original untransformed data.
Passive
imputation is invoked by specifying a ~ (tilde) as the ﬁrst character of the imputation
method.
The entire string, including the ~ is interpreted as the formula argument in a
call to model.frame(formula, data[!r[,j],]). This provides a simple method for spec-
ifying a large variety of dependencies among the variables, such as transformed variables,
recodes, interactions, sum scores, and so on, that may themselves be needed in other parts of
the algorithm.
Preserving a transformation
As an example, suppose that previous research suggested that bmi is better imputed from
log(chl) than from chl.
We may thus want to add an extra column to the data with
log(chl), and impute bmi from log(chl). Any missing values in chl will also be present
in log(chl). The problem is to keep imputations in chl and log(chl) consistent with each
other, i.e., the imputations should respect their relationship. The following code will take
care of this:
R> nhanes2.ext <- cbind(nhanes2, lchl = log(nhanes2$chl))
R> ini <- mice(nhanes2.ext, max = 0, print = FALSE)
R> meth <- ini$meth
R> meth["lchl"] <- "~log(chl)"
R> pred <- ini$pred
R> pred[c("hyp", "chl"), "lchl"] <- 0
R> pred["bmi", "chl"] <- 0
R> pred
age bmi hyp chl lchl
age
0
0
0
0
0
bmi
1
0
1
0
1
hyp
1
1
0
1
0

<!-- p.26 -->
26
mice: Multivariate Imputation by Chained Equations in R
chl
1
1
1
0
0
lchl
1
1
1
1
0
R> imp <- mice(nhanes2.ext, meth = meth, pred = pred, seed = 38788,
+
print = FALSE)
R> head(complete(imp))
age
bmi hyp chl
lchl
1 20-39 35.3
no 218 5.384495
2 40-59 22.7
no 187 5.231109
3 20-39 30.1
no 187 5.231109
4 60-99 22.5 yes 218 5.384495
5 20-39 20.4
no 113 4.727388
6 60-99 22.7
no 184 5.214936
We deﬁned the predictor matrix such that either chl or log(chl) is a predictor, but not both
at the same time, primarily to avoid collinearity. Moreover, we do not want to predict chl
from lchl. Doing so would immobilize the MICE algorithm at the starting imputation. It
is thus important to set the entry pred["chl", "lchl"] equal to zero to avoid this. After
running mice() we ﬁnd imputations for both chl and lchl that respect the relation.
Note: A slightly easier way to create nhanes2.ext is to specify
R> nhanes2.ext <- cbind(nhanes2, lchl = NA)
followed by the same commands. This has the advantage that the transform needs to be
speciﬁed only once. Since all values in lchl are now treated as missing, the size of imp will
generally become (much) larger however. The ﬁrst method is generally more eﬃcient, but the
second is easier.
Index of two variables
The idea can be extended to two or more columns. This is useful to create derived variables
that should remain synchronized. As an example, we consider imputation of body mass index
(bmi), which is deﬁned as weight divided by height*height. It is impossible to calculate bmi
if either weight or height is missing. Consider the data boys in mice.
R> md.pattern(boys[, c("hgt", "wgt", "bmi")])
wgt hgt bmi
727
1
1
1
0
17
1
0
0
2
1
0
1
0
2
3
0
0
0
3
4
20
21 45
Data on weight and height are missing for 4 and 20 cases, respectively, resulting in 21 cases
for which bmi could not be calculated. Using passive imputation, we can impute bmi from
height and weight by means of the I() operator.

<!-- p.27 -->
Journal of Statistical Software
27
R> ini <- mice(boys, max = 0, print = FALSE)
R> meth <- ini$meth
R> meth["bmi"] <- "~I(wgt/(hgt/100)^2)"
R> pred <- ini$pred
R> pred[c("wgt", "hgt", "hc", "reg"), "bmi"] <- 0
R> pred[c("gen", "phb", "tv"), c("hgt", "wgt", "hc")] <- 0
R> pred
age hgt wgt bmi hc gen phb tv reg
age
0
0
0
0
0
0
0
0
0
hgt
1
0
1
0
1
1
1
1
1
wgt
1
1
0
0
1
1
1
1
1
bmi
1
1
1
0
1
1
1
1
1
hc
1
1
1
0
0
1
1
1
1
gen
1
0
0
1
0
0
1
1
1
phb
1
0
0
1
0
1
0
1
1
tv
1
0
0
1
0
1
1
0
1
reg
1
1
1
0
1
1
1
1
0
The predictor matrix prevents that hgt or wgt are imputed from bmi, and takes care that
there are no cases where hgt, wgt and bmi are simultaneous predictors. Passive imputation
overrules the selection of variables speciﬁed in the predictorMatrix argument. Thus, in
the above case, we might have well set pred["bmi",] <- 0 and obtain identical results.
Imputations can now be created by
R> imp.idx <- mice(boys, pred = pred, meth = meth, maxit = 20,
+
seed = 9212, print = FALSE)
R> head(complete(imp.idx)[is.na(boys$bmi), ], 3)
age
hgt
wgt
bmi
hc gen phb tv
reg
103
0.087 60.0
4.54 12.61111 39.0
G1
P1
3
west
366
0.177 57.5
4.20 12.70321 40.4
G1
P1
1
west
1617 1.481 85.5 12.04 16.47002 47.5
G1
P1
1 north
Observe than the imputed values for bmi are consistent with (imputed) values of hgt and wgt.
Note: The values of bmi in the original data have been rounded to two decimals. If desired,
one can get that also in the imputed values by setting
R> meth["bmi"] <- "~round(wgt/(hgt/100)^2,dig=2)"
Sum scores
The sum score is undeﬁned if one of the variables to be added is missing.
We can use
sum scores of imputed variables within the MICE algorithm to economize on the number
of predictors. For example, suppose we create a summary maturation score of the pubertal
measurements gen, phb and tv, and use that score to impute the other variables instead of
the three original pubertal measurements. We can achieve that by

<!-- p.28 -->
28
mice: Multivariate Imputation by Chained Equations in R
R> ini <- mice(cbind(boys, mat = NA), max = 0, print = FALSE)
R> meth <- ini$meth
R> meth["mat"] <- "~I(as.integer(gen) + as.integer(phb) +\n
+
+ as.integer(cut(tv,breaks=c(0,3,6,10,15,20,25))))"
R> meth["bmi"] <- "~I(wgt/(hgt/100)^2)"
R> pred <- ini$pred
R> pred[c("bmi", "gen", "phb", "tv"), "mat"] <- 0
R> pred[c("hgt", "wgt", "hc", "reg"), "mat"] <- 1
R> pred[c("hgt", "wgt", "hc", "reg"), c("gen", "phb", "tv")] <- 0
R> pred[c("wgt", "hgt", "hc", "reg"), "bmi"] <- 0
R> pred[c("gen", "phb", "tv"), c("hgt", "wgt", "hc")] <- 0
R> pred
age hgt wgt bmi hc gen phb tv reg mat
age
0
0
0
0
0
0
0
0
0
0
hgt
1
0
1
0
1
0
0
0
1
1
wgt
1
1
0
0
1
0
0
0
1
1
bmi
1
1
1
0
1
1
1
1
1
0
hc
1
1
1
0
0
0
0
0
1
1
gen
1
0
0
1
0
0
1
1
1
0
phb
1
0
0
1
0
1
0
1
1
0
tv
1
0
0
1
0
1
1
0
1
0
reg
1
1
1
0
1
0
0
0
0
1
mat
0
0
0
0
0
0
0
0
0
0
The maturation score mat is composed of the sum of gen, phb and tv. Since the ﬁrst two are
factors, we need the as.integer() function to get the internal numerical codes. Furthermore,
we recoded tv into 6 ordered categories by calling the cut() function, and use the category
number to calculate the sum score. The predictor matrix is set up so that either the set of
(gen,phb,tv) or mat are predictors, but never at the same time. The number of predictors
for say, hgt, has now dropped from 8 to 5, but imputation still incorporates the main relations
of interest. Imputations can now be generated and plotted by
R> imp.sum <- mice(cbind(boys, mat = NA), pred = pred, meth = meth,
+
maxit = 20, seed = 10948, print = FALSE)
R> xyplot(imp.sum, mat ~ age | .imp, na = gen | phb | tv,
+
subset = .imp == 1, ylab = "Maturation score", xlab = "Age (years)")
Figure 5 plots the derived maturation scores against age. Since no measurements were made
before the age of 8 years, all scores on the left side are sums of three imputed values for
gen, phb and tv. Note that imputation relies on extreme extrapolation outside the range of
the data. Though quite a few anomalies are present (many babies score a ‘4’ or higher), the
overall pattern is as expected. Section 3.5 discusses ways to improve the imputations.
Interaction terms
In some cases scientiﬁc interest focusses on interactions terms. For example, in experimental
studies we may be interested in assessing whether the rate of change diﬀers between two

<!-- p.29 -->
Journal of Statistical Software
29
Age (years)
Maturation score
5
10
15
0
5
10
15
20
1
Figure 5: Observed (blue) and (partially) imputed (red) maturation scores plotted against
age.
treatment groups. In such cases, the primary goal is to get an unbiased estimate of the time
by group interaction. In general imputations should be conditional upon the interactions
of interest.
However, interaction terms will be incomplete if the variables that make up
the interaction are incomplete.
It is straightforward to solve this problem using passive
imputation.
Interactions between two continuous variables are often deﬁned by subtracting the mean and
taking the product. In mice 2.9 we may say
R> nhanes2.ext <- cbind(nhanes2, bmi.chl = NA)
R> ini <- mice(nhanes2.ext, max = 0, print = FALSE)
R> meth <- ini$meth
R> meth["bmi.chl"] <- "~I((bmi-25)*(chl-200))"
R> pred <- ini$pred
R> pred[c("bmi", "chl"), "bmi.chl"] <- 0
R> imp <- mice(nhanes2.ext, meth = meth, pred = pred, seed = 51600,
+
print = FALSE)
Imputations created in this way preserve the interaction of bmi with chl. This would be
useful if the complete-data model is to predict, for example, hyp from bmi and chl and their
interaction.
Interactions involving categorical variables need a representation using dummy variables. The

<!-- p.30 -->
30
mice: Multivariate Imputation by Chained Equations in R
mice() function internally creates dummy variables for any factor that are being used as a
predictor. The data and names of these dummy variables can be accessed from imp$pad$data.
In the above example, we ﬁnd
R> head(ini$pad$data, 3)
age
bmi
hyp chl bmi.chl age.1 age.2 hyp.1
1 20-39
NA <NA>
NA
NA
0
0
NA
2 40-59 22.7
no 187
NA
1
0
0
3 20-39
NA
no 187
NA
0
0
0
The factors age and hyp are internally represented by dummy variables age.1, age.2 and
hyp.1. The interaction between age and bmi can be added as
R> nhanes2.ext <- cbind(nhanes2, age.1.bmi = NA, age.2.bmi = NA)
R> ini <- mice(nhanes2.ext, max = 0, print = FALSE)
R> meth <- ini$meth
R> meth["age.1.bmi"] <- "~I(age.1*(bmi-25))"
R> meth["age.2.bmi"] <- "~I(age.2*(bmi-25))"
R> pred <- ini$pred
R> pred[c("age", "bmi"), c("age.1.bmi", "age.2.bmi")] <- 0
R> imp <- mice(nhanes2.ext, meth = meth, pred = pred, maxit = 10)
Imputation of hyp and chl will now respect the interaction between age and bmi.
Squeeze
Imputed values that are implausible or impossible should not be accepted.
For example,
mice.impute.norm() can generate values outside the data range. Positive-valued variables
could occasionally receive negative values. For example, the following code produces a crash:
R> nhanes2.ext <- cbind(nhanes2, lchl = NA)
R> ini <- mice(nhanes2.ext, max = 0, pri = FALSE)
R> meth <- ini$meth
R> meth[c("lchl", "chl")] <- c("~log(chl)", "norm")
R> pred <- ini$pred
R> pred[c("hyp", "chl"), "lchl"] <- 0
R> pred["bmi", "chl"] <- 0
R> imp <- mice(nhanes2.ext, meth = meth, pred = pred, seed = 1,
+
maxit = 100)
...
27
3
bmi
hyp
chl
lchl
27
4
bmi
hyp
chl
lchl
Error in `[<-.data.frame`(`*tmp*`, , i, value = list
(`log(chl)` = c(4.09912613113127,
:
replacement element 1 has 24 rows, need 25
In addition: Warning message:
In log(chl) : NaNs produced

<!-- p.31 -->
Journal of Statistical Software
31
The problem here is that one of the imputed values in chl is negative. Negative values can
occur when imputing under the normal model, but leads here to a fatal error. One way to
prevent this error is to squeeze the imputations into an allowable range. The squeeze()
function in mice 2.9 recodes any outlying values in the tail of the distribution to the nearest
allowed value. Using
R> meth["lchl"] <- "~log(squeeze(chl, bounds=c(100,300)))"
R> imp <- mice(nhanes2.ext, meth = meth, pred = pred, seed = 1, maxit = 100)
will squeeze all imputed values into the range 100–300 before taking the log. This trick will
solve the problem, but does not store any squeezed values in chl, so lchl and chl become
inconsistent. Depending on the situation, this may or may not be a problem. One way to
ensure consistency is to create an intermediate variable schl by passive imputation. Thus,
schl contains the squeezed values, and takes over the role of chl within the algorithm. We
will see an alternative in Section 3.5.
Cautious remarks
There are some speciﬁc points that need attention when using passive imputation through
the ~ mechanism. Deterministic relations between columns remain only synchronized if the
passively imputed variable is updated immediately after any of its predictors are imputed. So
in the last example variables age.1.bmi and age.2.bmi should be updated each time after age
or bmi is imputed in order to stay synchronized. This can be done by changing the sequence
in which the algorithm visits the columns.
The mice() function does not automatically
change the visiting sequence if passive variables are added. Section 3.6 provides techniques
for setting the visiting sequence. Whether synchronization is really worthwhile will depend
on the speciﬁc data at hand, but it is a healthy general strategy to pursue.
The ~ mechanism may easily lead to highly correlated variables or linear dependencies among
predictors. Sometimes we want this behavior on purpose, for example if we want to impute
using both X and X2. However, linear dependencies among predictors will produce a fatal
error during imputation. In this section, our strategy has been to avoid this by requiring that
either the original or the passive variable can be a predictor. This strategy may not always
be desired or feasible however.
Another point is that passive imputation may easily lock up the algorithm when it is not done
properly. Suppose that we make a copy bmi2 of bmi by passive imputation, and subsequently
use bmi2 to impute missing data in bmi. Re-imputing bmi from bmi2 will ﬁx the imputations
to the starting imputations. This situation is easy to diagnose and correct (cf. Section 4.3).
The mice algorithm internally uses passive imputation to create dummy variables of factors.
These dummy variables are created automatically and discarded within the main algorithm,
and are always kept in sync with the original by passive imputation. The relevant data and
settings are stored within the list imp$pad. Normally, the user will not have to deal with this,
but in case of running problems it could be useful to be aware of this. Section 4 provides
more details.
3.5. Post-processing imputations
It can be useful to post-process imputations generated by univariate methods. For example,
we may require imputation to be bounded within a certain range, or we may wish to exclude

<!-- p.32 -->
32
mice: Multivariate Imputation by Chained Equations in R
implausible or impossible combinations. The mice() function has an argument post that
takes a vector of strings of R commands. These commands are parsed and evaluated just
after the univariate imputation function returns, and thus provide a way to post-process the
imputed values. For example, a way to ensure positive imputations for chl under normal
imputation (cf. Section 3.4 on the squeeze() function) is:
R> nhanes2.ext <- cbind(nhanes2, lchl = NA)
R> ini <- mice(nhanes2.ext, max = 0, print = FALSE)
R> meth <- ini$meth
R> meth[c("lchl", "chl")] <- c("~log(chl)", "norm")
R> pred <- ini$pred
R> pred[c("hyp", "chl"), "lchl"] <- 0
R> pred["bmi", "chl"] <- 0
R> post <- ini$post
R> post["chl"] <- "imp[[j]][,i] <- squeeze(imp[[j]][,i],c(100,300))"
R> imp <- mice(nhanes2.ext, meth = meth, pred = pred, post = post,
+
seed = 30031, maxit = 10, print = FALSE)
R> imp$imp$chl
1
2
3
4
5
1
141.9775 100.0000 215.5944 167.4770 132.2074
4
175.9424 197.7750 252.6138 270.0522 162.9603
10 203.5916 138.0413 190.6631 188.8077 160.8818
11 232.7851 100.0000 100.0000 171.7716 151.0727
12 210.0065 139.1416 199.3788 238.3034 128.7681
15 215.4298 160.8284 148.6562 197.7282 178.2769
16 172.3431 168.2527 161.2586 207.1777 140.7590
20 212.0838 226.3953 258.8964 213.4481 160.4901
21 203.1200 184.1227 123.5391 175.1849 126.5748
24 231.2208 255.7083 137.7759 260.2423 222.0734
The expression imp[[j]][,i] in the deﬁnition of post["chl"] refers to a vector that is used
to store the i-th imputation (i = 1, . . . , m) for the j-th column in p$data, a padded version
of the input data, here nhanes2.ext.
Expression(s) are evaluated within the sampler()
function. Any expressions that are valid within that context can be executed, but be careful
not the introduce any NA’s if the variable is to be used as a predictor for another variable. The
output shows that several imputed values have been constrained to lie within the speciﬁed
range.
Another example refers to Figure 5. Puberty can already start at the age of 3 years in clinical
populations of American girls (Herman-Giddens et al. 1997). For our data of healthy Dutch
boys we assume that puberty will not start before the age of 5 years. We thus want to restrict
any imputations of gen, phb and tv to the lowest possible category for children younger than
5 years. This can be achieved by using the post argument. The code below ﬁrst repeats the
setting of meth and pred from Section 3.4.
R> ini <- mice(cbind(boys, mat = NA), max = 0, print = FALSE)
R> meth <- ini$meth

<!-- p.33 -->
Journal of Statistical Software
33
R> meth["mat"] <- "~I(as.integer(gen) + as.integer(phb) +\n
+
+ as.integer(cut(tv,breaks=c(0,3,6,10,15,20,25))))"
R> meth["bmi"] <- "~I(wgt/(hgt/100)^2)"
R> pred <- ini$pred
R> pred[c("bmi", "gen", "phb", "tv"), "mat"] <- 0
R> pred[c("hgt", "wgt", "hc", "reg"), "mat"] <- 1
R> pred[c("hgt", "wgt", "hc", "reg"), c("gen", "phb", "tv")] <- 0
R> pred[c("wgt", "hgt", "hc", "reg"), "bmi"] <- 0
R> pred[c("gen", "phb", "tv"), c("hgt", "wgt", "hc")] <- 0
R> pred
age hgt wgt bmi hc gen phb tv reg mat
age
0
0
0
0
0
0
0
0
0
0
hgt
1
0
1
0
1
0
0
0
1
1
wgt
1
1
0
0
1
0
0
0
1
1
bmi
1
1
1
0
1
1
1
1
1
0
hc
1
1
1
0
0
0
0
0
1
1
gen
1
0
0
1
0
0
1
1
1
0
phb
1
0
0
1
0
1
0
1
1
0
tv
1
0
0
1
0
1
1
0
1
0
reg
1
1
1
0
1
0
0
0
0
1
mat
0
0
0
0
0
0
0
0
0
0
R> post <- ini$post
R> post["gen"] <- "imp[[j]][p$data$age[!r[,j]]<5,i] <- levels(boys$gen)[1]"
R> post["phb"] <- "imp[[j]][p$data$age[!r[,j]]<5,i] <- levels(boys$phb)[1]"
R> post["tv"] <- "imp[[j]][p$data$age[!r[,j]]<5,i] <- 1"
R> imp <- mice(cbind(boys, mat = NA), pred = pred, meth = meth, post = post,
+
maxit = 10, print = FALSE)
The expression p$data$age[!r[,j]]<5 will ﬁnd the ages of the children for whom the current
(j-th) variable was imputed. The maturation score mat now always takes it lowest value before
the age of 5 years (cf. Figure 6). Section 6.2 contains another application of post-processing.
You can write your own post-processing functions, and call these from within the MICE
algorithm.
3.6. Visiting scheme
The default MICE algorithm imputes incomplete columns in the data from left to right.
Theoretically, the visiting scheme is irrelevant as long as each column is visited often enough,
but some schemes are more eﬃcient than others. In particular, for monotonically missing data,
convergence is immediate if variables are ordered according to their number of missing cases.
Rather than reordering the data itself, it is more convenient to change the visiting scheme
of the algorithm by the visitSequence argument. In its basic form, the visitSequence
argument is a vector of integers in the range 1:ncol(data) of arbitrary length, specifying
the sequence of column numbers for one iteration of the algorithm. Any given column may
be visited more than once within the same iteration, which can be useful to ensure proper

<!-- p.34 -->
34
mice: Multivariate Imputation by Chained Equations in R
Age (years)
Maturation score
5
10
15
0
5
10
15
20
1
Figure 6: Observed (blue) and (partially) imputed (red) maturation scores plotted against
age, where the imputed values for gen, phb and tv are constrained before the age of 5 years.
synchronization among variables. It is mandatory that all columns with missing data that
are being used as predictors are visited, or else the function will stop with an error.
As an example, rerun the code of the Section 3.4, to obtain imputed data imp that allow for
the interaction bmi.chl. The visiting scheme is
R> imp$vis
bmi
hyp
chl bmi.chl
2
3
4
5
If visitSequence is not speciﬁed, the mice() function imputes the data from left to right. In
this case, bmi.chl is calculated after chl is imputed, so at point bmi.chl is synchronized with
both bmi and chl. Note however that bmi.chl is not synchronized with bmi when imputing
hyp, so bmi.chl is not representing the current interaction eﬀect. This could result in wrong
imputations. We can correct this by including an extra visit to bmi.chl after bmi has been
imputed:
R> vis <- imp$vis
R> vis <- append(vis, vis[4], 1)
R> vis
R> imp <- mice(nhanes2.ext, meth = meth, pred = pred, vis = vis)
