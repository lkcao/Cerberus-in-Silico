# Software

Source: Zeileis, Koll & Graham (2020) Various Versatile Variances: An Object-Oriented Implementation of Clustered Covariances in R, Journal of Statistical Software 95(1). PDF pages 11-15. Cite as [JSSsandwich/003_software.md p.N].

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

<!-- p.12 -->
12
Various Versatile Variances: Object-Oriented Clustered Covariances in R
4.1. Clustered covariances
One-, two-, and multi-way clustered covariances with HC0–HC3 bias correction are imple-
mented in
vcovCL(x, cluster = NULL, type = NULL, sandwich = TRUE, fix = FALSE, ...)
for a ﬁtted-model object x with the underlying meat estimator in
meatCL(x, cluster = NULL, type = NULL, cadjust = TRUE, multi0 = FALSE, ...)
The essential idea is to aggregate the empirical estimating functions within each cluster and
then compute a HC covariance analogous to vcovHC().
The cluster argument allows to supply either one cluster vector or a list (or data frame) of
several cluster variables. If no cluster variable is supplied, each observation is its own cluster
per default. Thus, by default, the clustered covariance estimator collapses to the basic sand-
wich estimator. The cluster speciﬁcation may also be a formula if expand.model.frame(x,
cluster) works for the model object x.
The bias correction is composed of two parts that can be switched on and oﬀseparately:
First, the cluster bias correction from Equation 13 is controlled by cadjust. Second, the HC
bias correction from Equations 14–17 is speciﬁed via type with the default to use "HC1" for
‘lm’ objects and "HC0" otherwise. Moreover, type = "HC2" and "HC3" are only available for
‘lm’ and ‘glm’ objects as they require computation of full blocks of the hat matrix (rather
than just the diagonal elements as in hatvalues()). Hence, the hat matrices of (generalized)
linear models are provided directly in meatCL() and are not object-oriented in the current
implementation.
The multi0 argument is relevant only for multi-way clustered covariances with more than one
clustering dimension. It speciﬁes whether to subtract the basic cross-section HC0 covariance
matrix as the last subtracted matrix in Equation 20 instead of the covariance matrix formed
by the intersection of groups (Petersen 2009; Thompson 2011; Ma 2014).
For consistency with Zeileis (2004), the sandwich argument speciﬁes whether the full sandwich
estimator is computed (default) or only the meat.
Finally, the fix argument speciﬁes whether the covariance matrix should be ﬁxed to be
positive semi-deﬁnite in case it is not. This is achieved by converting any negative eigenvalues
from the eigendecomposition to zero. Cameron et al. (2011) observe that this is most likely
to be necessary in applications with ﬁxed eﬀects, especially when clustering is done over the
same groups as the ﬁxed eﬀects.
4.2. Clustered covariances for panel data
For panel data,
vcovPL(x, cluster = NULL, order.by = NULL, kernel = "Bartlett",
sandwich = TRUE, fix = FALSE, ...)
based on

