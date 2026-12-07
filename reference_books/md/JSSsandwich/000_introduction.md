# Introduction

Source: Zeileis, Koll & Graham (2020) Various Versatile Variances: An Object-Oriented Implementation of Clustered Covariances in R, Journal of Statistical Software 95(1). PDF pages 1-2. Cite as [JSSsandwich/000_introduction.md p.N].

<!-- p.1 -->
JSS
Journal of Statistical Software
October 2020, Volume 95, Issue 1.
doi: 10.18637/jss.v095.i01
Various Versatile Variances: An Object-Oriented
Implementation of Clustered Covariances in R
Achim Zeileis
Universität Innsbruck
Susanne Köll
Universität Innsbruck
Nathaniel Graham
Texas A&M
International University
Abstract
Clustered covariances or clustered standard errors are very widely used to account for
correlated or clustered data, especially in economics, political sciences, and other social
sciences. They are employed to adjust the inference following estimation of a standard
least-squares regression or generalized linear model estimated by maximum likelihood.
Although many publications just refer to “the” clustered standard errors, there is a sur-
prisingly wide variety of clustered covariances, particularly due to diﬀerent ﬂavors of bias
corrections.
Furthermore, while the linear regression model is certainly the most im-
portant application case, the same strategies can be employed in more general models
(e.g., for zero-inﬂated, censored, or limited responses). In R, functions for covariances
in clustered or panel models have been somewhat scattered or available only for certain
modeling functions, notably the (generalized) linear regression model. In contrast, an
object-oriented approach to “robust” covariance matrix estimation – applicable beyond
lm() and glm() – is available in the sandwich package but has been limited to the case of
cross-section or time series data. Starting with sandwich 2.4.0, this shortcoming has been
corrected: Based on methods for two generic functions (estfun() and bread()), clus-
tered and panel covariances are provided in vcovCL(), vcovPL(), and vcovPC(). More-
over, clustered bootstrap covariances are provided in vcovBS(), using model update()
on bootstrap samples. These are directly applicable to models from packages including
MASS, pscl, countreg, and betareg, among many others. Some empirical illustrations are
provided as well as an assessment of the methods’ performance in a simulation study.
Keywords: clustered data, covariance matrix estimator, object orientation, simulation, R.
1. Introduction
Observations with correlations between objects of the same group/cluster are often referred to
as “cluster-correlated” observations. Each cluster comprises multiple objects that are corre-

<!-- p.2 -->
2
Various Versatile Variances: Object-Oriented Clustered Covariances in R
lated within, but not across, clusters, leading to a nested or hierarchical structure (Galbraith,
Daniel, and Vissel 2010). Ignoring this dependency and pretending observations are indepen-
dent not only across but also within the clusters, still leads to parameter estimates that are
consistent (albeit not eﬃcient) in many situations. However, the observations’ information
will typically be overestimated and hence lead to overstated precision of the parameter esti-
mates and inﬂated type I errors in the corresponding tests (Moulton 1986, 1990). Therefore,
clustered covariances are widely used to account for clustered correlations in the data.
Such clustering eﬀects can emerge both in cross-section and in panel (or longitudinal) data.
Typical examples for clustered cross-section data include ﬁrms within the same industry or
students within the same school or class. In panel data, a common source of clustering is
that observations for the same individual at diﬀerent time points are correlated while the
individuals may be independent (Cameron and Miller 2015).
This paper contributes to the literature particularly in two respects: (1) Most importantly,
we discuss a set of computational tools for the R system for statistical computing (R Core
Team 2020), providing an object-oriented implementation of clustered covariances/standard
errors in the R package sandwich (Zeileis 2004, 2006b, see also http://sandwich.R-Forge.
R-project.org/). Using this infrastructure, sandwich covariances for cross-section or time
series data have been available for models beyond lm() or glm(), e.g., for packages MASS
(Venables and Ripley 2002), pscl/countreg (Zeileis, Kleiber, and Jackman 2008), and betareg
(Cribari-Neto and Zeileis 2010; Grün, Kosmidis, and Zeileis 2012), among many others. How-
ever, corresponding functions for clustered or panel data had not been available in sandwich
but have been somewhat scattered or available only for certain modeling functions. (2) More-
over, we perform a Monte Carlo simulation study for various response distributions with the
aim to assess the performance of clustered standard errors beyond lm() and glm(). This also
includes special cases for which such a ﬁnite-sample assessment has not yet been carried out
in the literature (to the best of our knowledge).
The rest of this manuscript is structured as follows: Section 2 discusses the idea of clustered
covariances and reviews existing R packages for sandwich as well as clustered covariances.
Section 3 deals with the theory behind sandwich covariances, especially with respect to clus-
tered covariances for cross-sectional and longitudinal data, clustered data, as well as panel
data. Section 4 then takes a look behind the scenes of the new object-oriented R implementa-
tion for clustered covariances, Section 5 gives an empirical illustration based on data provided
from Petersen (2009) and Aghion, Van Reenen, and Zingales (2013). The simulation setup
and results are discussed in Section 6.
2. Overview
In the statistics as well as in the econometrics literature a variety of strategies are popular
for dealing with clustered dependencies in regression models. Here we give a a brief overview
of clustered covariances methods, some background information, as well as a discussion of
corresponding software implementations in R and Stata (StataCorp 2019).
2.1. Clustered dependencies in regression models
In the statistics literature, random eﬀects (especially random intercepts) are often introduced
to capture unobserved cluster correlations (e.g., using the lme4 package in R, Bates, Mächler,
