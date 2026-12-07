# Introduction

Source: van Buuren & Groothuis-Oudshoorn (2011) mice: Multivariate Imputation by Chained Equations in R, Journal of Statistical Software 45(3). PDF pages 1-4. Cite as [JSSmice/000_introduction.md p.N].

<!-- p.1 -->
JSS
Journal of Statistical Software
December 2011, Volume 45, Issue 3.
http://www.jstatsoft.org/
mice: Multivariate Imputation by Chained
Equations in R
Stef van Buuren
TNO
Karin Groothuis-Oudshoorn
University of Twente
Abstract
The R package mice imputes incomplete multivariate data by chained equations. The
software mice 1.0 appeared in the year 2000 as an S-PLUS library, and in 2001 as an
R package. mice 1.0 introduced predictor selection, passive imputation and automatic
pooling. This article documents mice 2.9, which extends the functionality of mice 1.0
in several ways. In mice 2.9, the analysis of imputed data is made completely general,
whereas the range of models under which pooling works is substantially extended. mice 2.9
adds new functionality for imputing multilevel data, automatic predictor selection, data
handling, post-processing imputed values, specialized pooling routines, model selection
tools, and diagnostic graphs. Imputation of categorical data is improved in order to bypass
problems caused by perfect prediction. Special attention is paid to transformations, sum
scores, indices and interactions using passive imputation, and to the proper setup of
the predictor matrix. mice 2.9 can be downloaded from the Comprehensive R Archive
Network. This article provides a hands-on, stepwise approach to solve applied incomplete
data problems.
Keywords: MICE, multiple imputation, chained equations, fully conditional speciﬁcation,
Gibbs sampler, predictor selection, passive imputation, R.
1. Introduction
Multiple imputation (Rubin 1987, 1996) is the method of choice for complex incomplete data
problems. Missing data that occur in more than one variable presents a special challenge.
Two general approaches for imputing multivariate data have emerged: joint modeling (JM)
and fully conditional speciﬁcation (FCS), also known as multivariate imputation by chained
equations (MICE). Schafer (1997) developed various JM techniques for imputation under the
multivariate normal, the log-linear, and the general location model. JM involves specifying a
multivariate distribution for the missing data, and drawing imputation from their conditional

