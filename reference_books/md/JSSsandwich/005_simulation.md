# Simulation

Source: Zeileis, Koll & Graham (2020) Various Versatile Variances: An Object-Oriented Implementation of Clustered Covariances in R, Journal of Statistical Software 95(1). PDF pages 20-27. Cite as [JSSsandwich/005_simulation.md p.N].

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

<!-- p.21 -->
Journal of Statistical Software
21
such as basic sandwich covariances (without clustering), mixed-eﬀects models with a random
intercept, or generalized estimating equations with an exchangeable correlation structure.
Linear predictor
Following Harden (2011) the linear predictor considered for the simulation is composed of
three regressors that are either correlated with the clustering, clustered, or uncorrelated. The
correlation of the ﬁrst type of regressor is controlled by separate parameter ρx. Thus, in
the terminology of Abadie et al. (2017), the parameter ρ above controls the correlation in
the sampling process while the parameter ρx controls the extent of the clustering in the
“treatment” assignment.
More formally, the model equation is given by
h(µi,g) = β0 + β1 · x1,i,g + β2 · x2,g + β3 · x3,i,g,
(25)
where µi,g is the expectation of the response for observation i within cluster g and the link
function h(·) depends on the model type. The regressor variables are all drawn from standard
normal distributions but at diﬀerent levels (cluster vs. individual observation).
x1,i,g
∼
ρx · Ng(0, 1) + (1 −ρx) · Ni,g(0, 1)
(26)
x2,g
∼
Ng(0, 1)
(27)
x3,i,g
∼
Ni,g(0, 1)
(28)
Regressor x1,i,g is composed of a linear combination of a random draw at cluster level (Ng)
and a random draw at individual level (Ni,g) while regressors x2,g and x3,i,g are drawn only at
cluster and individual level, respectively. Emphasis is given to the investigation of regressor
x1,i,g with correlation (default: ρx = 0.25) which is probably the most common in practice.
Furthermore, by considering the extremes ρx = 1 and ρx = 0 the properties of x1,i,g coincide
with those of x2,g and x3,i,g, respectively.
The vector of coeﬃcients β = (β0, β1, β2, β3)⊤is ﬁxed to either one of
β
=
(0, 0.85, 0.5, 0.7)⊤
(29)
β
=
(0, 0.85, 0, 0)⊤
(30)
which have been selected based on Harden (2011).
Response distributions
The response distributions encompass Gaussian (gaussian, with identity link) as the standard
classical scenario as well as binary (binomial, with a size of one and a logit link) and Poisson
(poisson, with log link) from the GLM exponential family. To move beyond the GLM, we
also consider the beta (betareg, with logit link and ﬁxed precision parameter φ = 10), zero-
truncated Poisson (zerotrunc, with log link), and zero-inﬂated Poisson (zeroinfl, with log
link and ﬁxed inﬂation probability π = 0.3) distributions.
Sandwich covariances
The types of covariances being compared include “standard” covariances (standard, with-
out considering any heteroscedasticity or clustering/correlations), basic sandwich covariances

<!-- p.22 -->
22
Various Versatile Variances: Object-Oriented Clustered Covariances in R
Label
Model
Object
Variance-covariance matrix
CL-0
(g)lm
m
vcovCL(m, cluster = id, type = "HC0")
CL-1
(g)lm
m
vcovCL(m, cluster = id, type = "HC1")
CL-2
(g)lm
m
vcovCL(m, cluster = id, type = "HC2")
CL-3
(g)lm
m
vcovCL(m, cluster = id, type = "HC3")
PL
(g)lm
m
vcovPL(m, cluster = id, adjust = FALSE)
PC
(g)lm
m
vcovPC(m, cluster = id, order.by = round)
standard
(g)lm
m
vcov(m)
basic
(g)lm
m
sandwich(m)
random
(g)lmer
m_re
vcov(m_re)
gee
geeglm
m_gee
m_gee$geese$vbeta
Table 1: Covariance matrices for responses from the exponential family in ‘simulation.R’.
(basic, without clustering), Driscoll and Kraay panel covariances (PL), Beck and Katz panel-
corrected covariances (PC), and clustered covariances with HC0–HC3 adjustment (CL-0–
CL-3). As further references, covariances from a clustered bootstrap (BS), a mixed-eﬀects
model with random intercept (random), and a GEE with exchangeable correlation structure
(gee) are assessed.
Outcome measure
In order to assess the validity of statistical inference based on clustered covariances, the
empirical coverage rate of the 95% Wald conﬁdence intervals (from 10,000 replications) is
the outcome measure of interest. If standard errors are estimated accurately, the empirical
coverage should match the nominal rate of 0.95. And empirical coverages falling short of 0.95
are typically due to underestimated standard errors and would lead to inﬂated type I errors
in partial Wald tests of the coeﬃcients.
Simulation code
The supplementary R script ‘simulation.R’ comprises the simulation code for the data gen-
erating process described above and includes functions dgp(), fit(), and sim().
While
dgp() speciﬁes the data generating process and generates a data frame with (up to) three
regressors x1, x2, x3 as well as cluster dimensions id and round, fit() is responsible for the
model estimation as well as computation of the covariance matrix estimate and the empirical
coverage. The function sim() sets up all factorial combinations of the speciﬁed scenarios and
loops over the ﬁts for each scenario (using multiple cores for parallelization).
Table 1 shows how the diﬀerent types of covariances are calculated for responses from the
exponential family. A pooled or marginal model (m), a random eﬀects model (m_re, using
lme4, Bates et al. 2015), and a GEE with an exchangeable correlation structure (m_gee,
using geepack, Halekoh et al. 2005) are ﬁtted. For the other (non-GLM) responses, the func-
tions betareg() (from betareg, Cribari-Neto and Zeileis 2010), zerotrunc() (from countreg,
Zeileis and Kleiber 2020), and zeroinfl() (from pscl/countreg, Zeileis et al. 2008) are used.
6.2. Results
Based on the design discussed above, the simulation study investigates the performance of

