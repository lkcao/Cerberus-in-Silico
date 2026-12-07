# Conclusion

Source: Bates, Machler, Bolker & Walker (2015) Fitting Linear Mixed-Effects Models Using lme4, Journal of Statistical Software 67(1). PDF pages 37-42. Cite as [JSSlme4/005_conclusion.md p.N].

<!-- p.37 -->
Journal of Statistical Software
37
density
0.00
0.02
0.04
0.06
10
20
30
40
50
σ1
0.0 0.2 0.4 0.6 0.8 1.0 1.2
−0.5
0.0
0.5
1.0
σ2
0.0
0.1
0.2
0.3
4
6
8
10
σ3
0.00 0.05 0.10 0.15 0.20 0.25
22
24
26
28
30
σ
0.000.010.020.030.040.050.06
230
240
250
260
270
(Intercept)
0.00 0.05 0.10 0.15 0.20 0.25
6
8
10
12
14
16
Days
Figure 3: Proﬁle density plot: densityplot(prof.obj).
random eﬀects; in addition it allows the user to choose (via the use.u argument) between
conditioning on the ﬁtted conditional modes or choosing a new set of simulated condi-
tional modes (zero-mean Normal deviates chosen according to the estimated random-eﬀects
variance-covariance matrices). Finally, the simulate method has a method for ‘formula’
objects, which allows for de novo simulation in the absence of a ﬁtted model. In this case,
the user must specify the random eﬀects (θ), ﬁxed eﬀects (β), and residual standard devia-
tion (σ) parameters via the newparams argument. The standard simulation method (based
on a ‘merMod’ object) is the basis of parametric bootstrapping (Section 5.1) and posterior
predictive simulation (Section 5.2); de novo simulation based on a formula provides a ﬂexible
framework for power analysis.
6. Conclusion
Mixed modeling is an extremely useful but computationally intensive technique. Computa-
tional limitations are especially important because mixed models are commonly applied to
moderately large data sets (104–106 observations). By developing an eﬃcient, general, and
(now) well-documented platform for ﬁtted mixed models in R, we hope to provide both a
practical tool for end users interested in analyzing data and a reusable, modular framework
for downstream developers interested in extending the class of models that can be easily and
eﬃciently analyzed in R.
We have learned much about linear mixed models in the process of developing lme4, both from
our own attempts to develop robust and reliable procedures and from the broad community
of lme4 users; we have attempted to describe many of these lessons here. In moving forward,
our main priorities are (1) to maintain the reference implementation of lme4 on the Compre-

<!-- p.38 -->
38
Linear Mixed Models with lme4
Scatter Plot Matrix
.sig01
10
20
30
40
50
−3
−2
−1
0
.sig02
−0.5
0.0
0.5
1.0
0.5
1.0
0
1
2
3
.sig03
4
6
8
10
8
10
0
1
2
3
.sigma
22
24
26
28
30
26 28 30
0
1
2
3
(Intercept)
230
240
250
260
270 250260270
0
1
2
3
Days
6
8
10
12
14
16
0
1
2
3
Figure 4: Proﬁle pairs plot: splom(prof.obj).
hensive R Archive Network (CRAN), developing relatively few new features; (2) to improve
the ﬂexibility, eﬃciency and scalability of mixed-model analysis across multiple compatible
implementations, including both the MixedModels package for Julia and the experimental
ﬂexLambda branch of lme4.
Acknowledgments
Rune Haubo Christensen, Henrik Singmann, Fabian Scheipl, Vincent Dorie, and Bin Dai
contributed ideas and code to the current version of lme4; the large community of lme4
users has exercised the software, discovered bugs, and made many useful suggestions. Søren
Højsgaard participated in useful discussions and Xi Xia and Christian Zingg exercised the code
and reported problems. We would like to thank the BanﬀInternational Research Station for
hosting a working group on lme4, and an NSERC Discovery grant and NSERC postdoctoral
fellowship for funding.

