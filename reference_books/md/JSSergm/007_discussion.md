# Discussion

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 24-28. Cite as [JSSergm/007_discussion.md p.N].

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

<!-- p.25 -->
Journal of Statistical Software
25
Crouch B, Wasserman S, Trachtenberg F (1998). “Markov Chain Monte Carlo Maximum
Likelihood Estimation for p∗Social Network Models.” XVIII International Sunbelt Social
Network Conference in Sitges, Spain.
Efron B (1975). “Deﬁning the Curvature of a Statistical Problem (with Applications to Second
Order Eﬃciency).” The Annals of Statistics, 3(6), 1189–1242.
Efron B (1978). “The Geometry of Exponential Families.” The Annals of Statistics, 6(2),
362–376.
Faust K, Skvoretz J (1999). “Logit Models for Aﬃliation Networks.” Sociological Methodology,
31, 253–280.
Fienberg SE, Wasserman SS (1981). “Categorical Data Analysis of Single Sociometric Rela-
tions.” Sociological Methodology, 12, 156–192.
Frank O, Strauss D (1986). “Markov Graphs.” Journal of the American Statistical Association,
81(395), 832–842.
Gelman A, Meng XL (1998). “Simulating Normalizing Constants: From Importance Sampling
to Bridge Sampling to Path Sampling.” Statistical Science, 13(2), 163–185.
Geyer CJ, Thompson EA (1992). “Constrained Monte Carlo Maximum Likelihood Calcula-
tions.” Journal of the Royal Statistical Society B, 54, 657–699.
Gilks WR, Richardson S, Spiegelhalter DJ (eds.) (1996).
Markov Chain Monte Carlo in
Practice. Chapman & Hall/CRC, New York.
Goodreau SM (2007). “Advances in Exponential Random Graph (p∗) Models Applied to a
Large Social Network.” Social Networks, 29(2), 231–248.
Goodreau SM, Handcock MS, Hunter DR, Butts CT, Morris M (2008a). “A statnet Tutorial.”
Journal of Statistical Software, 24(9). URL http://www.jstatsoft.org/v24/i09/.
Goodreau SM, Kitts J, Morris M (2008b). “Birds of a Feather, or Friend of a Friend? Using
Exponential Random Graph Models to Investigate Adolescent Social Networks.” Demogra-
phy, 45. Forthcoming.
Handcock MS (2003a). “Assessing Degeneracy in Statistical Models of Social Networks.”
Working Paper 39, Center for Statistics and the Social Sciences, University of Washington.
URL http://www.csss.washington.edu/Papers/.
Handcock MS (2003b). “Statistical Models for Social Networks: Inference and Degeneracy.” In
R Breiger, K Carley, P Pattison (eds.), “Dynamic Social Network Modeling and Analysis,”
volume 126, pp. 229–252. Committee on Human Factors, Board on Behavioral, Cognitive,
and Sensory Sciences, National Academy Press, Washington, DC.
Handcock MS, Hunter DR, Butts CT, Goodreau SM, Morris M (2008). “statnet: Software
Tools for the Representation, Visualization, Analysis and Simulation of Network Data.”
Journal of Statistical Software, 24(1). URL http://www.jstatsoft.org/v24/i01/.
Holland PW, Leinhardt S (1981). “An Exponential Family of Probability Distributions for
Directed Graphs.” Journal of the American Statistical Association, 76(373), 33–65.

<!-- p.26 -->
26
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
Hunter DR (2007).“Curved Exponential Family Models for Social Networks.”Social Networks,
29, 216–230.
Hunter DR, Goodreau SM, Handcock MS (2008). “Goodness of Fit for Social Network Mod-
els.” Journal of the American Statistical Association, 103, 248–258.
Hunter DR, Handcock MS (2006).
“Inference in Curved Exponential Family Models for
Networks.” Journal of Computational and Graphical Statistics, 15(3), 565–583.
Meng XL, Wong WH (1996). “Simulating Ratios of Normalizing Constants Via a Simple
Identity: A Theoretical Exploration.” Statistica Sinica, 6, 831–860.
Mische A, Robins GL (2000). “Global Structures, Local Processes: Tripartite Random Graph
Models for Mediating Dynamics in Political Mobilization.” International Social Networks
Conference, Vancouver, pp. 13–16.
Morris M, Handcock MS, Hunter DR (2008). “Speciﬁcation of Exponential-Family Random
Graph Models: Terms and Computational Aspects.” Journal of Statistical Software, 24(4).
URL http://www.jstatsoft.org/v24/i04/.
Newman MEJ, Barkema GT (1999). Monte Carlo Methods in Statistical Physics. Oxford
University Press, New York.
Pattison P, Robins GL (2002). “Neighbourhood-Based Models for Social Networks.” Socio-
logical Methodology, 32, 301–337.
Pattison P, Wasserman S (1999). “Logit Models and Logistic Regressions for Social Networks:
II. Multivariate Relations.” British Journal of Mathematical and Statistical Psychology, 52,
169–193.
R Development Core Team (2007). R: A Language and Environment for Statistical Com-
puting. R Foundation for Statistical Computing, Vienna, Austria. ISBN 3-900051-07-0,
Version 2.6.1, URL http://www.R-project.org/.
Robins G, Elliott P, Pattison P (2001a). “Network Models for Social Selection Processes.”
Social Networks, 23(1), 1–30.
Robins G, Morris M (2007). “Advances in Exponential Random Graph (p∗) Models.” Social
Networks, 29(2), 169–172.
Robins G, Pattison P, Kalish Y, Lusher D (2007a). “An Introduction to Exponential Random
Graph (p∗) Models for Social Networks.” Social Networks, 29(2), 173–191.
Robins G, Pattison P, Wasserman S (1999). “Logit Models and Logistic Regressions for Social
Networks: III. Valued Relations.” Psychometrika, 64(3), 371–394.
Robins G, Snijders T, Wang P, Handcock M, Pattison P (2007b). “Recent Developments
in Exponential Random Graph (p∗) Models for Social Networks.” Social Networks, 29(2),
192–215.
Robins GL, Pattison P, Elliott P (2001b). “Network Models for Social Inﬂuence Processes.”
Psychometrika, 66(2), 161–189.

