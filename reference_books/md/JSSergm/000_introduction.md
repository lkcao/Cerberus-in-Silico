# Introduction

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 1-3. Cite as [JSSergm/000_introduction.md p.N].

<!-- p.1 -->
JSS
Journal of Statistical Software
February 2008, Volume 24, Issue 3.
http://www.jstatsoft.org/
ergm: A Package to Fit, Simulate and Diagnose
Exponential-Family Models for Networks
David R. Hunter
Penn State University
Mark S. Handcock
University of Washington
Carter T. Butts
University of California, Irvine
Steven M. Goodreau
University of Washington
Martina Morris
University of Washington
Abstract
We describe some of the capabilities of the ergm package and the statistical theory
underlying it. This package contains tools for accomplishing three important, and inter-
related, tasks involving exponential-family random graph models (ERGMs): estimation,
simulation, and goodness of ﬁt. More precisely, ergm has the capability of approximating
a maximum likelihood estimator for an ERGM given a network data set; simulating new
network data sets from a ﬁtted ERGM using Markov chain Monte Carlo; and assessing
how well a ﬁtted ERGM does at capturing characteristics of a particular network data
set.
Keywords: exponential-family random graph model, Markov chain Monte Carlo, maximum
likelihood estimation, p-star model.
1. Introduction
The ergm package for R (R Development Core Team 2007), a cornerstone of the statnet suite
of packages for statistical network analysis, provides tools for modeling networks based on
a well-studied class of models called exponential-family random graph models (ERGMs) or
p-star models (Holland and Leinhardt 1981; Wasserman and Pattison 1996; Robins, Pattison,
Kalish, and Lusher 2007a). In particular, the package allows users to obtain approximate
(or, in some cases, exact) maximum likelihood estimates (MLEs); simulate random networks
from a speciﬁed ERGM; and perform graphical goodness-of-ﬁt checks of the type described
by Hunter, Goodreau, and Handcock (2008). This article describes some of the technical

<!-- p.2 -->
2
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
background and algorithms that drive the ergm package.
1.1. Obtaining ergm
Because the ergm package is part of the statnet suite of packages, it may be obtained and
loaded by loading the statnet suite as described in Goodreau, Handcock, Hunter, Butts,
and Morris (2008a) or at the statnet project Web site at http://statnetproject.org/.
Alternatively, a user may choose to install and load just the ergm package itself in R via
R> install.packages("ergm")
R> library("ergm")
(Throughout this article, R input is represented by italicized typewriter font beginning with
the R> prompt, or the + prompt if it is a continuation of a previous line.) Because the ergm
package depends on the network package (Butts 2008), the lines above will automatically
install (if necessary) and load the network package as well. All of these packages are available
from the Comprehensive R Archive Network (CRAN) at http://CRAN.R-project.org/, and
further information about them may be obtained from the statnet Web site at http://
statnetproject.org/.
1.2. License and citation information
The ergm package is free and open-source, and released under GPL-3 with attribution re-
quirements for the software and its source code. To obtain license information go to http:
//statnetproject.org/attribution/.
Please cite the ergm package when you use it for research that is published or otherwise pub-
licly distributed. Citation information is provided on our Web site at http://statnetproject.
org/citation.shtml, and can be obtained by typing citation("ergm").
1.3. ERGMs in a nutshell
The purpose of ERGMs, in a nutshell, is to describe parsimoniously the local selection forces
that shape the global structure of a network.
To this end, a network dataset, like those
depicted in Figure 1, may be considered like the response in a regression model, where the
predictors are things like “propensity for individuals of the same sex to form partnerships” or
“propensity for individuals to form triangles of partnerships”. In Figure 1(b), for example, it
is evident that the individual nodes appear to cluster in groups of the same numerical labels
(which turn out to be students’ grades, 7 through 12); thus, an ERGM can help us quantify
the strength of this intra-group eﬀect. The information gleaned from use of an ERGM may
then be used to understand a particular phenomenon or to simulate new random realizations
of networks that retain the essential properties of the original. Handcock, Hunter, Butts,
Goodreau, and Morris (2008) say more about the purpose of modeling with ERGMs; yet in
this article, we focus primarily on technical details.
In the remainder of the article, we introduce the two network datasets of Figure 1 that will
be used for illustrative purposes (Section 2), provide a brief technical summary of what an
ERGM is (Section 3), and list a few examples of ERGMs along with numerous references in
which these models are developed more fully (Section 4). Section 5 describes the algorithm

<!-- p.3 -->
Journal of Statistical Software
3
(a)
(b)
7
8
9
10
11
12
Figure 1: The (a) samplike and (b) faux.mesa.high networks described in Section 2. The
values of nodal covariates may be indicated using various colors, shapes, and labels of nodes.
for producing approximate maximum likelihood estimates used by the ergm package, while
Sections 6 and 7 describe the simulation and goodness-of-ﬁt capabilities, respectively, of the
package. The focus of this article is restricted to the technical aspects of modeling using
ERGMs, so it does not provide a proper discussion of the purpose of ERGMs nor how best
to construct ERGMs in practice. There is a large body of literature on these topics, and
the interested reader might turn to the special issue of Social Networks (Robins and Morris
2007), which contains several related articles and which provides extensive lists of references.
Additional aid on the practical use of the statnet suite of packages is given by Goodreau et al.
(2008a) in the form of a short tutorial.
2. Network datasets in ergm
Several network datasets are included with the ergm package. To see a list of them, type:
R> data(package = "ergm")
In this article, we use the samplike and faux.mesa.high networks, depicted in Figure 1,
to illustrate various aspects of the ergm package functionality. To learn more about these
particular datasets, or any of the datasets included with the ergm package, it is possible to
view their corresponding documentation ﬁles by using the help function, or, equivalently, the
question mark, as follows:
R> help("samplike")
R> ? "faux.mesa.high"
In the samplike dataset of Figure 1(a), each node represents a monk within a particular
monastery and a directed edge from one to another indicates that the ﬁrst named the second
as one of the three monks he likes the most, at any of the three distinct time points when the
survey was administered; type help("sampson") for more details. Three groups, identiﬁed
