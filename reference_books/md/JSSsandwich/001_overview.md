# Overview

Source: Zeileis, Koll & Graham (2020) Various Versatile Variances: An Object-Oriented Implementation of Clustered Covariances in R, Journal of Statistical Software 95(1). PDF pages 2-5. Cite as [JSSsandwich/001_overview.md p.N].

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

<!-- p.3 -->
Journal of Statistical Software
3
Bolker, and Walker 2015). Alternatively, generalized estimating equations (GEE) can account
for such correlations by adjusting the model’s scores in the estimation (Liang and Zeger 1986),
also leading naturally to a clustered covariance (e.g., available in the geepack package for R,
Halekoh, Højsgaard, and Yan 2005).
Feasible generalized least squares can be applied in
a similar way and is frequently used in panel data econometrics (e.g., available in the plm
package, Croissant and Millo 2008).
Another approach, widely used in econometrics and the social sciences, is to assume that
the model’s score function was correctly speciﬁed but that only the remaining likelihood
was potentially misspeciﬁed, e.g., due to a lack of independence as in the case of clustered
correlations (see White 1994, for a classic textbook, and Freedman 2006, for a criticial review).
This approach leaves the parameter estimator unchanged and is known by diﬀerent labels in
diﬀerent parts of the literature, e.g., quasi-maximum likelihood (QML), independence working
model, or pooling model in ML, GEE, or panel econometrics jargon, respectively. In all of
these approaches, only the covariance matrix is adjusted in the subsequent inference by using
a sandwich estimator, especially in Wald tests and corresponding conﬁdence intervals.
Important special cases of this QML approach combined with sandwich covariances include:
(1) independent but heteroscedastic observations necessitating heteroscedasticity-consistent
(HC) covariances (see, e.g., Long and Ervin 2000), (2) autocorrelated time series of observa-
tions requiring heteroscedasticity- and autocorrelation-consistent (HAC) covariances (such as
Newey and West 1987; Andrews 1991), and (3) clustered sandwich covariances for clustered
or panel data (see, e.g., Cameron and Miller 2015).
2.2. Clustered covariance methods
In the statistics literature, the basic sandwich estimator has been introduced ﬁrst for cross-
section data with independent but heteroscedastic observations by Eicker (1963) and Huber
(1967) and was later popularized in the econometrics literature by White (1980). Early ref-
erences for sandwich estimators accounting for correlated but homoscedastic observations are
Kloek (1981) and Moulton (1990), assuming a correlation structure equivalent to exchange-
able working correlation introduced by Liang and Zeger (1986) in the more general framework
of GEE. Kiefer (1980) has implemented yet another clustered covariance estimator for panel
data, which is robust to clustering but assumes homoscedasticity (see also Baum, Nichols, and
Schaﬀer 2011). A further generalization allowing for cluster correlations and heteroscedastic-
ity is provided by the independence working model in GEE (Liang and Zeger 1986), naturally
leading to clustered covariances. In econometrics, Arellano (1987) ﬁrst proposed clustered
covariances for the ﬁxed eﬀects estimator in panel models.
Inference with clustered covariances with one or more cluster dimension(s) is examined in
Cameron, Gelbach, and Miller (2011). In a wider context, Cameron and Miller (2015) include
methods in the discussion where not only inference is adjusted but also estimation altered.
This discussion focuses on the “large G” framework where not only the number of observa-
tions n but also the number of clusters G is assumed to approach inﬁnity. An alternative
but less frequently-used asymptotic framework is the “ﬁxed G” setup, where the number of
clusters is assumed to be ﬁxed (see Bester, Conley, and Hansen 2011; Hansen and Lee 2017).
However, as this also requires non-standard (non-normal) inference it cannot be combined
with standard tests in the same modular way as implemented in sandwich and is not pursued
further here.

