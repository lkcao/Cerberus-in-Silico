# Goodness of fit

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 21-24. Cite as [JSSergm/006_goodness_of_fit.md p.N].

<!-- p.21 -->
Journal of Statistical Software
21
Figure 3: A randomly generated network according to the ERGM with mutuality and edges
terms, ﬁtted to the samplike dataset.
an ergm or summary statement. Furthermore, both Goodreau et al. (2008a) and Morris et al.
(2008) contain additional examples of the simulate function applied to networks.
7. Goodness of ﬁt
Recent work on the quality of certain ERGMs, in particular work on degeneracy in ERGMs
(Handcock 2003a,b) underscores the following fact: A maximum likelihood estimator ˆθ, while
providing in some sense the best possible model from the particular class of models deﬁned
by Equation 1 for a particular choice of g(y), does not necessarily result in a particularly
good model in a practical sense. It is possible that the model class itself is simply incapable
of producing a probability distribution on Y such that there is a reasonable probability of
obtaining networks that resemble the data yobs.
Yet we must specify what is meant by
“resemble” in this context.
One way in which one network may “resemble” another, particularly in the context of an
ERGM with a particular vector g(y), is that their g(y) vectors may be close together. We
know from the theory of exponential family models (Brown 1986) that a particular ERGM
(1), with θ set equal to the maximum likelihood estimator ˆθ, has the property that
Eˆθg(Y) = g(yobs),
(15)
so that at least we may be assured that the probability mass of the ERGM is centered at

<!-- p.22 -->
22
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
ERGM
(approx)
Fitted
class
MLE
ERGM
exp{θtg(y)}
−→
ˆθ
−→
exp{ˆθ
tg(y)}
↑
↓
yobs
Randomly generated
networks ˜Y1, ˜Y2, ˜Y3, . . .
Figure 4:
The gof function compares features of the observed network, represented at the
left, with the same features of a set of networks simulated according to the MLE model.
g(yobs). Yet this is not suﬃcient to imply that a random Y generated from the ERGM will
“resemble” yobs. It is in fact quite possible that Equation 15 could be achieved essentially
because the MLE model places nearly all of the probability mass on nearly-empty or nearly-
full networks, such that the mean, somewhere in between, is exactly g(yobs).
A striking
example of this phenomenon is given in Section 3 of Handcock et al. (2008) in this volume;
see also Handcock (2003a).
The intuition of the gof function in the ergm package, illustrated by the cartoon of Figure 4,
is to compare the observed yobs with a set of simulated networks ˜Y1, ˜Y2, . . . based on certain
network statistics — which may or may not overlap those of g(y) itself. For instance, the
code below uses four diﬀerent sets of statistics, speciﬁed by the GOF argument, as a basis
for comparison between the faux.mesa.high dataset and a series of 100 randomly generated
networks obtained from the ﬁtted model3.
The interval = 5e+4 argument speciﬁes the
number of MCMC steps (50,000 in scientiﬁc notation) between sampled networks. Because
of the large amount of simulation and compilation of network statistics necessary, the gof
function may take several minutes to run.
R> m3gof <- gof(model3, GOF = ~distance + espartners + degree + triadcensus,
+
verbose = TRUE, interval = 5e+4, seed = 111)
The four sets of statistics used for the comparison are as follows:
 The geodesic distance distribution: The proportion of pairs of nodes whose short-
est connecting path is of length k, for k = 1, 2, . . .. Also, pairs of nodes that are not
connected are classiﬁed as k = ∞.
 The edgewise shared partner distribution:
The statistics EP0, EP1, . . . of Equa-
tion 8, divided by the total number of edges.
 The degree distribution:
The statistics D0, D1, . . . of Equation 6, divided by n.
 The triad census distribution:
The proportion of 3-node sets having 0, 1, 2, or 3
edges among them. Note: For a directed network, the triad census has 16 categories
instead of 4; see the triadcensus term in Section 2.5 of Morris et al. (2008).

