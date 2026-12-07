# R code for network plots

Source: Hunter, Handcock, Butts, Goodreau & Morris (2008) ergm: A Package to Fit, Simulate and Diagnose Exponential-Family Models for Networks, Journal of Statistical Software 24(3). PDF pages 28-29. Cite as [JSSergm/008_r_code_for_network_plots.md p.N].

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

<!-- p.29 -->
Journal of Statistical Software
29
wider-than-normal edge lines for viewing, and displayisolates, which leaves out all nodes
without any edges. Finally, the legend command creates a legend showing the grades and
their corresponding colors. For more on the capabilities of plot.network and the network
package in general, see Butts (2008).
Aﬃliation:
David R. Hunter
Until August 2008:
Universit´e d’Orl´eans
Bˆatiment de math´ematiques, Route de Chartres
B.P. 6759
45067 Orl´eans cedex 2, France
Permanent:
Department of Statistics
Pennsylvania State University
University Park, PA 16802, United States of America
E-mail: dhunter@stat.psu.edu
URL: http://www.stat.psu.edu/~dhunter/
Journal of Statistical Software
http://www.jstatsoft.org/
published by the American Statistical Association
http://www.amstat.org/
Volume 24, Issue 3
Submitted: 2007-06-01
February 2008
Accepted: 2007-12-25