<!-- p.2 -->
2
mice: Multivariate Imputation by Chained Equations in R
distributions by Markov chain Monte Carlo (MCMC) techniques. This methodology is attrac-
tive if the multivariate distribution is a reasonable description of the data. FCS speciﬁes the
multivariate imputation model on a variable-by-variable basis by a set of conditional densities,
one for each incomplete variable. Starting from an initial imputation, FCS draws imputations
by iterating over the conditional densities. A low number of iterations (say 10–20) is often
suﬃcient. FCS is attractive as an alternative to JM in cases where no suitable multivariate
distribution can be found. The basic idea of FCS is already quite old, and has been proposed
using a variety of names: stochastic relaxation (Kennickell 1991), variable-by-variable im-
putation (Brand 1999), regression switching (van Buuren et al. 1999), sequential regressions
(Raghunathan et al. 2001), ordered pseudo-Gibbs sampler (Heckerman et al. 2001), partially
incompatible MCMC (Rubin 2003), iterated univariate imputation (Gelman 2004), MICE
(van Buuren and Oudshoorn 2000; van Buuren and Groothuis-Oudshoorn 2011) and FCS
(van Buuren 2007).
Software implementations
Several authors have implemented fully conditionally speciﬁed models for imputation. mice 1.0
(van Buuren and Oudshoorn 2000) was released as an S-PLUS library in 2000, and was con-
verted by several users into R (R Development Core Team 2011). IVEware (Raghunathan
et al. 2001) is a SAS-based procedure that was independently developed by Raghunathan and
colleagues. The function aRegImpute in R and S-PLUS is part of the Hmisc package (Harrell
2001). The ice software (Royston 2004, 2005; Royston and White 2011) is a widely used
implementation in Stata. SOLAS 3.0 (Statistical Solutions 2001) is also based on conditional
speciﬁcation, but does not iterate. WinMICE (Jacobusse 2005) is a Windows stand-alone
program for generating imputations under the hierarchical linear model. A recent addition
is the R package mi (Su et al. 2011). Furthermore, FCS is now widely available through
the multiple imputation procedure part of the SPSS 17 Missing Values Analysis add-on
module. See http://www.multiple-imputation.com/ for an overview.
Applications of chained equations
Applications of imputation by chained equations have now appeared in quite diverse ﬁelds:
addiction (Schnoll et al. 2006; MacLeod et al. 2008; Adamczyk and Palmer 2008; Caria et al.
2009; Morgenstern et al. 2009), arthritis and rheumatology (Wolfe et al. 2006; Rahman et al.
2008; van den Hout et al. 2009), atherosclerosis (Tiemeier et al. 2004; van Oijen et al. 2007;
McClelland et al. 2008), cardiovascular system (Ambler et al. 2005; van Buuren et al. 2006a;
Chase et al. 2008; Byrne et al. 2009; Klein et al. 2009), cancer (Clark et al. 2001, 2003; Clark
and Altman 2003; Royston et al. 2004; Barosi et al. 2007; Fernandes et al. 2008; Sharma et al.
2008; McCaul et al. 2008; Huo et al. 2008; Gerestein et al. 2009), epidemiology (Cummings
et al. 2006; Hindorﬀet al. 2008; Mueller et al. 2008; Ton et al. 2009), endocrinology (Rouxel
et al. 2004; Prompers et al. 2008), infectious diseases (Cottrell et al. 2005; Walker et al.
2006; Cottrell et al. 2007; Kekitiinwa et al. 2008; Nash et al. 2008; Sabin et al. 2008; Thein
et al. 2008; Garabed et al. 2008; Michel et al. 2009), genetics (Souverein et al. 2006), health
economics (Briggs et al. 2003; Burton et al. 2007; Klein et al. 2008; Marshall et al. 2009),
obesity and physical activity (Orsini et al. 2008a; Wiles et al. 2008; Orsini et al. 2008b; van
Vlierberghe et al. 2009), pediatrics and child development (Hill et al. 2004; Mumtaz et al.
2007; Deave et al. 2008; Samant et al. 2008; Butler and Heron 2008; Ramchandani et al.
2008; van Wouwe et al. 2009), rehabilitation (van der Hulst et al. 2008), behavior (Veenstra

<!-- p.3 -->
Journal of Statistical Software
3
et al. 2005; Melhem et al. 2007; Horwood et al. 2008; Rubin et al. 2008), quality of care (Sisk
et al. 2006; Roudsari et al. 2007; Ward and Franks 2007; Grote et al. 2007; Roudsari et al.
2008; Grote et al. 2008; Sommer et al. 2009), human reproduction (Smith et al. 2004a,b;
Hille et al. 2005; Alati et al. 2006; O’Callaghan et al. 2006; Hille et al. 2007; Hartog et al.
2008), management sciences (Jensen and Roy 2008), occupational health (Heymans et al.
2007; Brunner et al. 2007; Chamberlain et al. 2008), politics (Tanasoiu and Colonescu 2008),
psychology (Sundell et al. 2008) and sociology (Finke and Adamczyk 2008). All authors use
some form of chained equations to handle the missing data, but the details vary considerably.
The interested reader could check out articles from a familiar application area to see how
multiple imputation is done and reported.
Features
This paper describes the R package mice 2.9 for multiple imputation: generating multiple
imputation, analyzing imputed data, and for pooling analysis results. Speciﬁc features of the
software are:
 Columnwise speciﬁcation of the imputation model (Section 3.2).
 Arbitrary patterns of missing data (Section 6.2).
 Passive imputation (Section 3.4).
 Subset selection of predictors (Section 3.3).
 Support of arbitrary complete-data methods (Section 5.1).
 Support pooling various types of statistics (Section 5.3).
 Diagnostics of imputations (Section 4.5).
 Callable user-written imputation functions (Section 6.1).
