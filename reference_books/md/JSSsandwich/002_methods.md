# Methods

Source: Zeileis, Koll & Graham (2020) Various Versatile Variances: An Object-Oriented Implementation of Clustered Covariances in R, Journal of Statistical Software 95(1). PDF pages 5-11. Cite as [JSSsandwich/002_methods.md p.N].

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

<!-- p.6 -->
6
Various Versatile Variances: Object-Oriented Clustered Covariances in R
meat matrix M(θ) between two slices of bread B(θ):
S(θ)
=
B(θ) · M(θ) · B(θ)
(1)
B(θ)
=

E

−∂ψ(y, x, θ)
∂θ
−1
(2)
M(θ)
=
VAR[ψ(y, x, θ)].
(3)
An estimating function
ψ(y, x, θ)
=
∂Ψ(y, x, θ)
∂θ
(4)
is deﬁned as the derivative of an objective function Ψ(y, x, θ), typically the log-likelihood,
with respect to the parameter vector θ. Thus, an empirical estimating (or score) function
evaluates an estimating function at the observed data and the estimated parameters such
that an n × k matrix is obtained (Zeileis 2006b):




ψ(y1, x1, ˆθ)⊤
...
ψ(yn, xn, ˆθ)⊤



.
(5)
The estimate ˆB for the bread is based on second derivatives, i.e., the empirical version of the
inverse Hessian
ˆB
=
 
1
n
n
X
i=1
−∂ψ(yi, xi, θ)
∂θ

θ=ˆθ
!−1
,
(6)
whereas ˆ
M, ˆ
MHAC, ˆ
MHC compute outer product, HAC and HC estimators for the meat, re-
spectively,
ˆ
M
=
1
n
n
X
i=1
ψ(yi, xi, ˆθ)ψ(yi, xi, ˆθ)⊤
(7)
ˆ
MHAC
=
1
n
n
X
i,j=1
w|i−j| ψ(yi, xi, ˆθ)ψ(yj, xj, ˆθ)⊤
(8)
ˆ
MHC
=
1
nX⊤




ω(r(y1, x⊤
1 ˆθ))
· · ·
0
...
...
...
0
· · ·
ω(r(yn, x⊤
n ˆθ))



X.
(9)
The outer product estimator in Equation 7 corresponds to the basic sandwich estimator
(Eicker 1963; Huber 1967; White 1980). w|i−j| in Equation 8 is a vector of weights (Zeileis
2004). In Equation 9, functions ω(·) derive estimates of the variance of the empirical working
residuals r(y1, x⊤
1 ˆθ), . . . , r(yn, x⊤
n ˆθ) and may also depend on hat values as well as degrees of
freedom (Zeileis 2006b). To obtain the HC type estimator in Equation 9 it is necessary that
the score can be factorized into empirical working residuals times the regressor vector.
ψ(yi, xi, ˆθ) = r(yi, x⊤
i ˆθ) · xi
(10)
This is, however, only possible in situations where the parameter of the response distribution
depends on a single linear predictor (possibly through a link function).

<!-- p.7 -->
Journal of Statistical Software
7
The building blocks for the calculation of the sandwich are provided by the sandwich package,
where the sandwich() function calculates an estimator of the sandwich S(θ) (see Equation 1)
by multiplying estimators for the meat (from Equation 3) between two slices of bread (from
Equation 2). A natural idea for an object-oriented implementation of these estimators is to
provide common building blocks, namely a simple bread() extractor that computes ˆB from
Equation 6 and an estfun() extractor that returns the empirical estimating functions from
Equation 5. On top of these extractors a number of meat estimators can be deﬁned: meat()
for ˆ
M from Equation 7, meatHAC() for ˆ
MHAC from Equation 8, and meatHC() for ˆ
MHC from
Equation 9, respectively. In addition to the estfun() method a model.matrix() method is
needed in meatHC() for the decomposition of the scores into empirical working residuals and
regressor matrix.
3.2. Clustered covariances
For clustered observations, similar ideas as above can be employed but the data has more
structure that needs to be incorporated into the meat estimators. Speciﬁcally, for one-way
clustering there is not simply an observation i from 1, . . . , n observations but an observation
(i, g) from 1, . . . , ng observations within cluster/group g (with g = 1, . . . , G and n = n1+· · ·+
nG). As only the G groups can be assumed to be independent while there might be correlation
withing the cluster/group, the empirical estimation function is summed up within each group
prior to computing meat estimators. Thus, the core idea of many clustered covariances is
to replace Equation 5 with the following equation and then proceeding “as usual” in the
computation of meat estimators afterwards:









n1
X
i=1
ψ(yi,1, xi,1, ˆθ)⊤
...
nG
X
i=1
ψ(yi,G, xi,G, ˆθ)⊤









=









ψ(y1,1, x1,1, ˆθ)⊤+ · · · + ψ(yn1,1, xn1,1, ˆθ)⊤
...
ψ(y1,G, x1,G, ˆθ)⊤+ · · · + ψ(ynG,G, xnG,G, ˆθ)⊤









.
(11)
The basic meat estimator based on the outer product from Equation 7 then becomes:
ˆ
MCL = 1
n
G
X
g=1
 ng
X
i=1
ψ(yi,g, xi,g, ˆθ)
 ng
X
i=1
ψ(yi,g, xi,g, ˆθ)
⊤
.
(12)
In the case where an observation is its own cluster, the clustered ˆ
MCL corresponds to the
basic ˆ
M.
The new function meatCL() in the sandwich package implements this basic trick along with
several types of bias correction and the possibility for multi-way instead of one-way clustering.
Types of bias correction
The clustered covariance estimator controls for both heteroscedasticity across as well as within
clusters, assuming that in addition to the number of observations n the number of clusters G
also approaches inﬁnity (Cameron, Gelbach, and Miller 2008; Cameron and Miller 2015). Al-
though many publications just refer to “the” clustered standard errors, there is a surprisingly
wide variation in clustered covariances, particularly due to diﬀerent ﬂavors of bias corrections.

<!-- p.8 -->
8
Various Versatile Variances: Object-Oriented Clustered Covariances in R
The bias correction factor can be split in two parts, a “cluster bias correction” and an “HC
bias correction”. The cluster bias correction captures the eﬀect of having just a ﬁnite number
of clusters G and it is deﬁned as
G
G −1.
(13)
The HC bias correction can be applied additionally in a manner similar to the corresponding
cross-section data estimators. HC0 to HC3 bias corrections for cluster g are deﬁned as
HC0 :
1
(14)
HC1 :
n
n −k
(15)
HC2 :
G −1
G
· (Ing −Hgg)−1
(16)
HC3 :
G −1
G
· (Ing −Hgg)−2,
(17)
where n is the number of observations and k is the number of estimated parameters, Ing is an
identity matrix of size ng, Hgg is the block from the hat matrix H that pertains to cluster g.
In case of a linear model, the hat (or projection) matrix is deﬁned as H = X(X⊤X)−1X⊤,
with model matrix X. A generalized hat matrix is available for generalized linear models
(GLMs, see Equation 12.3 in McCullagh and Nelder 1989). To apply these factors to ˆ
MCL
(Equation 12), their square root has to be applied to each of the ψ factors in the outer product
(see Cameron and Miller 2015, Section VI.B for the linear regression case).
Thus, it is completely straightforward to incorporate the scalar factors for HC0 and HC1.
However, the cluster generalizations of HC2 and HC3 (due to Kauermann and Carroll 2001;
Bell and McCaﬀrey 2002) require some more work. More precisely, the square root of the
correction factors from Equations 16 and 17 has to be applied to the (working) residuals prior
to computing the clustered meat matrix. Thus, the empirical working residuals r(yg, x⊤
g ˆθ) in
group g are adjusted via
˜r(yg, x⊤
g ˆθ) =
s
G −1
G
· (Ing −Hgg)−α/2 · r(yg, x⊤
g ˆθ)
(18)
with α = 1 for HC2 and α = 2 for HC3, before obtaining the adjusted empirical estimating
functions based on Equation 10 as
˜ψ(yi, xi, ˆθ) = ˜r(yi, x⊤
i ˆθ) · xi.
(19)
Then these adjusted estimating functions can be employed “as usual” to obtain ˆ
MCL. Note
that, by default, adding the cluster adjustment factor G/(G −1) from Equation 13 simply
cancels out the factor (G −1)/G from the HC2/HC3 adjustment factor. Originally, Bell and
McCaﬀrey (2002) recommended to use the factor (G −1)/G for HC3 (i.e., without cluster
adjustment) but not for HC2 (i.e., with cluster adjustment). Here, we handle both cases in
the same way so that both collapse to the traditional HC2/HC3 estimators when G = n (i.e.,
where every observation is its own cluster).
Note that in terms of methods in R, it is not suﬃcient for the clustered HC2/HC3 estimators
to have just estfun() and model.matrix() extractors but an extractor for (blocks of) the
full hat matrix is required as well. Currently, no such extractor method is available in base R

