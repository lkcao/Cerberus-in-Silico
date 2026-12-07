# After MICE

Source: van Buuren & Groothuis-Oudshoorn (2011) mice: Multivariate Imputation by Chained Equations in R, Journal of Statistical Software 45(3). PDF pages 45-50. Cite as [JSSmice/006_after_mice.md p.N].

<!-- p.45 -->
Journal of Statistical Software
45
Residuals of regression of hc on propensity score
Density
−20
−10
0
10
Figure 14: Distributions of the residuals of the missing data model.
Figure 14 is created by
R> densityplot(~residuals(fit), group = hc.na, plot.points = FALSE,
+
ref = TRUE, scales = list(y = list(draw = FALSE)),
+
par.settings = simpleTheme(col.line = rep(mdc(1:2))),
+
xlab = "Residuals of regression of hc on propensity score", lwd = 2)
The ﬁgure displays the distributions of the residuals in the observed and imputed data. The
amount of overlap is large, lending credit to the notion that the spread of imputations is
appropriate.
More methods for diagnostic checking can be found in Section 2.4. Also consult methods for
checking multiply imputed values by Abayomi et al. (2008). These are also easily implemented
using standard tools.
5. After MICE
Imputations are stored in an object of class mids. The next step is to analyze the multiply
imputed data by the model of scientiﬁc interest. The function with.mids() takes imputed
data, ﬁts the model to each of the m imputed data sets, and returns an object of type mira.
Section 5.1 deals with this step. The result is m analysis instead of one, so the last task is
to combine these analyses into one ﬁnal ﬁnal result. The function pool() takes an object of
class mira and produces a combined result in an object of class mipo. Section 5.3 provides
the details.
5.1. Repeated data analysis
Performing the desired analysis repeatedly for each imputed copy of the data can be done
with the function with.mids. This function evaluates an expression in each multiply imputed
dataset and creates an object of class mira. We impute nhanes2 and apply a linear regression
on the imputed data to predict chl as follows:
R> imp <- mice(nhanes2, seed = 99210, print = FALSE)

<!-- p.46 -->
46
mice: Multivariate Imputation by Chained Equations in R
R> fit <- with(imp, lm(chl ~ age + bmi))
R> summary(pool(fit))
est
se
t
df
Pr(>|t|)
(Intercept) -19.671875 54.092442 -0.3636714 16.14412 0.720822014
age2
50.381076 17.928842
2.8100575 16.83937 0.012127888
age3
68.702368 19.868766
3.4578076 13.61617 0.003988504
bmi
6.777794
1.927845
3.5157357 14.26303 0.003340391
lo 95
hi 95 nmis
fmi
lambda
(Intercept) -134.25959
94.91584
NA 0.2070037 0.11449428
age2
12.52702
88.23513
NA 0.1840057 0.09252328
age3
25.97513 111.42961
NA 0.2889235 0.19162353
bmi
2.65012
10.90547
9 0.2677970 0.17185238
We can access the results of the third imputation by fit$ana[[3]].
The with.mids()
function is called by just with(). The function accepts a valid R expression as its second
argument, and applies it to each completed data set. For example, to calculate the contingency
table of overweight by age per imputation, we can use the following:
R> expr <- expression(ov <- cut(bmi, c(10, 25, 50)), table(age, ov))
R> fit <- with(imp, eval(expr))
The contingency tables corresponding to the imputed data sets 2 and 5 are obtained as:
R> fit$an[c(2, 5)]
[[1]]
ov
age
(10,25] (25,50]
20-39
4
8
40-59
2
5
60-99
2
4
[[2]]
ov
age
(10,25] (25,50]
20-39
3
9
40-59
3
4
60-99
2
4
The function with.mids() is completely general, and replaces lm.mids() and glm.mids().
For compatibility reasons, the latter two functions remain available.
5.2. Extracting imputed data
An alternative is to export the imputed data into a conventional rectangular form, followed
by the analysis of the imputed data. The complete() function extracts imputed data sets
from a mids object, and returns the completed data as a data frame. For example,

