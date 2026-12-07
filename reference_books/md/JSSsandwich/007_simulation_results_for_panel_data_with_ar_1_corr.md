# Simulation results for panel data with AR(1) correlations

Source: Zeileis, Koll & Graham (2020) Various Versatile Variances: An Object-Oriented Implementation of Clustered Covariances in R, Journal of Statistical Software 95(1). PDF pages 34-36. Cite as [JSSsandwich/007_simulation_results_for_panel_data_with_ar_1_corr.md p.N].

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

<!-- p.35 -->
Journal of Statistical Software
35
Observations per cluster
Empirical coverage
0.75
0.80
0.85
0.90
0.95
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
binomial(logit)
G
G
G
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
binomial(logit)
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
binomial(logit)
G
G
G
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
poisson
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
poisson
0.75
0.80
0.85
0.90
0.95
G
G
G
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
poisson
CL−0
PL
PC
G
G
G
Figure 6: Supplementary simulation experiment. Poisson and binomial response with G = 100
(balanced) clusters of 5, 10, 20, or 50 observations each. Regressor x1 is correlated (ρx = 0.25),
x2 clustered, and x3 uncorrelated. An exponentially decaying AR(1) correlation structure
with autoregressive coeﬃcient ρ = 0.25 is used.
The coverage (from 10,000 replications)
is plotted on the y-axis against the number of observations per cluster on the x-axis. The
horizontal reference line indicates the nominal coverage of 0.95.
cluster increases) and the correlation structure is AR(1). However, in case of an exchange-
able correlation structure and correlated/clustered regressors, the coverage even decreases for
longer panels. The reason for this is that the panel covariance estimators are based on the
assumption that correlations are dying out, which is the case for an AR(1) structure, but not
for an exchangeable correlation structure.
Additionally, Figure 6 brings out that the AR(1) ﬁndings are not limited to the Gaussian case
but can be conﬁrmed for binomial and Poisson GLMs as well.

<!-- p.36 -->
36
Various Versatile Variances: Object-Oriented Clustered Covariances in R
Aﬃliation:
Achim Zeileis, Susanne Köll
Department of Statistics
Faculty of Economics and Statistics
Universität Innsbruck
Universitätsstr. 15
6020 Innsbruck, Austria
E-mail: Achim.Zeileis@R-project.org
URL: https://eeecon.uibk.ac.at/~zeileis/
Nathaniel Graham
Division of International Banking and Finance Studies
A.R. Sanchez, Jr. School of Business
Texas A&M International University
5201 University Boulevard
Laredo, Texas 78041, United States of America
E-mail: npgraham1@npgraham1.com
URL: https://sites.google.com/site/npgraham1/
Journal of Statistical Software
http://www.jstatsoft.org/
published by the Foundation for Open Access Statistics
http://www.foastat.org/
October 2020, Volume 95, Issue 1
Submitted: 2017-07-26
doi:10.18637/jss.v095.i01
Accepted: 2019-04-02