<!-- p.9 -->
Journal of Statistical Software
9
(as hatvalues() just extracts diagH) and hence HC2 and HC3 in meatCL() are just available
for ‘lm’ and ‘glm’ objects.
Two-way and multi-way clustered covariances
Certainly, there can be more than one cluster dimension, as for example observations that are
characterized by housholds within states or companies within industries. Therefore, it can
sometimes be helpful that one-way clustered covariances can be extended to so-called multi-
way clustering as shown by Miglioretti and Heagerty (2007), Thompson (2011) and Cameron
et al. (2011).
Multi-way clustered covariances comprise clustering on 2D −1 dimensional combinations.
Clustering in two dimensions, for example in id and time, gives D = 2, such that the clustered
covariance matrix is composed of 22 −1 = 3 one-way clustered covariance matrices that
have to be added or subtracted, respectively. For two-way clustered covariances with cluster
dimensions id and time, the one-way clustered covariance matrices on id and on time are
added, and the two-way clustered covariance matrix with clusters formed by the intersection
of id and time is subtracted. Additionally, a cluster bias correction
G(·)
G(·)−1 is added, where
G(id) is the number of clusters in cluster dimension id, G(time) is the number of clusters in
cluster dimension time, and G(id∩time) is the number of clusters formed by the intersection
of id and time.
ˆ
MCL
=
G(id)
G(id) −1
ˆ
Mid +
G(time)
G(time) −1
ˆ
Mtime −
G(id ∩time)
G(id ∩time) −1
ˆ
Mid∩time
(20)
The same idea is used for obtaining clustered covariances with more than two clustering di-
mensions: Meat parts with an odd number of cluster dimensions are added, whereas those
with an even number are subtracted. Particularly when there is only one observation in each
intersection of id and time, Petersen (2009), Thompson (2011) and Ma (2014) suggest to sub-
tract the standard sandwich estimator ˆ
M from Equation 7 instead of
G(id∩time)
G(id∩time)−1 ˆ
M(id∩time)
in Equation 20.
3.3. Clustered covariances for panel data
The information in panel data sets is often overstated, as cross-sectional as well as temporal
dependencies may occur (Hoechle 2007). Cameron and Trivedi (2005, p. 702) noticed that
“NT correlated observations have less information than NT independent observations”. For
panel data, the source of dependence in the data is crucial to ﬁnd out what kind of covariance
is optimal (Petersen 2009). In the following, panel Newey-West standard errors as well as
Driscoll and Kraay standard errors are examined (see also Millo 2017, for a unifying view).
To reﬂect that the data are now panel data with a natural time ordering within each group g
(as opposed to variables without a natural ordering, such as individuals, countries, or ﬁrms,
Millo 2017), we change our notation to an index (g, t) for g = 1, . . . , G groups sampled at
t = 1, . . . , ng points in time (with n = n1 + · · · + nG).
Clustered covariances account for the average within-cluster covariance, where a cluster or
group is any set of observations which can be identiﬁed by a variable to “cluster on”. In the
case of panel data, observations are frequently grouped by time and by one or more cross-
sectional variables such as individuals or countries that have been observed repeatedly over
time.

<!-- p.10 -->
10
Various Versatile Variances: Object-Oriented Clustered Covariances in R
Panel Newey-West
Newey and West (1987) proposed a heteroscedasticity and autocorrelation consistent standard
error estimator that is traditionally used for time series data, but can be modiﬁed for use
in panel data (see, for example, Petersen 2009).
A panel Newey-West estimator can be
obtained by setting the cross-sectional as well as the cross-serial correlation to zero (Millo
2017), eﬀectively assuming that each cross-sectional group is a separate, autocorrelated time
series. The meat is composed of
ˆ
MNW
PL
=
1
n
L
X
ℓ=0
wℓ
 nmax
X
t=1
G
X
g=1
ψ(yg,t, xg,t, ˆθ)ψ(yg,t−ℓ, xg,t−ℓ, ˆθ)⊤

.
(21)
Newey and West (1987) employ a Bartlett kernel for obtaining the weights as wℓ= 1−
ℓ
L+1 at
lag ℓup to lag L. As Petersen (2009) noticed, the maximal lag length L in a panel data set is
nmax −1, i.e., one less than the maximum number of time periods per group nmax = maxg ng.
Driscoll and Kraay
Driscoll and Kraay (1998) have adapted the Newey-West approach by using the aggregated
estimating functions at each time point.
This can be shown to be robust to spatial and
temporal dependence of general form, but with the caveat that a long enough time dimension
must be available.
Thus, the idea is again to replace Equation 5 by Equation 11 before computing ˆ
MHAC from
Equation 8. Note, however, that the aggregation is now done across groups g within each
time period t. This yields a panel sandwich estimator where the meat is computed as
ˆ
MPL
=
1
n
L
X
ℓ=0
wℓ
 nmax