<!-- p.4 -->
4
Various Versatile Variances: Object-Oriented Clustered Covariances in R
In a recent paper, Abadie, Athey, Imbens, and Wooldridge (2017) survey state-of-the-art
methods for clustered covariances with special focus on treatment eﬀects in economic exper-
iments with possibly multiple cluster dimensions. They emphasize that, in terms of eﬀect
on the covariance estimation, clustering in the treatment assignment is more important than
merely clustering in the sampling. However, if a ﬁxed cluster eﬀect is included in the model,
treatment heterogeneity across clusters is a requirement for clustered covariances to be nec-
essary.
2.3. R packages for sandwich covariances
Various kinds of sandwich covariances have already been implemented in several R packages,
with the linear regression case receiving most attention. But some packages also cover more
general models.
The standard R package for sandwich covariance estimators is the sandwich package (Zeileis
2004, 2006b), which provides an object-oriented implementation for the building blocks of
the sandwich that rely only on a small set of extractor functions (estfun() and bread())
for ﬁtted model objects.
The function sandwich() computes a plain sandwich estimate
(Eicker 1963; Huber 1967; White 1980) from a ﬁtted model object, defaulting to what is
known as HC0 or HC1 in linear regression models. vcovHC() is a wrapper to sandwich()
combined with meatHC() and bread() to compute general HC covariances ranging from HC0
to HC5 (see Zeileis 2004, and the references therein). vcovHAC(), based on sandwich() with
meatHAC() and bread(), computes HAC covariance matrix estimates. Further convenience
interfaces kernHAC() for Andrews’ kernel HAC (Andrews 1991) and NeweyWest() for Newey-
West-style HAC (Newey and West 1987, 1994) are available. However, in versions prior to
2.4.0 of sandwich no similarly object-oriented approach to clustered sandwich covariances was
available.
Another R package that includes heteroscedasticity-consistent covariance estimators (HC0–
HC4), for models produced by lm() only, is the car package (Fox and Weisberg 2019) in
function hccm(). Like vcovHC() from sandwich this is limited to the cross-section case without
clustering, though.
Covariance estimators in car as well as in sandwich are constructed to insert the resulting
covariance matrix estimate in diﬀerent Wald-type inference functions, as confint() from
stats (R Core Team 2020), coeftest() and waldtest() from lmtest (Zeileis and Hothorn
2002), Anova(), Confint(), S(), linearHypothesis(), and deltaMethod() from car (Fox
and Weisberg 2019).
2.4. R packages for clustered covariances
The lack of support for clustered sandwich covariances in standard packages like sandwich or
car has led to a number of diﬀerent implementations scattered over various packages. Typ-
ically, these are tied to either objects from lm() or dedicated model objects ﬁtting certain
(generalized) linear models for clustered or panel data. The list of packages includes: mul-
tiwayvcov (Graham, Arai, and Hagströmer 2016), plm (Croissant and Millo 2008), geepack
(Halekoh et al. 2005), lfe (Gaure 2013), clubSandwich (Pustejovsky and Tipton 2017), and
clusterSEs (Esarey and Menger 2019), among others.
In multiwayvcov, the implementation was object-oriented, in many aspects building on sand-

<!-- p.5 -->
Journal of Statistical Software
5
wich infrastructure. However, certain details assumed ‘lm’ or ‘glm’-like objects. In plm and
lfe several types of sandwich covariances are available for the packages’ functions plm (panel
linear models) and felm (ﬁxed-eﬀect linear models), respectively. The geepack package can
estimate independence working models for ‘glm’-type models, also supporting clustered co-
variances for the resulting ‘geeglm’ objects. Finally, clusterSEs and clubSandwich focus on
the case of ordinary or weighted least squares regression models.
In a nutshell, there is good coverage of clustered covariances for (generalized) linear regression
objects albeit potentially necessitating re-estimating a certain model using a diﬀerent model-
ﬁtting function/package. However, there was no object-oriented implementation for clustered
covariances in R, that enabled plugging in diﬀerent model objects from in principle any class.
Therefore, starting from the implementation in multiwayvcov, a new and object-oriented
implementation was established and integrated in sandwich, allowing application to more
general models, including zero-inﬂated, censored, or limited responses.
2.5. Stata software for clustered covariances
Base Stata as well as contributed extension modules provide implementations for several types
of clustered covariances. One-way clustered covariances are available in base Stata for a wide
range of estimators (e.g., reg, ivreg2, xtreg, among others) by adding the cluster option.
Furthermore, suest provides clustered covariances for seemingly unrelated regression models,
xtpcse supports linear regression with panel-corrected standard errors, and the svy suite of
commands can be employed in the presence of nested multi-level clustering (Nichols and
Schaﬀer 2007).
The contributed Stata module avar (Baum and Schaﬀer 2013) allows to construct the “meat”
matrix of various sandwich covariance estimators, including HAC, one- and two-way clustered,
and panel covariances (à la Kiefer 1980 or Driscoll and Kraay 1998). An alternative imple-
mentation for the latter is available in the contributed Stata module xtscc (Hoechle 2007).
While there is a wide variety of clustered covariances for many regression models in Stata,
it is not always possible to ﬁne-tune the ﬂavor of covariance, e.g., with respect to the ﬁnite
sample adjustment (a common source of confusion and diﬀerences across implementations,
see, e.g., Stack Overﬂow 2014).
3. Methods
To establish the theoretical background of sandwich covariances for clustered as well as panel
data the notation of Zeileis (2006b) is adopted. Here, the conceptual building blocks from
Zeileis (2006b) are brieﬂy repeated and then carried further for clustered covariances.
3.1. Sandwich covariances
Let (yi, xi) for i = 1, . . . , n be data with some distribution controlled by a parameter vector
θ with k dimensions. For a wide range of models the (quasi-)maximum likelihood estimator
ˆθ is governed by a central limit theorem (White 1994) so that ˆθ is approximately normally
distributed with N(θ, n−1S(θ)). Moreover, the covariance matrix is of sandwich type with a