<!-- p.23 -->
Journal of Statistical Software
23
1
3
5
7
9
12
15
18
NR
−10
−8
−6
−4
−2
0
minimum geodesic distance
log−odds for a dyad
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
0
1
2
3
4
5
6
7
8
−4
−2
0
2
4
edge−wise shared partners
log−odds for an edge
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
0
2
4
6
8
10
12
14
16
−5
−4
−3
−2
−1
degree
log−odds for a node
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
G
0
1
2
3
−10
−5
0
triad census
log−odds for a triad
G
G
G
G
G
G
G
G
G
G
G
G
Goodness−of−fit diagnostics
Figure 5: The solid line in each plot represents the observes statistics for the faux.mesa.high
network, and the boxplots summarize the statistics for the simulated networks resulting from
the MLE.
The par and plot functions below produce the plot shown in Figure 5.
R> par(mfrow = c(2,2))
R> plot(m3gof, cex.lab=1.6, cex.axis=1.6, plotlogodds = TRUE)
The upper-right plot of Figure 5 reveals that the ERGM with only an edges term, a diﬀerential
homophily term for grade and a main eﬀect for sex does a poor job of capturing the edgewise
shared partner distribution. But considering that model3 is so simplistic, it does a remarkably
good job of producing networks that reﬂect the degree distribution, the pairwise geodesic
distance distribution, and the triad census of the original faux.mesa.high dataset. A better
model for the faux.mesa.high dataset would include homophily terms and main eﬀects for
grade, sex, and race as well as a GWESP term to capture transitivity. Further details on
such models may be found in Hunter et al. (2008), where they are ﬁt to real data similar to
faux.mesa.high.

<!-- p.24 -->
24
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
8. Discussion
There are many features of the ergm package that it is impossible to document here due to
space limitations, but we hope that this article, together with its companion articles in this
volume, serves as a useful introduction to the capabilities of the package as well as some of
the theory behind it. Of course, questions will inevitably arise that are not answered here
or in the package documentation. For this reason, we have established a statnet mailing list
at statnet_help@u.washington.edu. To subscribe go to https://mailman.u.washington.
edu/mailman/listinfo/statnet_help. Further details are available on the statnet project
web page at http://statnetproject.org.
The statnet packages are far from ﬁnished. For instance, future versions of the ergm package
will address the question of how to ﬁt ERGMs to network data that evolve in time. In addition,
while the numerical ﬁtting algorithm has come a very long way—and we are nearly at the
stage where a reasonable model can be expected to converge “out of the box”—improving the
algorithm is still a topic of active research.
Acknowledgments
The authors would like to acknowledge members of the statnet team, including Ryan Ad-
miraal, Nicole Bohme, Susan Cassels, Krista Gile, Deven Hamilton, Aditya Khanna, Pavel
Krivitsky, David Lockhart, and James Moody. This work was funded by two grants from
the National Institutes of Health (R01-HD041877, R01-DA012831). DRH received additional
funding from Le Studium, an agency of the Centre National de la Recherche Scientiﬁque of
France, and NIH grant R01-GM083603-01.
References
Albert R, Barab´asi AL (2002). “Statistical Mechanics of Complex Networks.” Reviews of
Modern Physics, 74(1), 47–97.
Barndorﬀ-Nielsen OE (1978). Information and Exponential Families in Statistical Theory.
John Wiley & Sons, Inc., New York.
Besag J (1974). “Spatial Interaction and the Statistical Analysis of Lattice Systems.” Journal
of the Royal Statistical Society B, 36, 192–236.
Borgatti SP, Everett MG (1992). “Notions of Position in Social Network Analysis.” Sociological
Methodology, 22, 1–35.
Brown LD (1986). Fundamentals of Statistical Exponential Families. Institute of Mathemat-
ical Statistics, Hayward, Calif.
Butts CT (2008). “network: A Package for Managing Relational Data in R.” Journal of
Statistical Software, 24(2). URL http://www.jstatsoft.org/v24/i02/.
Corander J, Dahmstr¨om K, Dahmstr¨om P (1998). “Maximum Likelihood Estimation for
Markov Graphs.” Research Report 8, Department of Statistics, University of Stockholm.
