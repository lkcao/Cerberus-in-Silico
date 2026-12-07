# Miscellaneous topics

Source: van Buuren & Groothuis-Oudshoorn (2011) mice: Multivariate Imputation by Chained Equations in R, Journal of Statistical Software 45(3). PDF pages 50-51. Cite as [JSSmice/007_miscellaneous_topics.md p.N].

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

<!-- p.51 -->
Journal of Statistical Software
51
for imputation. Unless we have external data, there is no way of estimating the amount of
error.
A sensible alternative is to set up a number of plausible scenarios, and investigate the conse-
quences of each of them on the ﬁnal inferences. Chapter 6 in Rubin (1987) contains a number
of basic techniques. Up-to-date overviews of specialized MNAR models can be found in Little
(2009b) and Albert and Follmann (2009). If the inﬂuence under these scenarios is small, then
the analysis is said to be robust against the investigated violations of the MAR mechanism.
Suppose that we have reason to believe that our imputations made under the MAR assumption
are too low, even after accounting for the predictive information in the available data. One
simple trick is to multiply the imputations by a factor. With mice(), this is easily achieved
by post-processing imputations through the post argument. The scenario involves increasing
imputations for chl by 0% (MAR), 10%, 20%, 30%, 40% and 50% (MNAR).
R> ini <- mice(nhanes2, maxit = 0, print = FALSE)
R> post <- ini$post
R> k <- seq(1, 1.5, 0.1)
R> est <- vector("list", length(k))
R> for (i in 1:length(k)) {
+
post["chl"] <- paste("imp[[j]][,i] <-", k[i], "* imp[[j]][,i]")
+
imp <- mice(nhanes2, post = post, seed = 10, print = FALSE, maxit = 20)
+
fit <- with(imp, lm(bmi ~ age + chl))
+
est[[i]] <- summary(pool(fit)) }
The parameters of interest under these six scenarios are stored in the list est. Inspection of
these solutions reveals that the size of k primarily increases the intercept term. There is a
slightly trend that moves the model estimates towards zero if k goes up. Note that we used
ﬁxed seed value, so all diﬀerences between scenarios are strictly due to k.
Carefully monitor convergence if variables are highly correlated. A higher imputed value in
chl will produce a higher than average imputation in bmi and hyp. If relations are strong,
these higher average will feedback into a higher imputations for chl, which is then multiplied
by k, and so on. Such feedback could result in explosive behavior of the MICE algorithm that
should be diagnosed and prevented. A remedy is to remove the strongest predictors from the
imputation model.
Little (2009a) stresses that all MNAR models are subject to a fundamental lack of identiﬁca-
tion. More fancy models do not make this problem go away. He therefore advocates the use
of simple models, like multiplying by a factor (Rubin 1987, pp. 203) or adding oﬀsets (van
Buuren et al. 1999). Both are basic forms of pattern-mixture models. Little (2009a, pp. 49)
writes: “The idea of adding oﬀsets is simple, transparent, and can be readily accomplished
with existing software.”
7. Interacting with other software
7.1. Microsoft Excel
Microsoft’s Excel is the most widely tool to store and manipulate data. Excel has strong
facilities for interactive data editing. We use the software in combination with mice to specify
