# Summary

Source: Zeileis, Koll & Graham (2020) Various Versatile Variances: An Object-Oriented Implementation of Clustered Covariances in R, Journal of Statistical Software 95(1). PDF pages 27-34. Cite as [JSSsandwich/006_summary.md p.N].

<!-- p.27 -->
Journal of Statistical Software
27
7. Summary
While previous versions of the sandwich package already provided a ﬂexible object-oriented
implementation of covariances for cross-section and time series data, the corresponding func-
tions for clustered and panel data have only been added recently (in version 2.4-0 of the
package). Compared to previous implementations in R that were somewhat scattered over
several packages, the implementation in sandwich oﬀers a wide range of “ﬂavors” of clustered
covariances and, most importantly, is applicable to any model object that provides methods
to extract the estfun() (estimating functions; observed score matrix) and bread() (inverse
Hessian).
Therefore, it is possible to apply the new functions vcovCL(), vcovPL(), and
vcovPC() to models beyond linear regression. A thorough Monte Carlo study assesses the
performance of these functions in regressions beyond the standard linear Gaussian scenario,
e.g., for exponential family distributions and beyond and for the less frequently used HC2
and HC3 adjustments. This shows that clustered covariances work reasonably well in the
models investigated but some care is needed when applying panel estimators (vcovPL() and
vcovPC()) in panel data with “short” panels and/or non-decaying autocorrelations.
Computational details
The packages sandwich, boot, countreg, geepack, lattice, lme4, lmtest, multiwayvcov, plm
and pscl are required for the applications in this paper. For replication of the simulation
study, the supplementary R script simulation.R is provided along with the corresponding
results simulation.rda.
R version 4.0.2 has been used for computations. Package versions that have been employed
are sandwich 3.0–0, boot 1.3–25, countreg 0.2–1, geepack 1.3–1, lattice 0.20–41, lme4 1.1–23,
lmtest 0.9–37, multiwayvcov 1.2.3, plm 2.2–3, and pscl 1.5.5.
R itself and all packages (except countreg) used are available from the Comprehensive R
Archive Network (CRAN) at https://CRAN.R-project.org/.
countreg is available from
https://R-Forge.R-project.org/projects/countreg/.
Acknowledgments
The authors are grateful to the editor and reviewers that helped to substantially improve
manuscript and software, as well as to Keith Goldfeld (NYU School of Medicine) for provid-
ing insights and references regarding the diﬀerences of conditional and marginal models for
clustered data.
References
Abadie A, Athey S, Imbens GW, Wooldridge J (2017). “When Should You Adjust Standard
Errors for Clustering?”
Technical report, National Bureau of Economic Research. doi:
10.3386/w24003.
Aghion P, Van Reenen J, Zingales L (2013). “Innovation and Institutional Ownership.” The
American Economic Review, 103(1), 277–304. doi:10.1257/aer.103.1.277.