<!-- p.39 -->
Journal of Statistical Software
39
References
Bates D (2015). MixedModels: A Julia Package for Fitting (Statistical) Mixed-Eﬀects Models.
Julia package version 0.3-22, URL https://github.com/dmbates/MixedModels.jl.
Bates D, Maechler M (2015). Matrix: Sparse and Dense Matrix Classes and Methods. R
package version 1.2-2, URL http://CRAN.R-project.org/package=Matrix.
Bates D, Maechler M, Bolker B, Walker S (2015). lme4: Linear Mixed-Eﬀects Models Using
Eigen and S4. R package version 1.1-10, URL http://CRAN.R-project.org/package=
lme4.
Bates D, Mullen KM, Nash JC, Varadhan R (2014). minqa: Derivative-Free Optimization
Algorithms by Quadratic Approximation.
R package version 1.2.4, URL http://CRAN.
R-project.org/package=minqa.
Bates D, Walker S (2013).
lme4pureR: lme4 in Pure R.
R package version 0.1-0, URL
https://github.com/lme4/lme4pureR.
Bates DM, DebRoy S (2004). “Linear Mixed Models and Penalized Least Squares.” Journal
of Multivariate Analysis, 91(1), 1–17. doi:10.1016/j.jmva.2004.04.013.
Bates DM, Watts DG (1988). Nonlinear Regression Analysis and Its Applications. John Wiley
& Sons, Hoboken, NJ. doi:10.1002/9780470316757.
Belenky G, Wesensten NJ, Thorne DR, Thomas ML, Sing HC, Redmond DP, Russo MB,
Balkin TJ (2003). “Patterns of Performance Degradation and Restoration During Sleep
Restriction and Subsequent Recovery: A Sleep Dose-Response Study.” Journal of Sleep
Research, 12(1), 1–12. doi:10.1046/j.1365-2869.2003.00337.x.
Bezanson J, Karpinski S, Shah VB, Edelman A (2012). “Julia: A Fast Dynamic Language for
Technical Computing.” arXiv:1209.5145 [cs.PL], URL http://arxiv.org/abs/1209.5145.
Bolker BM, Gardner B, Maunder M, Berg CW, Brooks M, Comita L, Crone E, Cubaynes S,
Davies T, de Valpine P, Ford J, Gimenez O, Kéry M, Kim EJ, Lennert-Cody C, Magnusson
A, Martell S, Nash J, Nielsen A, Regetz J, Skaug H, Zipkin E (2013). “Strategies for Fitting
Nonlinear Ecological Models in R, AD Model Builder, and BUGS.” Methods in Ecology and
Evolution, 4(6), 501–512. doi:10.1111/2041-210x.12044.
Canty A, Ripley B (2015). boot: Bootstrap R (S-PLUS) Functions. R package version 1.3-17,
URL http://CRAN.R-project.org/package=boot.
Chambers JM (1993). “Linear Models.” In JM Chambers, TJ Hastie (eds.), Statistical Models
in S, chapter 4, pp. 95–144. Chapman & Hall.
Chen Y, Davis TA, Hager WW, Rajamanickam S (2008).
“Algorithm 887: CHOLMOD,
Supernodal Sparse Cholesky Factorization and Update/Downdate.” ACM Transactions on
Mathematical Software, 35(3), 22:1–22:14. doi:10.1145/1391989.1391995.
Chung Y, Rabe-Hesketh S, Dorie V, Gelman A, Liu J (2013). “A Nondegenerate Penalized
Likelihood Estimator for Variance Parameters in Multilevel Models.” Psychometrika, 78(4),
685–709.

