# Interacting with other software

Source: van Buuren & Groothuis-Oudshoorn (2011) mice: Multivariate Imputation by Chained Equations in R, Journal of Statistical Software 45(3). PDF pages 51-55. Cite as [JSSmice/008_interacting_with_other_software.md p.N].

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

<!-- p.52 -->
52
mice: Multivariate Imputation by Chained Equations in R
Figure 15: A predictor matrix in Excel for an imputation model of longitudinal data.
to predictor matrix for imputation problems that involve many variables. Figure 15 shows
an example for an imputation problem for longitudinal data, where we have used to Excel’s
conditional formatting option for automatic coloring. It is straightforward to transfer the
predictor matrix between Excel and R by simple tab-delimited ﬁles.
7.2. SPSS
SPSS 17 (now called PASW Statistics 17) implements the FCS approach to multiple im-
putation. See the documentation on the new MULTIPLE IMPUTATION procedure (SPSS Inc.
2008b,a) for details. The procedure is largely based on FCS, and the functionality of mice
and the MULTIPLE IMPUTATION procedure has many overlaps. A diﬀerence is that SPSS has
no support for passive imputation or post-processing, though it is possible to specify bounds.
The procedure in SPSS produces a long data set that is recognized by other procedures in
SPSS as a multiply imputed data set. Application of general regression models like linear,
logistic, GEE analysis, mixed model, Cox regression and general linear models automatically

<!-- p.53 -->
Journal of Statistical Software
53
gives pooled estimates of the coeﬃcients, standard errors and p values. Diagnostics like R2,
comparison of models using the likelihood ratio, are not pooled. It is also possible to import a
multiply imputed data set into SPSS so that SPSS recognizes it as such. The key to importing
data is to create a variable named Imputation_, and use this as split variable. The function
mids2spss() in mice 2.9 converts a mids object into a format recognized by SPSS, and writes
the data and the SPSS syntax ﬁles. Multiply imputed data can exported from SPSS to R.
Converting this data set into a mids object has not yet been automated.
SPSS and R form a strong combination. SPSS has superior data handling and documentation
functions, whereas R is free, extensible and ﬂexible. Starting from SPSS 16.0, it is possible to
integrate both software packages by the SPSS Integration Plug-In. A small program to impute
data stored in SPSS with mice() looks like this (run this from the SPSS syntax window).
BEGIN PROGRAM R.
dict <- spssdictionary.GetDictionaryFromSPSS()
data <- spssdata.GetDataFromSPSS()
library("mice")
imp <- mice(data, maxit = 10)
com <- complete(imp, "long", inc = TRUE)
com <- cbind(com, Imputation_ = as.integer(com$.imp) - 1)
spssdictionary.SetDictionaryToSPSS("com", dict)
spssdata.SetDataToSPSS("com", com)
spssdictionary.EndDataStep()
END PROGRAM.
The code instructs R to import the data and the dictionary from SPSS. Subsequently mice is
loaded, the data are imputed. Finally, the stacked imputed data and its dictionary is exported
back from R into SPSS.
7.3. mitools
mitools 2.0.1 is a small R package available from CRAN written by Lumley (2010) containing
tools for analyzing and pooling multiply imputed data. The multiply imputed data should
be of class ImputationList. A mids object (imp) can be transformed into an object of class
ImputationList object as follows:
R> library("mitools")
R> mydata <- imputationList(lapply(1:5, complete, x = imp))
Statistical analyses on these data can be done by with():
R> fit <- with(mydata, expr = lm(chl ~ age + bmi))
The pooled outcomes are obtained with summary(MIcombine(fit)). MIcombine() can be
used for all fit objects for which a vcov() function exists, like our function pool(). Since
this function does not exists for objects of class lme, pooling of mixed models is not possible
with mitools. The package itself has no functions for creating imputations.