<!-- p.28 -->
28
Various Versatile Variances: Object-Oriented Clustered Covariances in R
Andrews DWK (1991). “Heteroskedasticity and Autocorrelation Consistent Covariance Ma-
trix Estimation.” Econometrica, 59(3), 817–858. doi:10.2307/2938229.
Arceneaux K, Nickerson DW (2009). “Modeling Certainty with Clustered Data: A Compar-
ison of Methods.” Political Analysis, 17(2), 177–190. doi:10.1093/pan/mpp004.
Arellano M (1987).
“Computing Robust Standard Errors for Within Group Estimators.”
Oxford Bulletin of Economics and Statistics, 49(4), 431–434. doi:10.1111/j.1468-0084.
1987.mp49004006.x.
Bailey D, Katz JN (2011). “Implementing Panel-Corrected Standard Errors in R: The pcse
Package.” Journal of Statistical Software, Code Snippets, 42(1), 1–11. doi:10.18637/jss.
v042.c01.
Bates D, Mächler M, Bolker B, Walker S (2015). “Fitting Linear Mixed-Eﬀects Models Using
lme4.” Journal of Statistical Software, 67(1), 1–48. doi:10.18637/jss.v067.i01.
Baum C, Nichols A, Schaﬀer M (2011). “Evaluating One-Way and Two-Way Cluster-Robust
Covariance Matrix Estimates.” In German Stata Users’ Group Meetings, July 2011. URL
https://www.stata.com/meeting/boston10/boston10_baum.pdf.
Baum CF, Schaﬀer ME (2013).
“avar: Stata Module to Perform Asymptotic Covariance
Estimation for IID and Non-IID Data Robust to Heteroskedasticity, Autocorrelation, 1-
and 2-Way Clustering, and Common Cross-Panel Autocorrelated Disturbances.” Statistical
Software Components, Boston College Department of Economics. URL https://ideas.
RePEc.org/c/boc/bocode/s457689.html.
Beck N, Katz JN (1995). “What to Do (and Not to Do) with Time-Series Cross-Section
Data.” American Political Science Review, 89(3), 634–647. doi:10.2307/2082979.
Bell RM, McCaﬀrey DF (2002).
“Bias Reduction in Standard Errors for Linear Regres-
sion with Multi-Stage Samples.”
Survey Methodology, 28(2), 169–181.
URL http:
//www.statcan.gc.ca/pub/12-001-x/2002002/article/9058-eng.pdf.
Berger S, Stocker H, Zeileis A (2017). “Innovation and Institutional Ownership Revisited: An
Empirical Investigation with Count Data Models.” Empirical Economics, 52(4), 1675–1688.
doi:10.1007/s00181-016-1118-0.
Bester CA, Conley TG, Hansen CB (2011). “Inference with Dependent Data Using Clus-
ter Covariance Estimators.” Journal of Econometrics, 165(2), 137–151. doi:10.1016/j.
jeconom.2011.01.007.
Cameron AC, Gelbach JB, Miller DL (2008). “Bootstrap-Based Improvements for Inference
with Clustered Errors.” The Review of Economics and Statistics, 90(3), 414–427. doi:
10.1162/rest.90.3.414.
Cameron AC, Gelbach JB, Miller DL (2011). “Robust Inference with Multiway Clustering.”
Journal of Business & Economic Statistics, 29(2), 238–249.
doi:10.1198/jbes.2010.
07136.
Cameron AC, Miller DL (2015). “A Practitioner’s Guide to Cluster-Robust Inference.” Journal
of Human Resources, 50(2), 317–372. doi:10.3368/jhr.50.2.317.

<!-- p.29 -->
Journal of Statistical Software
29
Cameron AC, Trivedi PK (2005). Microeconometrics: Methods and Applications. Cambridge
University Press, Cambridge.
Christensen RHB (2019). ordinal: Regression Models for Ordinal Data. R package version
2019.12-10, URL https://CRAN.R-project.org/package=ordinal.
Cribari-Neto F, Zeileis A (2010). “Beta Regression in R.” Journal of Statistical Software,
34(2), 1–24. doi:10.18637/jss.v034.i02.
Croissant Y (2020). “Estimation of Random Utility Models in R: The mlogit Package.” Journal
of Statistical Software, 95(11), 1–41. doi:10.18637/jss.v095.i11.
Croissant Y, Millo G (2008). “Panel Data Econometrics in R: The plm Package.” Journal of
Statistical Software, 27(2). doi:10.18637/jss.v027.i02.
Davison AC, Hinkley DV (1997). Bootstrap Methods and Their Applications. Cambridge
University Press, Cambridge.
Driscoll JC, Kraay AC (1998).
“Consistent Covariance Matrix Estimation with Spatially
Dependent Panel Data.” The Review of Economics and Statistics, 80(4), 549–560. doi:
10.1162/003465398557825.
Efron B (1979).
“Bootstrap Methods: Another Look at the Jackknife.”
The Annals of
Statistics, 7(1), 1–26. doi:10.1214/aos/1176344552.
Eicker F (1963). “Asymptotic Normality and Consistency of the Least Squares Estimator
for Families of Linear Regressions.” The Annals of Mathematical Statistics, 34, 447–456.
doi:10.1214/aoms/1177704156.
Esarey J, Menger A (2019). “Practical and Eﬀective Approaches to Dealing with Clustered
Data.” Political Science Research and Methods, 7(3), 541–559. doi:10.1017/psrm.2017.
42.
Fitzmaurice
GM
(2014).
“Multilevel
Modeling
of
Longitudinal
Data.”
In
Symposium
on
Recent
Advances
in
Multilevel
Modeling.
New
York
Uni-
versity,
New
York.
URL
https://sites.google.com/a/stern.nyu.edu/
symposium-on-recent-advances-in-multilevel-modeling/.
Fox J, Weisberg S (2019). An R Companion to Applied Regression. 3rd edition. Sage Publi-
cations, Thousand Oaks.
Freedman DA (2006). “On the So-Called ‘Huber Sandwich Estimator’ and ‘Robust Standard
Errors’.” The American Statistician, 60(4), 299–302. doi:10.1198/000313006x152207.
Galbraith S, Daniel JA, Vissel B (2010). “A Study of Clustered Data and Approaches to
Its Analysis.” Journal of Neuroscience, 30(32), 10601–10608. doi:10.1523/jneurosci.
0362-10.2010.
Gaure S (2013). “lfe: Linear Group Fixed Eﬀects.” The R Journal, 5(2), 104–116. doi:
10.32614/RJ-2013-031.

