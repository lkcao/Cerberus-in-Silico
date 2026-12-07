# Illustrations

Source: Zeileis, Koll & Graham (2020) Various Versatile Variances: An Object-Oriented Implementation of Clustered Covariances in R, Journal of Statistical Software 95(1). PDF pages 15-20. Cite as [JSSsandwich/004_illustrations.md p.N].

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

<!-- p.16 -->
16
Various Versatile Variances: Object-Oriented Clustered Covariances in R
model errors that are correlated within clusters. Section 5.2 replicates a variety of clustered
covariances from the R packages multiwayvcov, plm, geepack, and pcse. More speciﬁcally,
one- and two-way clustered standard errors from multiwayvcov are replicated with vcovCL().
Furthermore, one-way clustered standard errors from plm and geepack can also be obtained
by vcovCL(). The Driscoll and Kraay standard errors from plm’s vcovSCC() can also be com-
puted with the new vcovPL(). Finally, panel-corrected standard errors can be estimated by
function vcovPC() from pcse and are benchmarked against the new vcovPC() from sandwich.
5.1. Aghion et al. (2013) and Berger et al. (2017)
Aghion et al. (2013) investigate the eﬀect of institutional owners (these are, for example,
pension funds, insurance companies, etc.) on innovation. The authors use ﬁrm-level panel
data on innovation and institutional ownership from 1991 to 1999 over 803 ﬁrms, with the
data clustered at company as well as industry level. To capture the diﬀering value of patents,
citation-weighted patent counts are used as a proxy for innovation, whereby the authors
weight the patents by the number of future citations. This motivates the use of count data
models.
Aghion et al. (2013) mostly employ Poisson and negative binomial models in a quasi-maximum
likelihood approach and cluster standard errors by either companies or industries. Berger
et al. (2017) argue that zero responses should be treated separately both for statistical and
economic reasons, as there is a diﬀerence in determinants of “ﬁrst innovation” and “continuing
innovation”. Therefore, they employ two-part hurdle models with a binary part that models
the decision to innovate at all, and a count part that models ongoing innovation, respectively.
A basic negative binomial hurdle model is ﬁtted with the hurdle function from the pscl
package (Zeileis et al. 2008) using the Aghion et al. (2013) data provided in the sandwich
package.
R> data("InstInnovation", package = "sandwich")
R> library("pscl")
R> h_innov <- hurdle(
+
cites ~ institutions + log(capital/employment) + log(sales),
+
data = InstInnovation, dist = "negbin")
The partial Wald tests for all coeﬃcients based on clustered standard errors can be obtained
by using coeftest() from lmtest (Zeileis and Hothorn 2002) and setting vcov = vcovCL
and providing the company-level clustering (with a total of 803 clusters) via cluster = ~
company.
R> library("sandwich")
R> library("lmtest")
R> coeftest(h_innov, vcov = vcovCL, cluster = ~ company)
t test of coefficients:
Estimate Std. Error t value Pr(>|t|)
count_(Intercept)
0.49025
0.89445
0.55
0.5836
count_institutions
0.00397
0.00430
0.92
0.3567