<!-- p.54 -->
54
mice: Multivariate Imputation by Chained Equations in R
7.4. Zelig
The package Zelig 3.4-6 (Imai et al. 2008) oﬀers a framework with a simple structure and
syntax that encompasses a number of existing statistical methods. One of the functions of
Zelig is mi() which makes a list of imputed data sets of class mi. Zelig does not contain
functions for generating multiple imputations. When a data set of class mi is passed to the
general modeling function zelig(), it is recognized as an imputed data set. For a number
of modeling functions in Zelig the outcomes are then automatically pooled when the data is
such a list of imputed data sets. It is however not clear for which modeling function this
works (ls.mixed() does not seem to be supported). The code for estimating the propensity
score model for hc (cf. Section 4.5) with zelig() is as follows:
R> library("Zelig")
R> imp <- cbind.mids(imp.idx, data.frame(r.hc = is.na(boys$hc)))
R> mydata2 <- mi(complete(imp, 1), complete(imp, 2), complete(imp, 3),
+
complete(imp, 4), complete(imp, 5))
R> fit <- zelig(r.hc ~ age + wgt + hgt + bmi + gen + phb + tv + reg,
+
model = "logit", data = mydata2)
R> summary(fit)
Model: logit
Number of multiply imputed data sets: 5
Combined results:
Call:
zelig(formula = r.hc ~ age + wgt + hgt + bmi + gen + phb + tv +
reg, model = "logit", data = mydata2)
Coefficients:
Value Std. Error
t-stat
p-value
(Intercept) -4.166824779 3.61385156 -1.15301492 0.24971471
age
0.075074606 0.15218856
0.49329992 0.62512416
wgt
-0.007125900 0.04740758 -0.15031140 0.88064148
....
The result of zelig() is not as detailed as pool(). The conﬁdence intervals of the estimates
and the fraction of missing information are not printed.
7.5. mi
mi 0.09-14 is an R package for multiple imputation (Su et al. 2011). The imputation method
used in mi is also based on the FCS principle, and as in Zelig is called mi(). The package con-
tains modeling functions that pull together the estimates (point estimates and their standard
errors) from multiply imputed data sets for several models like lm(), glm() and lmer(). The
package is quite extensive, and complements our package in some aspects, e.g., other facilities
for diagnostic checking. The internal structure of class mi and class mids is diﬀerent, but it

<!-- p.55 -->
Journal of Statistical Software
55
would certainly be useful to have conversion functions mi2mids() and mids2mi() in order to
be able to combine the strengths of both packages.
8. Conclusion
The principle of fully conditional speciﬁcation (FCS) has now gained wide acceptance. Good
software is now available. Many applications using FCS have appeared, and many more will
follow. This paper documents a major update of MICE. FCS has recently been adopted and
implemented by SPSS, and was advertised by SPSS as the major methodological improvement
of SPSS Statistics 17.
In the years to come, attention will shift from computational issues to the question how we
can apply the methodology in a responsible way. We need guidelines on how to report MI, we
need a better understanding of the dangers and limitations of the technique, we need pooling
methods for special distributions, and we need entry-level texts that explain the idea and that
demonstrate how to use the techniques in practice. Assuming that this all happens, multiple
imputation using FCS will prove to be a great addition to our statistical tool chest.
Acknowledgements
Many people have been helpful in converting the original S-PLUS library into the R package
mice. We thank Jason Turner, Peter Malewski, Frank E. Harrell, John Fox and Roel de Jong
for their valuable contributions.
References
Abayomi K, Gelman A, Levy M (2008). “Diagnostics for Multivariate Imputations.” Journal
of the Royal Statistical Society C, 57(3), 273–291.
Adamczyk A, Palmer I (2008). “Religion and Initiation Into Marijuana Use: The Deterring
Role of Religious Friends.” Journal of Drug Issues, 38(3), 717–741.
Alati R, Mamun AA, Williams GM, O’callaghan M, Najman JM, Bor W (2006). “In Utero
Alcohol Exposure and Prediction of Alcohol Disorders in Early Adulthood: A Birth Cohort
Study.” Archives of General Psychiatry, 63(9), 1009–1016.
Albert PS, Follmann D (2009). “Shared-Parameter Models.” In G Fitzmaurice, M Davidian,
G Verbeke, G Molenberghs (eds.), Longitudinal Data Analysis, chapter 18, pp. 433–452.
CRC Press, Boca Raton, FL.
Ambler G, Omar RZ, Royston P, Kinsman R, Keogh BE, Taylor KM (2005). “Generic, Simple
Risk Stratiﬁcation Model for Heart Valve Surgery.” Circulation, 112(2), 224–231.
Arnold BC, Castillo E, Sarabia JM (1999). Conditional Speciﬁcation of Statistical Models.
Springer-Verlag, New York.
Arnold BC, Press SJ (1989). “Compatible Conditional Distributions.”Journal of the American
Statistical Association, 84, 152–156.