<!-- p.30 -->
30
Various Versatile Variances: Object-Oriented Clustered Covariances in R
Graham N, Arai M, Hagströmer B (2016).
multiwayvcov:
Multi-Way Standard Er-
ror Clustering. R package version 1.2.3, URL https://CRAN.R-project.org/package=
multiwayvcov.
Green DP, Vavreck L (2008). “Analysis of Cluster-Randomized Experiments: A Comparison
of Alternative Estimation Approaches.” Political Analysis, 16(2), 138–152. doi:10.1093/
pan/mpm025.
Grün B, Kosmidis I, Zeileis A (2012). “Extended Beta Regression in R: Shaken, Stirred,
Mixed, and Partitioned.” Journal of Statistical Software, 48(11), 1–25. doi:10.18637/
jss.v048.i11.
Halekoh U, Højsgaard S, Yan J (2005). “The R Package geepack for Generalized Estimating
Equations.” Journal of Statistical Software, 15(2), 1–11. doi:10.18637/jss.v015.i02.
Hansen B, Lee S (2017). “Asymptotic Theory for Clustered Samples.” Working Paper 2017-
18, School of Economics, The University of New South Wales. URL https://EconPapers.
RePEc.org/RePEc:swe:wpaper:2017-18.
Harden JJ (2011).
“A Bootstrap Method for Conducting Statistical Inference with
Clustered Data.”
State Politics & Policy Quarterly, 11(2), 223–246.
doi:10.1177/
1532440011406233.
Hoechle D (2007). “Robust Standard Errors for Panel Regressions with Cross-Sectional De-
pendence.” Stata Journal, 7(3), 281–312. URL http://www.stata-journal.com/sjpdf.
html?articlenum=st0128.
Huber PJ (1967). “The Behavior of Maximum Likelihood Estimation under Nonstandard
Conditions.” In LM LeCam, J Neyman (eds.), Proceedings of the Fifth Berkeley Symposium
on Mathematical Statistics and Probability. University of California Press, Berkeley.
Jin S (2015).
“The Impact of Sampling Procedures on Statistical Inference with Clus-
tered Data.” Conference Poster. URL http://www.sas.rochester.edu/psc/polmeth/
posters/Jin.pdf.
Johnson P (2004).
“Cross Sectional Time Series:
The Normal Model and Panel Cor-
rected Standard Errors.” URL http://pj.freefaculty.org/guides/stat/Regression/
TimeSeries-Longitudinal-CXTS/CXTS-PCSE.pdf.
Kauermann G, Carroll RJ (2001). “A Note on the Eﬃciency of Sandwich Covariance Matrix
Estimation.” Journal of the American Statistical Association, 96(456), 1387–1396. doi:
10.1198/016214501753382309.
Kiefer NM (1980).
“Estimation of Fixed Eﬀect Models for Time Series of Cross-Sections
with Arbitrary Intertemporal Covariance.” Journal of Econometrics, 14(2), 195–202. doi:
10.1016/0304-4076(80)90090-1.
Kloek T (1981). “OLS Estimation in a Model Where a Microvariable Is Explained by Ag-
gregates and Contemporaneous Disturbances Are Equicorrelated.” Econometrica, 49(1),
205–207. doi:10.2307/1911134.