Package mice 2.9 replaces version mice 1.21, but is compatible with previous versions. This
document replaces the original manual (van Buuren and Oudshoorn 2000). The mice 2.9
package extends mice 1.0 in several ways. New features in mice 2.9 include:
 quickpred() for automatic generation of the predictor matrix (Section 3.3).
 mice.impute.2L.norm() for imputing multilevel data (Section 3.3).
 Stable imputation of categorical data (Section 4.4).
 Post-processing imputations through the post argument (Section 3.5).
 with.mids() for general data analysis on imputed data (Section 5.1).
 pool.scalar() and pool.r.squared() for specialized pooling (Section 5.3).
 pool.compare() for model testing on imputed data (Section 5.3).
 cbind.mids(), rbind.mids() and ibind() for combining imputed data (see help ﬁle
of these functions).

<!-- p.4 -->
4
mice: Multivariate Imputation by Chained Equations in R
Furthermore, this document introduces a new strategy to specify the predictor matrix in
conjunction with passive imputation.
The amount and scope of example code has been
expanded considerably.
All programming code used in this paper is available in the ﬁle
v45i03.R along with the manuscript and as doc/JSScode.R in the mice package.
The intended audience of this paper consists of applied researchers who want to address prob-
lems caused by missing data by multiple imputation. The text assumes basic familiarity with
R. The document contains hands-on analysis using the mice package. We do not discuss prob-
lems of incomplete data in general. We refer to the excellent books by Little and Rubin (2002)
and Schafer (1997). Theory and applications of multiple imputation have been developed in
Rubin (1987) and Rubin (1996). van Buuren (2012) introduces multiple imputation from an
applied perspective.
Package mice 2.9 was written in pure R using old-style S3 classes and methods. mice 2.9 was
written and tested in R 2.12.2. The package has a simple architecture, is highly modular, and
allows easy access to all program code from within the R environment.
2. General framework
To the uninitiated, multiple imputation is a bewildering technique that diﬀers substantially
from conventional statistical approaches.
As a result, the ﬁrst-time user may get lost in
a labyrinth of imputation models, missing data mechanisms, multiple versions of the data,
pooling, and so on. This section describes a modular approach to multiple imputation that
forms the basis of the architecture of mice. The philosophy behind the MICE methodology is
that multiple imputation is best done as a sequence of small steps, each of which may require
diagnostic checking. Our hope is that the framework will aid the user to map out the steps
needed in practical applications.
2.1. Notation
Let Yj with (j = 1, . . . , p) be one of p incomplete variables, where Y = (Y1, . . . , Yp). The
observed and missing parts of Yj are denoted by Y obs
j
and Y mis
j
, respectively, so Y obs =
(Y obs
1
, . . . , Y obs
p
) and Y mis = (Y mis
1
, . . . , Y mis
p
) stand for the observed and missing data in Y .
The number of imputation is equal to m ≥1. The hth imputed data sets is denoted as Y (h)
where h = 1, . . . , m. Let Y−j = (Y1, . . . , Yj−1, Yj+1, . . . , Yp) denote the collection of the p −1
variables in Y except Yj. Let Q denote the quantity of scientiﬁc interest (e.g., a regression
coeﬃcient). In practice, Q is often a multivariate vector. More generally, Q encompasses any
model of scientiﬁc interest.
2.2. Modular approach to multiple imputation
Figure 1 illustrates the three main steps in multiple imputation: imputation, analysis and
pooling. The software stores the results of each step in a speciﬁc class: mids, mira and mipo.
We now explain each of these in more detail.
The leftmost side of the picture indicates that the analysis starts with an observed, incom-
plete data set Yobs. In general, the problem is that we cannot estimate Q from Yobs without
making unrealistic assumptions about the unobserved data. Multiple imputation is a general
framework that several imputed versions of the data by replacing the missing values by plau-