<!-- p.17 -->
Journal of Statistical Software
17
count_log(capital/employment)
0.30431
0.15214
2.00
0.0455 *
count_log(sales)
0.38434
0.04999
7.69
1.7e-14 ***
zero_(Intercept)
-0.01007
0.26908
-0.04
0.9701
zero_institutions
0.00658
0.00209
3.15
0.0016 **
zero_log(capital/employment)
-0.17431
0.06481
-2.69
0.0072 **
zero_log(sales)
0.17601
0.02776
6.34
2.5e-10 ***
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
This shows that institutional owners have a small but positive impact in both submodels but
that only the coeﬃcient in the zero hurdle is signiﬁcant.
Below, the need for clustering is brought out through a comparison of clustered standard errors
with “standard” standard errors and basic (cross-section) sandwich standard errors. As an
additional reference, a simple clustered bootstrap covariance can be computed by vcovBS()
(by default with R = 250 bootstrap samples).
R> set.seed(0)
R> vc <- list("standard" = vcov(h_innov), "basic" = sandwich(h_innov),
+
"CL-1" = vcovCL(h_innov, cluster = ~ company),
+
"boot" = vcovBS(h_innov, cluster = ~ company))
R> se <- function(vcov) sapply(vcov, function(x) sqrt(diag(x)))
R> se(vc)
standard
basic
CL-1
boot
count_(Intercept)
0.2249894 0.6034277 0.8944541 0.8667209
count_institutions
0.0016022 0.0024664 0.0043029 0.0041135
count_log(capital/employment) 0.0546614 0.0817540 0.1521416 0.1494889
count_log(sales)
0.0126165 0.0322071 0.0499917 0.0612687
zero_(Intercept)
0.1460246 0.1530406 0.2690844 0.2791141
zero_institutions
0.0013508 0.0013473 0.0020870 0.0020777
zero_log(capital/employment)
0.0333649 0.0358768 0.0648053 0.0666365
zero_log(sales)
0.0164233 0.0165897 0.0277648 0.0295080
This clearly shows that the usual standard errors greatly overstate the precision of the es-
timators and the basic sandwich covariances are able to improve but not fully remedy the
situation. The clustered standard errors are scaled up by factors between about 1.5 and 2,
even compared to the basic sandwich standard errors. Moreover, the clustered and bootstrap
covariances agree very well – thus highlighting the need for clustering – with vcovBS() being
computationally much more demanding than vcovCL() due to the resampling.
5.2. Petersen (2009)
Petersen (2009) provides simulated benchmark data (http://www.kellogg.northwestern.
edu/faculty/petersen/htm/papers/se/test_data.txt) for assessing clustered standard
error estimates in the linear regression model.
This data set contains a dependent vari-
able y and regressor x for 500 firms over 10 years. It is frequently used in illustrations of
clustered covariances (e.g., in multiwayvcov, see Graham et al. 2016) and is also available in
sandwich. The corresponding linear model is ﬁtted with lm().

<!-- p.18 -->
18
Various Versatile Variances: Object-Oriented Clustered Covariances in R
R> data("PetersenCL", package = "sandwich")
R> p_lm <- lm(y ~ x, data = PetersenCL)
One-way clustered standard errors
One-way clustered covariances for linear regression models are available in a number of dif-
ferent R packages. The implementations diﬀer mainly in two aspects: (1) Whether a simple
‘lm’ object can be supplied or (re-)estimation of a dedicated model object is necessary. (2)
Which kind of bias adjustment is done by default (HC type and/or cluster adjustment).
The function cluster.vcov() from multiwayvcov (whose implementation strategy vcovCL()
follows) can use ‘lm’ objects directly and then applies both the HC1 and cluster adjustment
by default. In contrast, plm and geepack both require re-estimation of the model and then
employ HC0 without cluster adjustment by default. In plm, a pooling model needs to be
estimated with plm() and in geepack an independence working model needs to be ﬁtted with
geeglm().
The multiwayvcov results can be replicated as follows.
R> library("multiwayvcov")
R> se(list("sandwich" = vcovCL(p_lm, cluster = ~ firm),
+
"multiwayvcov" = cluster.vcov(p_lm, cluster = ~ firm)))
sandwich multiwayvcov
(Intercept) 0.067013
0.067013
x
0.050596
0.050596
And the plm and geepack results can be replicated with the following code.
(Note that
geepack does not provide a vcov() method for ‘geeglm’ objects, hence the necessary code is
included below.)
R> library("plm")
R> p_plm <- plm(y ~ x, data = PetersenCL, model = "pooling",
+
indexes = c("firm", "year"))
R> library("geepack")
R> vcov.geeglm <- function(object) {
+
vc <- object$geese$vbeta
+
rownames(vc) <- colnames(vc) <- names(coef(object))
+
return(vc)
+
}
R> p_gee <- geeglm(y ~ x, data = PetersenCL, id = PetersenCL$firm,
+
corstr = "independence", family = gaussian)
R> se(list("sandwich" = vcovCL(p_lm, cluster = ~ firm, cadjust = FALSE,
+
type = "HC0"),
+
"plm" = vcovHC(p_plm, cluster = "group"), "geepack" = vcov(p_gee)))
sandwich
plm
geepack
(Intercept) 0.066939 0.066939 0.066939
x
0.050540 0.050540 0.050540