<!-- p.31 -->
Journal of Statistical Software
31
Liang KY, Zeger SL (1986). “Longitudinal Data Analysis Using Generalized Linear Models.”
Biometrika, 73(1), 13–22. doi:10.1093/biomet/73.1.13.
Long JS, Ervin LH (2000). “Using Heteroscedasticity Consistent Standard Errors in the Linear
Regression Model.” The American Statistician, 54(3), 217–224. doi:10.1080/00031305.
2000.10474549.
Ma MS (2014). “Are We Really Doing What We Think We Are Doing? A Note on Finite-
Sample Estimates of Two-Way Cluster-Robust Standard Errors.”
Mimeo.
URL http:
//ssrn.com/abstract=2420421.
Mammen E (1992). When Does Bootstrap Work?: Asymptotic Results and Simulations, vol-
ume 77 of Lecture Notes in Statistics. Springer-Verlag.
Mammen E (1993). “Bootstrap and Wild Bootstrap for High Dimensional Linear Models.”
The Annals of Statistics, 21(1), 255–285. doi:10.1214/aos/1176349025.
McCullagh P, Nelder JA (1989). Generalized Linear Models. 2nd edition. Chapman & Hall,
London.
Messner JW, Mayr GJ, Zeileis A (2016). “Heteroscedastic Censored and Truncated Regression
with crch.” The R Journal, 8(1), 173–181. doi:10.32614/RJ-2016-012.
Miglioretti DL, Heagerty PJ (2007). “Marginal Modeling of Nonnested Multilevel Data Using
Standard Software.” American Journal of Epidemiology, 165(4), 453–463. doi:10.1093/
aje/kwk020.
Millo G (2017). “Robust Standard Error Estimators for Panel Models: A Unifying Approach.”
Journal of Statistical Software, 82(3), 1–27. doi:10.18637/jss.v082.i03.
Molenberghs G, Kenward MG, Verbeke G, Iddi S, Efendi A (2013). “On the Connections
between Bridge Distributions, Marginalized Multilevel Models, and Generalized Linear
Mixed Models.”
International Journal of Statistics and Probability, 2(4), 1–21.
doi:
10.5539/ijsp.v2n4p1.
Moulton BR (1986). “Random Group Eﬀects and the Precision of Regression Estimates.”
Journal of Econometrics, 32(3), 385–397. doi:10.1016/0304-4076(86)90021-7.
Moulton BR (1990).
“An Illustration of a Pitfall in Estimating the Eﬀects of Aggregate
Variables on Micro Units.” The Review of Economics and Statistics, 72(2), 334–338. doi:
10.2307/2109724.
Newey WK, West KD (1987).
“A Simple, Positive-Deﬁnite, Heteroskedasticity and Au-
tocorrelation Consistent Covariance Matrix.”
Econometrica, 55(3), 703–708.
doi:
10.2307/1913610.
Newey WK, West KD (1994). “Automatic Lag Selection in Covariance Matrix Estimation.”
The Review of Economic Studies, 61(4), 631–653. doi:10.2307/2297912.
Nichols A, Schaﬀer M (2007). “Clustered Standard Errors in Stata.” United Kingdom Stata
Users’ Group Meetings 2007, Stata Users Group.
URL http://RePEc.org/usug2007/
crse.pdf.

<!-- p.32 -->
32
Various Versatile Variances: Object-Oriented Clustered Covariances in R
Petersen MA (2009). “Estimating Standard Errors in Finance Panel Data Sets: Comparing
Approaches.” The Review of Financial Studies, 22(1), 435–480. doi:10.1093/rfs/hhn053.
Pustejovsky JE, Tipton E (2017). “Small-Sample Methods for Cluster-Robust Variance Esti-
mation and Hypothesis Testing in Fixed Eﬀects Models.” Journal of Business & Economic
Statistics, 36(4), 672–683. doi:10.1080/07350015.2016.1247004.
Pustejovsky JE, Tipton E (2018). “Small-Sample Methods for Cluster-Robust Variance Esti-
mation and Hypothesis Testing in Fixed Eﬀects Models.” Journal of Business & Economic
Statistics, 36(4), 672–683. doi:10.1080/07350015.2016.1247004.
R Core Team (2020). R: A Language and Environment for Statistical Computing. R Founda-
tion for Statistical Computing, Vienna, Austria. URL https://www.R-project.org/.
Satterthwaite FE (1946). “An Approximate Distribution of Estimates of Variance Compo-
nents.” Biometrics Bulletin, 2(6), 110–114.
Stack Overﬂow (2014).
“Diﬀerent Robust Standard Errors of Logit Regression in Stata
and R.” Accessed 2018-08-07, URL https://stackoverflow.com/questions/27367974/
different-robust-standard-errors-of-logit-regression-in-stata-and-r.
StataCorp (2019). Stata Statistical Software: Release 16. StataCorp LLC, College Station.
URL https://www.stata.com/.
Therneau TM (2020). survival: Survival Analysis. R package version 3.2-3, URL https:
//CRAN.R-project.org/package=survival.
Thompson SB (2011). “Simple Formulas for Standard Errors That Cluster by Both Firm and
Time.” Journal of Financial Economics, 99(1), 1–10. doi:10.1016/j.jfineco.2010.08.
016.
Venables WN, Ripley BD (2002). Modern Applied Statistics with S. 4th edition. Springer-
Verlag, New York. doi:10.1007/978-0-387-21706-2.
Webb MD (2014). “Reworking Wild Bootstrap Based Inference for Clustered Errors.” Work-
ing Paper 1315, Queen’s Economics Department. URL http://qed.econ.queensu.ca/
working_papers/papers/qed_wp_1315.pdf.
White H (1980). “A Heteroskedasticity-Consistent Covariance Matrix and a Direct Test for
Heteroskedasticity.” Econometrica, 48(4), 817–838. doi:10.2307/1912934.
White H (1994). Estimation, Inference and Speciﬁcation Analysis. Cambridge University
Press, Cambridge.
Zeileis A (2004). “Econometric Computing with HC and HAC Covariance Matrix Estimators.”
Journal of Statistical Software, 11(10), 1–17. doi:10.18637/jss.v011.i10.
Zeileis A (2006a). “Implementing a Class of Structural Change Tests: An Econometric Com-
puting Approach.” Computational Statistics & Data Analysis, 50(11), 2987–3008. doi:
10.1016/j.csda.2005.07.001.
Zeileis A (2006b). “Object-Oriented Computation of Sandwich Estimators.” Journal of Sta-
tistical Software, 16(9), 1–16. doi:10.18637/jss.v016.i09.