<!-- p.47 -->
Journal of Statistical Software
47
R> com <- complete(imp, 3)
extracts the third complete data set from the multiply imputed data in imp. Specifying
R> com <- complete(imp, "long")
produces a long matrix com where the m completed data matrices are vertically stacked and
padded with the imputation number in a column called .imp. This form is convenient for
making point estimates and for exporting multiply imputed data to other software. Other
options are broad and repeated, which produce complete data in formats that are convenient
for investigating between-imputation patterns. One could also optionally include the original
incomplete data.
An alternative way of creating the above contingency tables using complete() is:
R> com <- complete(imp, "long", include = TRUE)
R> by(cbind(age = com$age, ov = cut(com$bmi, c(10, 25, 50))),
+
com$.imp, table)
INDICES: 0
ov
age 1 2
1 2 5
2 2 3
3 2 2
----------------------------------------------------
INDICES: 1
ov
age 1 2
1 3 9
2 4 3
3 2 4
----------------------------------------------------
INDICES: 2
ov
age 1 2
1 4 8
2 2 5
3 2 4
...
The ﬁrst contingency table labeled INDICES: 0 corresponds to the original data, the table
labeled INDICES: 1 to the ﬁrst imputed data set, and so on.
5.3. Pooling
Rubin (1987) developed a set of rules for combining the separate estimates and standard
errors from each of the m imputed datasets into an overall estimate with standard error,

<!-- p.48 -->
48
mice: Multivariate Imputation by Chained Equations in R
conﬁdence intervals and p values. These rules are based on asymptotic theory on the normal
distribution, and are implemented in the functions pool() and pool.scalar().
mira objects
The function pool() take an object of class mira and creates an object of class mipo (multiple
imputed pooled outcomes). For example,
R> fit <- with(imp, lm(chl ~ age + bmi))
R> est <- pool(fit)
Call: pool(object = fit)
Pooled coefficients:
(Intercept)
age2
age3
bmi
-19.671875
50.381076
68.702368
6.777794
Fraction of information about the coefficients missing due to nonresponse:
(Intercept)
age2
age3
bmi
0.2070037
0.1840057
0.2889235
0.2677970
More detailed output can be obtained by summary(pool(fit)).
The function pool() works for any object having both coef() and vcov() methods. The
function tests for this, and aborts if it fails to ﬁnd an appropriate method. A list of methods
for which coef() and vcov() exists can be obtained by
R> methods(coef)
[1] coef.Arima*
coef.aov*
coef.default*
[4] coef.fitdistr*
coef.lda*
coef.listof*
[7] coef.loglm*
coef.multinom*
coef.nls*
[10] coef.nnet*
coef.powerTransform* coef.ridgelm*
Non-visible functions are asterisked
R> methods(vcov)
[1] vcov.Arima*
vcov.cch*
vcov.coxph*
[4] vcov.fitdistr*
vcov.glm*
vcov.glmrob*
[7] vcov.lm*
vcov.lmrob*
vcov.mlm*
[10] vcov.multinom*
vcov.negbin*
vcov.nls*
[13] vcov.polr*
vcov.powerTransform* vcov.rlm*
[16] vcov.survreg*
Non-visible functions are asterisked