X
t=1
 G
X
g=1
ψ(yg,t, xg,t, ˆθ)
 G
X
g=1
ψ(yg,t−ℓ, xg,t−ℓ, ˆθ)
⊤
.
(22)
The weights wℓare usually again the Bartlett weights up to lag L. Note that for L = 0, ˆ
MPL
reduced to ˆ
MCL(time), i.e., the one-way covariance clustered by time. Also, for the special case
that there is just one observation at each time point t, this panel covariance by Driscoll and
Kraay (1998) simply yields the panel Newey-West covariance.
The new function meatPL() in the sandwich package implements this approach analogously
to meatCL(). For the computation of the weights wℓthe same function is employed that
meatHAC() uses.
3.4. Panel-corrected standard errors
Beck and Katz (1995) proposed another form or panel-corrected covariances – typically re-
ferred to as panel-corrected standard errors (PCSE). They are intended for panel data (also
called time-series-cross-section data in this literature) with moderate dimensions of time and
cross-section (Millo 2017).
They are robust against panel heteroscedasticity and contem-
poraneous correlation, with the crucial assumption that contemporaneous correlation across
clusters follows a ﬁxed pattern (Millo 2017; Johnson 2004). Autocorrelation within a cluster
is assumed to be absent.
Hoechle (2007) argues that for the PCSE estimator the ﬁnite sample properties are rather poor
if the cross-sectional dimension is large compared to the time dimension. This is in contrast

<!-- p.11 -->
Journal of Statistical Software
11
to the panel covariance by Driscoll and Kraay (1998) which relies on large-t asymptotics and
is robust to quite general forms of cross-sectional and temporal dependence and is consistent
independently of the cross-sectional dimension.
To emphasize again that both cross section and time ordering are considered, index (g, t) is
employed for the observation from group g = 1, . . . , G at time t = 1, . . . , ng. Here, ng denotes
the last time period observed in cluster g, thus allowing for unbalanced data. In the balanced
case (that we focus on below) ng = T for all groups g so that there are n = G·T observations
overall.
The basic idea for PCSE is to employ the outer product of (working) residuals within each clus-
ter g. Thus, the working residuals are split into T ×1 vectors for each cluster g: r(y1, x⊤
1 ˆθ), . . . ,
r(yG, x⊤
Gˆθ). For balanced data these can be arranged in a T × G matrix,
R
=
[r(y1, x⊤
1 ˆθ)
r(y2, x⊤
2 ˆθ)
. . .
r(yG, x⊤
Gˆθ)],
(23)
and the meat of the panel-corrected covariance matrix can be computed using the Kronecker
product as
ˆ
MPC
=
1
nX⊤
(R⊤R)
T
⊗IT

X.
(24)
The details for the unbalanced case are omitted here for brevity but are discussed in detail
in Bailey and Katz (2011).
The new function meatPC() in the sandwich package implements both the balanced and
unbalanced case. As for meatHC() it is necessary to have a model.matrix() extractor in
addition to the estfun() extractor for splitting up the empirical estimating functions into
residuals and regressor matrix.
4. Software
As conveyed already in Section 3, the sandwich package has been extended along the same
lines it was originally established in Zeileis (2006b). The new clustered and panel covariances
require a new meat*() function that ideally only extracts the estfun() from a ﬁtted model
object. For the full sandwich covariance an accompanying vcov*() function is provided that
couples the meat*() with the bread() estimate extracted from the model object.
The new sandwich covariances vcovCL() for clustered data and vcovPL() for panel data, as
well as vcovPC() for panel-corrected covariances all follow this structure and are introduced
in more detail below.
Model classes which provide the necessary building blocks include ‘lm’, ‘glm’, ‘mlm’, and
‘nls’ from stats (R Core Team 2020), ‘betareg’ from betareg (Cribari-Neto and Zeileis 2010;
Grün et al. 2012), ‘clm’ from ordinal (Christensen 2019), ‘coxph’ and ‘survreg’ from survival
(Therneau 2020), ‘crch’ from crch (Messner, Mayr, and Zeileis 2016), ‘hurdle’ and ‘zeroinfl’
from pscl/countreg (Zeileis et al. 2008), ‘mlogit’ from mlogit (Croissant 2020), and ‘polr’
and ‘rlm’ from MASS (Venables and Ripley 2002). For all of these an estfun() method is
available along with a bread() method (or the default method works). In case the models
are based on a single linear predictor only, they also provide model.matrix() extractors so
that the factorization from Equation 10 into working residuals and regressor matrix can be
easily computed.