<!-- p.23 -->
Journal of Statistical Software
23
ρ
Empirical coverage
0.2
0.4
0.6
0.8
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
x1
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
x2
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
x3
CL−0
PL
PC
BS
standard
basic
random
gee
G
G
G
G
Figure 1: Experiment I. Gaussian response with G = 100 (balanced) clusters of 5 observations
each. Regressor x1 is correlated (ρx = 0.25), x2 clustered, and x3 uncorrelated. The coverage
(from 10,000 replications) is plotted on the y-axis against the cluster correlation ρ of the
response distribution (from a Gaussian copula) on the x-axis. The horizontal reference line
indicates the nominal coverage of 0.95.
clustered covariances for the following settings.
• Experiment I: Diﬀerent types of regressors for a Gaussian response distribution.
• Experiment II: Diﬀerent GLM response distributions.
• Experiment III: Response distributions beyond the GLM.
• Experiment IV: GLMs with HC0–HC3 bias corrections.
Experiment I
Figure 1 shows the results from Experiment I and plots the empirical coverage probabilities
(from 10,000 replications) on the y-axis for the coeﬃcients of the correlated regressor x1, the
clustered regressor x2, and the uncorrelated regressor x3 against the cluster correlation ρ on
the y-axis.
While for the uncorrelated regressor x3 all methods – except the Driscoll and Kraay PL
estimator – perform well and yield satisfactory coverage rates, the picture is diﬀerent for
the correlated and clustered regressors x1 and x2. With increasing cluster correlation ρ the
performance deteriorates for those methods that either do not account for the clustering at
all (i.e., “standard” covariance and basic sandwich covariance) or that treat the data as panel
data (i.e., PL and PC).
The reason for the poor performance of the panel data covariances is the low number of
5 observations per cluster. This has already been documented in the literature: In a Monte-
Carlo study, Driscoll and Kraay (1998) use a minimum of 20–25 observations per cluster

<!-- p.24 -->
24
Various Versatile Variances: Object-Oriented Clustered Covariances in R
ρ
Empirical coverage
0.6
0.7
0.8
0.9
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
gaussian
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
binomial(logit)
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
poisson
CL−0
PL
PC
BS
standard
basic
random
gee
G
G
G
G
Figure 2: Experiment II. Exponential family response distributions with G = 100 (balanced)
clusters of 5 observations each. The only regressor x1 is correlated (ρx = 0.25). The coverage
(from 10,000 replications) is plotted on the y-axis against the cluster correlation ρ of the
response distribution (from a Gaussian copula) on the x-axis. The horizontal reference line
indicates the nominal coverage of 0.95.
and Hoechle (2007) notes that the PC estimator can be quite imprecise if the cross-sectional
dimension is large compared to the time dimension. As shown in Appendix A, the performance
improves if an exponentially decaying AR(1) correlation structure is employed instead of the
exchangeable structure and if the number of observations per cluster increases.
As the eﬀects of regressor x1 are in between the eﬀects of the clustered regressor x2 and the
uncorrelated regressor x3, the following simulation experiments focus on the situation with a
single correlated regressor x1.
Experiment II
Figure 2 illustrates the results from Experiment II. The settings are mostly analogous to
Experiment I with two important diﬀerences: (1) GLMs with Gaussian/binomial/Poisson
response distribution are used. (2) There is only one regressor (x1, correlated with ρx = 0.25).
Overall, the results for binomial and Poisson response are very similar to the Gaussian case
in Experiment I. Thus, this conﬁrms that clustered covariances also work well with GLMs.
The only major diﬀerence between the linear Gaussian and nonlinear binomial/Poisson cases
is the performance of the mixed-eﬀects models with random intercept. While in linear models
the marginal (or “population-averaged”) approach employed with clustered covariances leads
to analogous models compared to mixed-eﬀects models, this is not the case in nonlinear
models. With nonlinear links, mixed-eﬀects models correspond to “conditional” rather than
“marginal” models and for obtaining marginal expectations the random eﬀects have to be
integrated out (see Molenberghs, Kenward, Verbeke, Iddi, and Efendi 2013; Fitzmaurice 2014).
Consequently, ﬁxed eﬀects have to be interpreted diﬀerently and their conﬁdence intervals do
not contain the population-averaged eﬀects, thus leading to the results in Experiment II.