<!-- p.27 -->
Journal of Statistical Software
27
Sampson SF (1968). A Novitiate in a Period of Change: An Experimental and Case Study
of Social Relationships.
Ph.d. thesis (university micoﬁlm, no 69-5775), Department of
Sociology, Cornell University, Ithaca, New York.
Snijders TAB (2002). “Markov Chain Monte Carlo Estimation of Exponential Random Graph
Models.” Journal of Social Structure, 3(2).
Snijders TAB, Pattison P, Robins GL, Handcock MS (2006). “New Speciﬁcations for Expo-
nential Random Graph Models.” Sociological Methodology, 36, 99–153.
van Duijn MAJ, Gile K, Handcock MS (2007). “Comparison of Maximum Pseudo Likeli-
hood and Maximum Likelihood Estimation of Exponential Family Random Graph Models.”
Working Paper 74, Center for Statistics and the Social Sciences, University of Washington.
URL http://www.csss.washington.edu/Papers/.
Wasserman SS, Pattison P (1996).“Logit Models and Logistic Regressions for Social Networks:
I. An Introduction to Markov Graphs and p∗.” Psychometrika, 61(3), 401–425.

<!-- p.28 -->
28
ergm: Fit, Simulate and Diagnose Exponential-Family Models for Networks
A. R code for network plots
Here we give code to produce the plots in Figures 1(a) and 1(b). The code for Figure 1(a)
may also be applied to the net1 simulated dataset to obtain a plot similar to Figure 3.
Though not explicit in the code below, the function being called upon to produce the plot
is called plot.network and a user may learn about its numerous control options by typing
help(plot.network).
(For those not familiar with the intricacies of the R programming
environment, the plot.network function—called a “method” for the generic function plot—
is automatically invoked below because plot is applied to an object, samplike, of class
“network”.) Because the default method used by plot.network to position the nodes has
a random aspect, we include a set.seed statement to produce exactly the same plot as in
Figure 1(a).
R> data("sampson")
R> gp <- samplike %v% "group"
R> gp <- match(gp, unique(gp))
R> set.seed(321)
R> plot(samplike, vertex.cex = 4, vertex.col = gp+1,
R+
vertex.sides = c(3,4,8)[gp], main = "(a)", cex.main = 3)
The samplike %v% "group" command extracts the nodel covariate called “group” from the
samplike object. In the plot command, the vertex.cex, vertex.col, and vertex.sides ar-
guments, respectively, make the nodes larger, color them by group, and use triangles, squares,
and octagons to represent them. The main and cex.main arguments add a title and enlarge
it for viewing.
In fact, the code above was actually used to produce a .pdf ﬁle for use in this article. This
was achieved by enclosing the code above between the following two lines, which open a .pdf
ﬁle for output and then close it, respectively:
R> pdf("fig1a.pdf",height = 10,width = 10)
...
R>
dev.off()
Similarly, the following code was used for Figure 1(b):
R> data("faux.mesa.high")
R> grd <- faux.mesa.high %v% "Grade"
R> sx <- faux.mesa.high %v% "Sex"
R> vs <- c(4, 12)[match(sx, c("M", "F"))]
R> col <- c(6, 5, 3, 7, 4, 2)
R> set.seed(654)
R> plot(faux.mesa.high, vertex.sides = vs, vertex.rot = 45, vertex.cex = 2.5,
R+
vertex.col = col[grd - 6], edge.lwd = 2, main = "(b)", cex.main = 3,
R+
displayisolates = FALSE)
R> legend("topright", legend = 7:12, fill = col, cex = 2.2)
The only new arguments here to the plot command are vertex.rot, which rotates the
nodes 45 degrees so that the squares are not oriented as diamonds, edge.lwd, which makes