<!-- p.13 -->
Journal of Statistical Software
13
meatPL(x, cluster = NULL, order.by = NULL, kernel = "Bartlett",
lag = "NW1987", bw = NULL, adjust = TRUE, ...)
computes sandwich covariances for panel data, speciﬁcially including panel Newey and West
(1987) and Driscoll and Kraay (1998). The essential idea is to aggregate the empirical esti-
mating functions within each time period and then compute a HAC covariance analogous to
vcovHAC().
Again, vcovPL() returns the full sandwich if the argument sandwich = TRUE, and fix =
TRUE forces a positive semi-deﬁnite result if necessary.
The cluster argument allows the variable indicating the cluster/group/id variable to be
speciﬁed, while order.by speciﬁes the time variable.
If only one of the two variables is
provided, then it is assumed that observations are ordered within the other variable. And
if neither is provided, only one cluster is used for all observations resulting in the standard
(Newey and West 1987) estimator. Finally, cluster can also be a list or formula with both
variables: the cluster/group/id and the time/ordering variable, respectively. (The formula
speciﬁcation requires again that expand.model.frame(x, cluster) works for the model
object x.)
The weights in the panel sandwich covariance are set up by means of a kernel function along
with a bandwidth bw or the corresponding lag. All kernels described in Andrews (1991)
and implemented in vcovHAC() by Zeileis (2006a) are available, namely truncated, Bartlett,
Parzen, Tukey-Hanning, and quadratic spectral. For the default case of the Bartlett kernel,
the bandwidth bw corresponds to lag + 1 and only one of the two arguments should be
speciﬁed. The lag argument can either be an integer or one of three character speciﬁcations:
"max", "NW1987", or "NW1994". "max" (or equivalently, "P2009" for Petersen 2009) indicates
the maximum lag length T −1, i.e., the number of time periods minus one.
"NW1987"
corresponds to Newey and West (1987), who have shown that their estimator is consistent
if the number of lags increases with time periods T, but with speed less than T 1/4 (see also
Hoechle 2007). "NW1994" sets the lag length to ﬂoor[4 · ( T
100)2/9] (Newey and West 1994).
The adjust argument allows to make a ﬁnite sample adjustment, which amounts to multipli-
cation by n/(n−k), where n is the number of observations, and k is the number of estimated
parameters.
4.3. Panel-corrected covariance
Panel-corrected covariances and panel-corrected standard errors (PCSE) à la Beck and Katz
(1995) are implemented in
vcovPC(x, cluster = NULL, order.by = NULL, pairwise = FALSE,
sandwich = TRUE, fix = FALSE, ...)
based on
meatPC(x,
cluster = NULL, order.by = NULL, pairwise = FALSE,
kronecker = FALSE, ...)
They are usually used for panel data or time-series-cross-section (TSCS) data with a large-
enough time dimension. The arguments sandwich, fix, cluster, and order.by have the
same meaning as in vcovCL() and vcovPL().