<!-- p.25 -->
Journal of Statistical Software
25
ρ
Empirical coverage
0.85
0.90
0.95
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
G
G
G
G
betareg
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
G
G
G
G
zeroinfl
0
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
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
G
G
G
G
G
G
G
G
zerotrunc
CL−0
BS
standard
basic
G
G
Figure 3: Experiment III. Response distributions beyond the GLM (beta regression, zero-
truncated Poisson, and zero-inﬂated Poisson) with G = 100 (balanced) clusters of 5 obser-
vations each. The only regressor x1 is correlated (ρx = 0.25). The coverage (from 10,000
replications for basic/standard/CL-0 and 1,000 replications for BS) is plotted on the y-axis
against the cluster correlation ρ of the response distribution (from a Gaussian copula) on the
x-axis. The horizontal reference line indicates the nominal coverage of 0.95.
Experiment III
Figure 3 shows the outcome of Experiment III whose settings are similar to the previous Ex-
periment I. But now more general response distributions beyond the classic GLM framework
are employed, revealing that the clustered covariances from vcovCL() indeed also work well
in this setup. Again, the performance of the non-clustered covariances deteriorates with in-
creasing cluster correlation. For the zero-truncated and zero-inﬂated Poisson distribution the
empirical coverage rate is slightly lower than 0.95. However, given that this does not depend
on the extent of the correlation ρ this is more likely due to the quality of the normal approx-
imation in the Wald conﬁdence interval. The clustered bootstrap covariance (BS) performs
similarly to the clustered HC0 covariance but is computationally much more demanding due
to the need for resampling and reﬁtting the model (here with R = 250 bootstrap samples).
Experiment IV
Figure 4 depicts the ﬁndings of Experiment IV. The y-axis represents again the empirical
coverage from 10,000 replications, but in contrast to the other simulation experiments, the
number of clusters G is plotted on the x-axis, ranging from 10 to 250 clusters. Gaussian,
binomial and Poisson responses are compared with each other, with the focus on clustered
standard errors with HC0–HC3 types of bias correction. (Recall that HC2 and HC3 require
block-wise components of the full hat matrix and hence are at the moment only available for
lm() and glm() ﬁts, see Section 4.1.) Furthermore, clustered bootstrap standard errors are
included for comparison (using R = 250 bootstrap samples).
In most cases, all of the standard errors are underestimated for G = 10 clusters (except

<!-- p.26 -->
26
Various Versatile Variances: Object-Oriented Clustered Covariances in R
G
Empirical coverage
0.90
0.92
0.94
0.96
10
50
100
150
200
250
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
G
G
G
G
G
G
gaussian
10
50
100
150
200
250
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
G
G
G
G
G
G
binomial(logit)
10
50
100
150
200
250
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
G
G
G
G
G
G
poisson
CL−0
CL−1
CL−2
CL−3
BS
G
G
G
G
G
Figure 4: Experiment IV. Exponential family response distributions with cluster correlation
ρ = 0.25 (from a Gaussian copula). The only regressor x1 is correlated (ρx = 0.25). The
coverage (from 10,000 replications) on the y-axis for diﬀerent types of bias adjustment (HC0–
HC3 and bootstrap) is plotted against the number of clusters G on the x-axis. The number
of clusters increases with G = 10, 50, . . . , 250 while the number of observations per cluster is
ﬁxed at 5. The horizontal reference line indicates the nominal coverage of 0.95.
clustered standard errors with HC3 bias correction for the binomial and Poisson response). As
found in previous studies for clustered HC0/HC1 covariances (Arceneaux and Nickerson 2009;
Petersen 2009; Harden 2011; Cameron and Miller 2015; Pustejovsky and Tipton 2018, among
others), the larger the number of clusters G, the better the coverage and the less standard
errors are underestimated. In our study about 50–100 clusters are enough for suﬃciently
accurate coverage rates using clustered standard errors without a bias correction (CL-0 in the
ﬁgure), which is consistent with other authors’ ﬁndings.
Additionally, it can be observed that the higher the number of clusters, the less the diﬀerent
types of HC bias correction diﬀer. However, for a small number of clusters, the HC3 correction
works best, followed by HC2, HC1 and HC0. This is also consistent with the ﬁndings for
cross-sectional data, e.g., Long and Ervin (2000) suggest to use HC3 in the linear model for
small samples with fewer than 250 observations. Moreover, bootstrap covariances perform
somewhat better than HC0/HC1 for a small number of clusters. However, Pustejovsky and
Tipton (2018) have argued that HC3 bias corrections for clustered covariances (CL-3 in the
ﬁgure, sometimes referred to “CR3” or “CR3VE”) tend to over-correct for small G, and
recommend HC2 bias corrections (“CR2”, CL-2 in the ﬁgure) and t tests using degrees of
freedom calculated similar to Satterthwaite (1946). While Experiment IV ﬁnds that HC3
adjustments slightly over-correct for G = 10 in binomial models, overall, our ﬁndings are not
consistent with the suggestion that HC3 is overly aggressive in correcting small G bias in
clustered standard errors.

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