<!-- p.19 -->
Journal of Statistical Software
19
Two-way clustered standard errors
It would also be feasible to cluster the covariances with respect to both dimensions, firm and
year, yielding similar but slightly larger standard errors. Again, vcovCL() from sandwich
can replicate the results of cluster.vcov() from multiwayvcov. Only the default for the
correction proposed by Ma (2014) is diﬀerent.
R> se(list("sandwich" = vcovCL(p_lm, cluster = ~ firm + year, multi0 = TRUE),
+
"multiwayvcov" = cluster.vcov(p_lm, cluster = ~ firm + year)))
sandwich multiwayvcov
(Intercept) 0.065066
0.065066
x
0.053561
0.053561
However, note that the results should be regarded with caution as cluster dimension year has
a total of only 10 clusters. Theory requires that each cluster dimension has many clusters
(Petersen 2009; Cameron et al. 2011; Cameron and Miller 2015).
Driscoll and Kraay standard errors
The Driscoll and Kraay standard errors for panel data are available in vcovSCC() from plm,
defaulting to a HC0-type adjustment. In sandwich the vcovPL() function can be used for
replication, setting adjust = FALSE to match the HC0 (rather than HC1) adjustment.
R> se(list("sandwich" = vcovPL(p_lm, cluster = ~ firm + year,
+
adjust = FALSE), "plm" = vcovSCC(p_plm)))
sandwich
plm
(Intercept) 0.024357 0.024357
x
0.028163 0.028163
Panel-corrected standard errors
Panel-corrected covariances à la Beck and Katz are implemented in the package pcse – pro-
viding the function that is also named vcovPC() – which can handle both balanced and
unbalanced panels. For the balanced Petersen data the two vcovPC() functions from sand-
wich and pcse agree.
R> library("pcse")
R> se(list("sandwich" = sandwich::vcovPC(p_lm, cluster = ~ firm + year),
+
"pcse" = pcse::vcovPC(p_lm, groupN = PetersenCL$firm,
+
groupT = PetersenCL$year)))
sandwich
pcse
(Intercept) 0.022201 0.022201
x
0.025276 0.025276

<!-- p.20 -->
20
Various Versatile Variances: Object-Oriented Clustered Covariances in R
And also when omitting the last year for the ﬁrst ﬁrm to obtain an unbalanced panel, the
pcse results can be replicated. Both strategies for balancing the panel internally (pairwise vs.
casewise) are illustrated in the following.
R> PU <- subset(PetersenCL, !(firm == 1 & year == 10))
R> pu_lm <- lm(y ~ x, data = PU)
and again, panel-corrected standard errors from sandwich are equivalent to those from pcse.
R> se(list("sandwichT" = sandwich::vcovPC(pu_lm, cluster = ~ firm + year,
+
pairwise = TRUE),
+
"pcseT" = pcse::vcovPC(pu_lm, PU$firm, PU$year, pairwise = TRUE),
+
"sandwichF" = sandwich::vcovPC(pu_lm, cluster = ~ firm + year,
+
pairwise = FALSE),
+
"pcseF" = pcse::vcovPC(pu_lm, PU$firm, PU$year, pairwise = FALSE)))
sandwichT
pcseT sandwichF
pcseF
(Intercept)
0.022070 0.022070
0.022603 0.022603
x
0.025338 0.025338
0.025241 0.025241
6. Simulation
For a more systematic analysis, a Monte Carlo simulation is carried out to assess the perfor-
mance of clustered covariances beyond linear and generalized linear models. For the linear
model, there are a number of simulation studies in the literature (including Cameron et al.
2008; Arceneaux and Nickerson 2009; Petersen 2009; Cameron et al. 2011; Harden 2011;
Thompson 2011; Cameron and Miller 2015; Jin 2015), far fewer for generalized linear models
(see, for example, Miglioretti and Heagerty 2007) and, to our knowledge, no larger systematic
comparisons for models beyond. Therefore, we try to ﬁll this gap by starting out with simu-
lations of (generalized) linear models similar to the ones mentioned above and then moving
on to other types of maximum likelihood regression models.
6.1. Simulation design
The main focus of the simulation is to assess the performance of clustered covariances (and
related methods) at varying degrees of correlation within the clusters. The two most impor-
tant parameters to control for this are the cluster correlation ρ, obviously, and the number
of clusters G as bias decreases with increasing number of clusters (Green and Vavreck 2008;
Arceneaux and Nickerson 2009; Harden 2011). More speciﬁcally, the cluster correlation varies
from 0 to 0.9 and the number of clusters G ranges from 10 to 250.
In a ﬁrst step, only balanced clusters with a low number of observations per cluster (5) are
considered. All models are speciﬁed through linear predictors (with up to three regressors)
but with diﬀerent response distributions. A Gaussian copula is employed to introduce the
cluster correlation ρ for the diﬀerent response distributions. The methods considered are
the diﬀerent clustered covariances implemented in sandwich as well as competing methods