<!-- p.14 -->
14
Various Versatile Variances: Object-Oriented Clustered Covariances in R
While estimation in balanced panels is straightforward, there are two alternatives to estimate
the meat for unbalanced panels (Bailey and Katz 2011). For pairwise = TRUE, a pairwise
balanced sample is employed, whereas for pairwise = FALSE, the largest balanced subset of
the panel is used. For details, see Bailey and Katz (2011).
The argument kronecker relates to estimation of the meat and determines whether calcu-
lations are executed with the Kronecker product or element-wise. The former is typically
computationally faster in moderately large data sets while the latter is less memory-intensive
so that it can be applied to larger numbers of observations.
4.4. Further functionality: Bootstrap covariances
As an alternative to the asymptotic approaches to clustered covariances in the functions
vcovCL(), vcovPL(), and vcovPC(), the function vcovBS() provides a bootstrap solution.
Currently, a default method is available as well as a dedicated method for ‘lm’ objects with
more reﬁned bootstrapping options. Both methods take the arguments
vcovBS(x, cluster = NULL, R = 250, ..., fix = FALSE,
use = "pairwise.complete.obs", applyfun = NULL, cores = NULL)
where cluster and fix work the same as in vcovCL(). R is the number of bootstrap repli-
cations and use is passed on to the base cov() function.
The applyfun is an optional
lapply()-style function with arguments function(X, FUN, ...). It is used for reﬁtting the
model to the bootstrap samples. The default is to use the basic lapply() function unless the
cores argument is speciﬁed so that parLapply() (on Windows) or mclapply() (otherwise)
from the base package parallel are used with the desired number of cores.
The default method samples clusters (where each observation is its own cluster by default),
i.e., case-based “xy” (or “pairs”) resampling (see, e.g., Davison and Hinkley 1997).
For
obtaining a covariance matrix estimate it is assumed that an update(x, subset = ...) of
the model with the resampled subset can be obtained, the coef() extracted, and ﬁnally the
covariance computed with cov(). In addition to the arguments listed above, it sends ...
to update(), and it provides an argument start = FALSE. If set to TRUE, the latter leads
essentially to update(x, start = coef(x), subset = ...), i.e., necessitates support for
a start argument in the model’s ﬁtting function in addition to the subset argument. If
available, this may reduce the computational burden of reﬁtting the model.
The ‘glm’ method essentially proceeds in the same way but instead of using update() for
estimating the coeﬃcients on the “xy” bootstrap sample, glm.fit() is used which speeds up
computations somewhat.
Because the “xy” method makes the same assumptions as the asymptotic approach above, its
results approach the asymptotic results as the number of bootstrap replications R becomes
large, assuming the same bias adjustments and small sample corrections are applied – see, e.g.,
Efron (1979) or Mammen (1992) for a discussion of asymptotic convergence in bootstraps.
Bootstrapping will often converge to slightly diﬀerent estimates when the sample size is small
due to a limited number of distinct iterations – for example, there are 126 distinct ways to
resample 5 groups with replacement, but many of them occur only rarely (such as drawing
group 1 ﬁve times); see Webb (2014) for more details.
This makes “xy” bootstraps unnecessary if the desired asymptotic estimator is available and
performs well (vcovCL may not be available if a software package has not implemented the

<!-- p.15 -->
Journal of Statistical Software
15
estfun() function, for example). Bootstrapping also often improves inference when nonlinear
models are applied to smaller samples. However, the “xy” bootstrap is not the only technique
available, and the literature has found a number of alternative bootstrapping approaches
– which make somewhat diﬀerent assumptions – to be useful in practice, even for linear
models applied to large samples.
Hence, the vcovBS() method for ‘lm’ objects provides
several additional bootstrapping types and computes the bootstrapped coeﬃcient estimates
somewhat more eﬃciently using lm.fit() or qr.coef() rather than update(). The default
type, however, is also pair resampling (type = "xy") as in the default method. Alternative
type speciﬁcations are
• "residual". The residual cluster bootstrap resamples the residuals (as above, by clus-
ter) which are subsequently added to the ﬁtted values to obtain the bootstrapped re-
sponse variable. Coeﬃcients can then be estimated using qr.coef(), reusing the QR
decomposition from the original ﬁt. As Cameron et al. (2008) point out, the residual
cluster bootstrap is not well-deﬁned when the clusters are unbalanced as residuals from
one cluster cannot be easily assigned to another cluster with diﬀerent size. Hence a
warning is issued in that case.
• "wild" (or equivalently "wild-rademacher" or "rademacher"). The wild cluster boot-
strap does not actually resample the residuals but instead reforms the dependent vari-
able by multiplying the residual by a randomly drawn value and adding the result to
the ﬁtted value (see Cameron et al. 2008). By default, the factors are drawn from the
Rademacher distribution, i.e., selecting either −1 or 1 with probability 0.5.
• "mammen" (or "wild-mammen"). This draws the wild bootstrap factors as suggested by
Mammen (1993).
• "webb" (or "wild-webb").
This implements the six-point distribution suggested by
Webb (2014), which may improve inference when the number of clusters is small.
• "norm" (or "wild-norm"). The standard normal/Gaussian distribution is used for draw-
ing the wild bootstrap factors.
• User-deﬁned function. This should take a single argument n, the number of random
values to produce, and return a vector of random factors of corresponding length.
5. Illustrations
The main motivation for the new object-oriented implementation of clustered covariances in
sandwich was the applicability to models beyond lm() or glm(). Speciﬁcally when working on
Berger, Stocker, and Zeileis (2017) – an extended replication of Aghion et al. (2013) – clustered
covariances for negative binomial hurdle models were needed to conﬁrm reproducibility. After
doing this “by hand” in Berger et al. (2017), we show in Section 5.1 how the same results can
now be conveniently obtained with the new general vcovCL() framework.
Furthermore, to show that the new sandwich package can also replicate the classic linear
regression results that are currently scattered over various packages, the benchmark data
from Petersen (2009) is considered in Section 5.2.
This focuses on linear regression with