<!-- p.40 -->
40
Linear Mixed Models with lme4
Cook RD, Weisberg S (1982). Residuals and Inﬂuence in Regression. Chapman and Hall,
New York.
Davis T (2006). Direct Methods for Sparse Linear Systems. SIAM, Philadelphia, PA. doi:
10.1137/1.9780898718881.
Davis TA, et al. (2015). SuiteSparse: A Suite of Sparse Matrix Software. Version 4.4-5, URL
http://www.suitesparse.com/.
Davison AC, Hinkley DV (1997). Bootstrap Methods and Their Applications. Cambridge
University Press, Cambridge, England.
Doran H, Bates D, Bliese P, Dowling M (2007). “Estimating the Multilevel Rasch Model:
With the lme4 Package.” Journal of Statistical Software, 20(2), 1–18. doi:10.18637/jss.
v020.i02.
Dorie V (2015). blme: Bayesian Linear Mixed-Eﬀects Models. R package version 1.0-4, URL
http://CRAN.R-project.org/package=blme.
Efron B, Morris C (1977). “Stein’s Paradox in Statistics.” Scientiﬁc American, 236, 119–127.
doi:10.1038/scientificamerican0577-119.
Gelman A (2005). “Analysis of Variance – Why It Is More Important than Ever.” The Annals
of Statistics, 33(1), 1–53. doi:10.1214/009053604000001048.
Gelman A, Carlin JB, Stern HS, Dunson DB, Vehtari A, Rubin DB (2013). Bayesian Data
Analysis. CRC Press.
Gelman A, Hill J (2006). Data Analysis Using Regression and Multilevel/Hierarchical Models.
Cambridge University Press, Cambridge, England.
Golub GH, Pereyra V (1973). “The Diﬀerentiation of Pseudo-Inverses and Nonlinear Least
Squares Problems Whose Variables Separate.” SIAM Journal on Numerical Analysis, 10(2),
413–432. doi:10.1137/0710036.
Guennebaud G, Jacob B, and others (2015). Eigen3. URL http://eigen.tuxfamily.org/.
Henderson Jr CR (1982). “Analysis of Covariance in the Mixed Model: Higher-Level, Nonho-
mogeneous, and Random Regressions.” Biometrics, 38(3), 623–640. doi:10.2307/2530044.
Horn RA, Zhang F (2005). “Basic Properties of the Schur Complement.” In F Zhang (ed.), The
Schur Complement and Its Applications, volume 4 of Numerical Methods and Algorithms,
pp. 17–46. Springer-Verlag. doi:10.1007/0-387-24273-2_2.
Johnson SG (2014).
“The NLopt Nonlinear-Optimization Package.”
URL http://
ab-initio.mit.edu/nlopt.
Kenward MG, Roger JH (1997). “Small Sample Inference for Fixed Eﬀects from Restricted
Maximum Likelihood.” Biometrics, 53(3), 983–997. doi:10.2307/2533558.
Khatri CG, Rao CR (1968). “Solutions to Some Functional Equations and Their Applications
to Characterization of Probability Distributions.” Sankhy¯a: The Indian Journal of Statistics
A, 30(2), 167–180.