<!-- p.33 -->
Journal of Statistical Software
33
Zeileis A, Hothorn T (2002). “Diagnostic Checking in Regression Relationships.” R News,
2(3), 7–10. URL https://CRAN.R-project.org/doc/Rnews/.
Zeileis A, Kleiber C (2020). countreg: Count Data Regression. R package version 0.2-1/r164,
URL http://R-Forge.R-project.org/projects/countreg/.
Zeileis A, Kleiber C, Jackman S (2008). “Regression Models for Count Data in R.” Journal
of Statistical Software, 27(8), 1–25. doi:10.18637/jss.v027.i08.

<!-- p.34 -->
34
Various Versatile Variances: Object-Oriented Clustered Covariances in R
A. Simulation results for panel data with AR(1) correlations
As observed in Figures 1–2, the estimators for panel covariances (PL and PC) have problems
with the “short” panels of only 5 observations per cluster. To assess whether the estima-
tors perform correctly in those situations they were designed for, we take a closer look at
(a) “longer” panels (with up to 50 observations per cluster), and (b) an exponentially decay-
ing autoregressive (AR) correlation structure of order 1 instead of an exchangeable correlation
structure.
Figure 5 shows the results from a supplementary simulation experiment that is analogous to
Experiment I. The two diﬀerences are: (1) The number of observations per cluster is increased
from 5 up to 50 and the cluster correlation is ﬁxed at ρ = 0.25 (with higher values leading
to qualitatively the same results). (2) Additionally, an AR(1) correlation structure is consid-
ered. Somewhat surprisingly, the standard clustered HC0 covariance performs satisfactorily
in all scenarios and better than the panel estimators (PL and PC). The latter approach the
desired coverage of 0.95 when the panels become longer (i.e., the number of observations per
Observations per cluster
Empirical coverage
0.4
0.5
0.6
0.7
0.8
0.9
5
10
20
50
G
G
G
G
G
G
G
G
G
G
G
G
x1
AR(1)
G
G
G
G
G
G
G
G
G
G
G
G
x2
AR(1)
5
10
20
50
G
G
G
G
G
G
G
G
G
G
G
G
x3
AR(1)
G
G
G
G
G
G
G
G
G
G
G
G
x1
Exchangeable
5
10
20
50
G
G
G
G
G
G
G
G
G
G
G
G
x2
Exchangeable
0.4
0.5
0.6
0.7
0.8
0.9
G
G
G
G
G
G
G
G
G
G
G
G
x3
Exchangeable
CL−0
PL
PC
G
G
G
Figure 5: Supplementary simulation experiment. Gaussian response with G = 100 (balanced)
clusters of 5, 10, 20, or 50 observations each. Regressor x1 is correlated (ρx = 0.25), x2
clustered, and x3 uncorrelated. Either an exchangeable cluster correlation of ρ = 0.25 or an
exponentially decaying AR(1) correlation structure with autoregressive coeﬃcient ρ = 0.25
is used. The coverage (from 10,000 replications) is plotted on the y-axis against the number
of observations per cluster on the x-axis. The horizontal reference line indicates the nominal
coverage of 0.95.