<!-- p.49 -->
Journal of Statistical Software
49
In addition, the pool() function will also work for objects of class lme deﬁned in the package
nlme. It is possible to pool the ﬁxed coeﬃcients from a linear mixed model according to
Rubin’s rules. By default the number of degrees of freedom is calculated using the method of
Barnard and Rubin (1999).
Scalars
The function pool.scalar pools univariate estimates of m repeated complete data analysis
according to Rubin’s rules. The arguments of the function are two vectors containing the m
repeated complete data estimates and their corresponding m variances. The function returns
a list containing the pooled estimate, the between, within and total variance, the relative
increase in variance due to nonresponse, the degrees of freedom for the t reference distribution
and the fraction of missing information due to nonresponse. This function is useful when the
estimated parameters are not obtained through one of the regular R modeling functions.
Explained variance R2
For combining estimates of R2 and adjusted R2 one can use the function pool.r.squared.
The method is based on the familiar Fisher z transformation for correlations. Its properties
in the context of multiple imputation were studied by Harel (2009).
Model testing
The function pool.compare() compares two nested models ﬁtted on multiply imputed data.
The function implements the Wald test and the likelihood ratio test. The function can be used
to test whether one or more variables should be present in the complete-data model. Variable
selection in the context of multiple imputation is somewhat diﬀerent.
Several strategies
have been proposed that count the number of times that variable is in the model (Brand
1999; Heymans et al. 2007; Wood et al. 2008). The pool.compare() function provides an
alternative that takes the between-imputation variability into account.
The Wald test can be used when the completed-data estimates and their covariance matrices
are known (e.g., for estimates obtained with lm), and when the dimensionality of the estimates
is not too high. The pool.compare() function with the argument method = "Wald" pools
the p values for comparing the nested models using the method of Li et al. (1991).
R> imp <- mice(nhanes2, print = FALSE, m = 50, seed = 219)
R> fit0 <- with(data = imp, expr = lm(bmi ~ age + hyp))
R> fit1 <- with(data = imp, expr = lm(bmi ~ age + hyp + chl))
R> stat <- pool.compare(fit1, fit0, method = "Wald")
R> stat$p
[,1]
[1,] 0.005015501
Meng and Rubin (1992) provide a procedure for testing nested hypotheses by likelihood ratio
tests from multiple imputed data.
The likelihood function needs to be fully speciﬁed in
order to calculate the likelihood ratio statistics at the average over the imputations of the
parameter estimates under both the null and alternative hypotheses. The current version of

<!-- p.50 -->
50
mice: Multivariate Imputation by Chained Equations in R
pool.compare() implements the likelihood function for logistic regression, i.e., complete-data
models obtained with glm(family = "binomial"). The example below illustrates the use of
the method in the boys data. The question is whether the factor reg (region, with ﬁve levels)
should be included in the logistic regression model for onset of puberty.
R> imp <- mice(boys, print = FALSE, seed = 60019)
R> fit0 <- with(data = imp,
+
expr = glm(I(gen > levels(gen)[1]) ~ hgt + hc, family = binomial))
R> fit1 <- with(data = imp,
+
expr = glm(I(gen > levels(gen)[1]) ~ hgt + hc + reg, family = binomial))
R> stat <- pool.compare(fit1, fit0, method = "likelihood", data = imp)
R> stat$p
[1] 0.2022771
The diﬀerence as measured by the likelihood ratio statistic is not signiﬁcant. The number of
imputation is a bit low for this problem. Rerunning the imputations with m = 50 yields a
p value of 0.1293, so the contribution of reg is not statistically signiﬁcant.
6. Miscellaneous topics
6.1. Adding your own imputation functions
Some organizations have made considerable investments to develop procedures for imputing
key variables, like income or family size, whose values are subject to all kinds of subtle
constraints. Using one of the built-in imputation methods could be a waste of this investment,
and may fail to produce what is needed.
It is possible to write your own univariate imputation function, and call this function from
within the MICE algorithm. The easiest way to write such a function is to copy and mod-
ify an existing mice.impute.xxx() function, for example mice.impute.norm(). Most uni-
variate imputation functions have just three arguments: the variable to be imputed y, the
response indicator ry and the matrix of predictors x (without intercept).
The function
should return a vector of length(y)-sum(ry) imputations of the correct type.
Consult
mice.impute.norm() or mice.impute.polyreg() for inspiration.
Your new function can
be called from within the MICE algorithm by the method argument. For example, calling
your function mice.impute.myfunc() for each column can be done by typing
R> mice(nhanes, method = "myfunc")
Using this procedure enables you to speed up the algorithm by including pre-compiled Fortran
or C code, or to dump imputation models for closer inspection.
6.2. Sensitivity analysis under MNAR
A common misunderstanding about multiple imputation is that it is restricted to MAR.
While it is certainly true that imputation techniques commonly assume MAR, the theory
of multiple imputation is completely general and also applies to MNAR. Under MNAR, the
model ﬁtted to the complete cases is incorrect for the missing cases, and thus cannot be used