<!-- p.41 -->
Journal of Statistical Software
41
Klein K, Neira J (2013). “Nelder-Mead Simplex Optimization Routine for Large-Scale Prob-
lems: A Distributed Memory Implementation.” Computational Economics, 43(4), 447–461.
doi:10.1007/s10614-013-9377-8.
Laird NM, Ware JH (1982). “Random-Eﬀects Models for Longitudinal Data.” Biometrics,
38(4), 963–974. doi:10.2307/2529876.
Loy A, Hofmann H (2014). “HLMdiag: A Suite of Diagnostics for Hierarchical Linear Models
in R.” Journal of Statistical Software, 56(5), 1–28. doi:10.18637/jss.v056.i05.
Nash JC, Varadhan R (2011). “Unifying Optimization Algorithms to Aid Software System
Users: optimx for R.” Journal of Statistical Software, 43(9), 1–14. doi:10.18637/jss.
v043.i09.
Nieuwenhuis R, Te Grotenhuis M, Pelzer B (2012). “Inﬂuence.ME: Tools for Detecting Inﬂu-
ential Data in Mixed Eﬀects Models.” The R Journal, 4(2), 38–47.
Pinheiro J, Bates D, DebRoy S, Sarkar D, R Core Team (2015). nlme: Linear and Nonlinear
Mixed Eﬀects Models.
R package version 3.1-122, URL http://CRAN.R-project.org/
package=nlme.
Pinheiro JC, Bates DM (1996). “Unconstrained Parametrizations for Variance-Covariance
Matrices.” Statistics and Computing, 6(3), 289–296. doi:10.1007/bf00140873.
Pinheiro JC, Bates DM (2000). Mixed-Eﬀects Models in S and S-PLUS. Springer-Verlag.
Powell MJD (2009). “The BOBYQA Algorithm for Bound Constrained Optimization With-
out Derivatives.”
Technical Report DAMTP 2009/NA06, Centre for Mathematical Sci-
ences, University of Cambridge, Cambridge, England. URL http://www.damtp.cam.ac.
uk/user/na/NA_papers/NA2009_06.pdf.
R Core Team (2015). R: A Language and Environment for Statistical Computing. R Founda-
tion for Statistical Computing, Vienna, Austria. URL http://www.R-project.org/.
Sánchez-Espigares JA, Ocaña J (2009). “An R Implementation of Bootstrap Procedures for
Mixed Models.” Conference presentation, useR! Accessed 2014-05-25, URL http://www.
R-project.org/conferences/useR-2009/slides/SanchezEspigares+Ocana.pdf.
Sarkar D (2008). lattice: Multivariate Data Visualization with R. Springer-Verlag, New York.
URL http://lmdvr.R-Forge.R-project.org.
Satterthwaite FE (1946). “An Approximate Distribution of Estimates of Variance Compo-
nents.” Biometrics Bulletin, 2(6), 110–114. doi:10.2307/3002019.
Vaida F, Blanchard S (2005). “Conditional Akaike Information for Mixed-Eﬀects Models.”
Biometrika, 92(2), 351–370. doi:10.1093/biomet/92.2.351.
Wood S, Scheipl F (2014). gamm4: Generalized Additive Mixed Models Using mgcv and lme4.
R package version 0.2-3, URL http://CRAN.R-project.org/package=gamm4.

<!-- p.42 -->
42
Linear Mixed Models with lme4
A. Modularization examples
The modularized functions in lme4 allow for ﬁner control of the various steps in ﬁtting mixed
models (Table 1). The main advantage of these functions is the ability to extend the class of
models that lmer is capable of ﬁtting. In general there are three steps to this process.
• Construct a mixed-model formula that is similar to the intended model.
• Using the modular functions, hook into and modify the ﬁtting process so that the desired
model is estimated.
• Use the estimated parameter values to make inferences.
Note that the many tools of the output module become unavailable for suﬃciently extensive
departures from the class of models ﬁtted by lmer. Therefore, this last inference step may
be more involved in the modular approach than with inference from models ﬁtted by lmer.
Here we provide two examples that illustrate this process.
A.1. Zero slope-slope covariance models
Consider the following mixed-model formula,
R> form <- respVar ~ 1 + (explVar1 + explVar2 | groupFac)
in which we have a ﬁxed intercept and two random-eﬀects terms, each with a random slope
and intercept. The lmer function would ﬁt this formula to data by estimating an unstructured
3×3 covariance matrix giving the variances and covariances among the intercept and the two
slopes. It is not possible to use the current version of lmer to ﬁt a model with the following
two properties: (1) the slopes are uncorrelated and (2) the intercept is correlated with both
of the slopes. We illustrate the use of the modular functions in lme4 to ﬁt such a model.
Simulate from a zero slope-slope covariance model
We simulate data from such a model using a balanced design with a single grouping factor.
We use lme4’s utilities for constructing a template from the model formula, with which to
conduct these simulations. We simulate a balanced design with 500 levels to the grouping
factor and 20 observations per group,
R> set.seed(1)
R> dat <- mkDataTemplate(form, nGrps = 500, nPerGrp = 20, rfunc = rnorm)
R> head(dat)
groupFac
respVar
explVar1
explVar2
1
1 -0.6264538 -0.8043316
0.2353485
2
1
0.1836433 -1.0565257
0.2448250
3
1 -0.8356286 -1.0353958 -0.6421869
4
1
1.5952808 -1.1855604 -1.9348085
5
1
0.3295078 -0.5004395
1.0386957
6
1 -0.8204684 -0.5249887 -0.2835501
