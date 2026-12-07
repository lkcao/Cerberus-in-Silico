# Multi-Dimensional RD Designs (part 3/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 92-99. Cite as [RDExt/013_multi_dimensional_rd_designs_part_3_3.md p.N].

<!-- p.92 -->
5
MULTI-DIMENSIONAL RD DESIGNS
R Snippet 5.8
> data2 <- data[!is.na(data$running_sisben) & !is.na(data$running_saber11), ]
> data2$aux1 <- abs(data2$running_sisben)
> data2$aux2 <- abs(data2$running_saber11)
> data2$r1 <- data2$running_sisben
> data2$r2 <- data2$running_saber11
> data2$c <- NA
> data2$c[data2$r1 >= 0 & data2$r2 >= 0] <- 1
> data2$c[data2$r1 <= 0 & data2$r2 >= 0] <- 2
> data2$c[data2$r1 >= 0 & data2$r2 <= 0] <- 3
> data2$c[data2$r1 <= 0 & data2$r2 <= 0] <- 4
> data2$xnorm <- NA
> data2$xnorm[data2$c == 1] <- apply(data2[data2$c == 1, c("aux1", "aux2")], 1, FUN = min)
> data2$xnorm[data2$c == 2] <- data2$aux1[data2$c == 2]
> data2$xnorm[data2$c == 3] <- data2$aux2[data2$c == 3]
> data2$xnorm[data2$c == 4] <- sqrt(data2$aux1[data2$c == 4]^2 + data2$aux2[data2$c == 4]^2)
We then modify this distance by multiplying it by -1 for all control values— that is, we calculate
the scalar normalized score Di = d(Xi)(2a(Xi) −1) with associated cutoff c = 0.
R Snippet 5.9
> data2$xnorm <- data2$xnorm * (2 * data2$tr - 1)
Finally, we run a one-dimensional RD analysis using Di as the score (and zero as the cutoff).
R Snippet 5.10
> out <- rdrobust(data2$spadies_any, data2$xnorm)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.264
0.014
19.435
0.000
[0.238 , 0.291]
Robust
-
-
16.556
0.000
[0.229 , 0.290]
=============================================================================
The same result can be obtained with rdms, passing Di as an argument with the option xnorm.
90

<!-- p.93 -->
5
MULTI-DIMENSIONAL RD DESIGNS
R Snippet 5.11
> out <- rdms(Y = data2$spadies_any, X = data2$running_sisben,
+ X2 = data2$running_saber11, zvar = data2$tr, C = cvec, C2 = cvec2, xnorm = data2$xnorm)
================================================================================
Cutoff
Coef.
P-value
95% CI
hl
hr
Nh
================================================================================
(0.00,0.00)
0.323
0.000
0.293
0.379
30.701
30.701
41771
(30.00,0.00)
0.315
0.000
0.286
0.356
42.582
42.582
71579
(0.00,50.00)
0.229
0.000
0.144
0.351
27.762
27.762
5057
--------------------------------------------------------------------------------
Pooled
0.264
0.000
0.229
0.290
10.815
10.815
22824
================================================================================
5.2.3
The Effect of Political Television Advertising on Voter Turnout
We now analyze a Geographic RD design, originally studied by Keele and Titiunik (2015). This ap-
plication studies the effect of political television advertising on voter turnout in New Jersey, United
States, using the large differences in the volume of advertising that occur in different designated
market areas (DMAs)—also known as “media markets”. DMAs are areas created by Nielsen Media
Research to measure television ratings. Political campaigns that seek to advertise on television often
buy television ads by DMAs and do so strategically based on whether the DMA is located in an
area where the election is expected to be close. For example, in recent U.S. presidential elections,
the state of Pennsylvania has been considered a “battleground state” because statewide elections
between Democratic and Republican candidates are typically close. Thus, during election season,
both parties buy a large volume of television advertising in DMAs that are located in the state of
Pennsylvania. In contrast, because the state of New York is not considered competitive, the level
of advertising seen in DMAs located in New York is very low.
Keele and Titiunik (2015) study the West Windsor-Plainsboro (WWP) school district in New
Jersey, which is split between the Philadelphia DMA and the New York City DMA (it is common
for DMAs to include counties in more than one state). The authors report that during the 2008
presidential campaign, New Jersey residents in the Philadelphia DMA saw an average of 177 pres-
idential campaign ads in the two months before the election, while New Jersey residents in the
New York DMA saw no ads in the same period. The geographic RD design compares two adjacent
areas: the part of the WWP school district contained within the Philadelphia DMA, and the part
of this district contained within the New York DMA. From the New Jersey voter registration file,
the authors collected the list of citizens in the WWP school district who were registered to vote by
2008, including an indicator of whether each person voted in the 2008 presidential election. This
file also contained the residential address of each registered citizen, which allowed the authors to
geolocate each person. After geolocation, each person in the registration file was associated with
two geographic coordinates (latitude and longitude) which together indicate the person’s residential
address. Descriptive statistics for the main variables are presented in Table 5.3.
91

<!-- p.94 -->
5
MULTI-DIMENSIONAL RD DESIGNS
In this geographic RD design, the unit of analysis is the individual who appears in the 2008
registration file and lives in the WWP school district, the outcome of interest is an indicator equal
to one if the individual voted in the 2008 general election, the score is the latitude-longitude vector
that stores the geographic coordinates of the individual’s residence, Xi = (latitudei, longitudei),
the treatment of interest is political television advertisements, and the treatment assignment rule
is a(Xi) = 1((latitudei, longitudei) ∈APAdma), where the set APAdma collects all the geographic
coordinates corresponding to locations inside the Philadelphia DMA. The data was pre-processed
using GIS software to include the following information:
• Geographic coordinates for each observation (corresponding to each person’s residence).
• Geographic coordinates of a collection of points along the boundary separating treated and
control areas.
• Distance between each observation’s coordinates and the closest point on the boundary.
Variable
Mean
Median
Std. Dev.
Min.
Max.
N
Voted in 2008
0.70
1.00
0.46
0.00
1.00
24, 461
Treated dummy
0.61
1.00
0.49
0.00
1.00
24, 461
Latitude (in degrees)
40.31
40.31
0.03
40.25
40.36
24, 461
Longitude (in degrees)
−74.60
−74.61
0.03
−74.67
−74.55
24, 461
Age
48.27
49.00
16.47
18.00
101.00
24, 461
Black dummy
0.05
0.00
0.21
0.00
1.00
24, 461
Hispanic dummy
0.03
0.00
0.18
0.00
1.00
24, 461
Democratic dummy
0.33
0.00
0.47
0.00
1.00
24, 461
Female dummy
0.48
0.00
0.50
0.00
1.00
24, 461
Chordal distance to cutoff 1 (in km)
4.02
4.15
1.57
0.34
9.04
24, 461
Chordal distance to cutoff 2 (in km)
3.67
3.75
1.41
0.31
8.87
24, 461
Chordal distance to cutoff 3 (in km)
3.64
3.57
1.38
0.22
8.70
24, 461
Perpendicular distance to the border (in km)
2.67
2.67
1.34
0.01
8.33
24, 461
Table 5.3: Descriptive Statistics—DMA data
Figure 5.7 shows the raw scatter plot of longitude against latitude for all observations in the
replication dataset; the plot also shows the boundary that separates the treated and control areas.
Figure 5.7 depicts a real data version of Figure 5.5b, where the assignment boundary is irregular.
In contrast to non-geographic applications of the Multi-Score RD Design such as the SPP example
illustrated in Figure 5.6, the boundary that separates treated and control areas in a Geograhic RD
design does not typically have a closed form expression. The boundaries between geographic units
(counties, school districts, DMAs) are typically decided by governmental or other administrative
units; their precise location is given via a collection of files, sometimes referred to collectively as
shape files, that store the location (and also attributes such as elevation) of geographic features
(points, lines, and polygons). These files are analyzed using geographic information systems (GIS)
software. Thus, instead of deriving the set B from the treatment assignment rule, as we did in the
SPP example, obtaining the boundary in a Geographic RD design requires external information.
92

<!-- p.95 -->
5
MULTI-DIMENSIONAL RD DESIGNS
In this case, the authors obtained the shape files with the polygons representing the New York
and Philadelaphia DMAs and the West Windsor-Plainsboro school district, and using GIS software
they obtained a set of 80 latitude-longitude points that are on the border between the New York
and Philadelaphia DMAs and inside the West Windsor-Plainsboro district. Adding these 80 points
as a line in the scatter plot in Figure 5.7 produces the boundary.
-74.7
-74.65
-74.6
-74.55
Longitude
40.25
40.3
40.35
Latitude
Control
Treated
Boundary
b1
b2
b3
Figure 5.7: Treated and Control Geographic Areas—Media Market data
The authors selected three latitude-longitude points on the boundary where RD treatment ef-
fects were estimated: b1 = (40.32489, −74.61789), b2 = (40.32037, −74.60335), and b3 = (40.31497, −74.59191).
These points are represented by the circle, square and triangle in Figure 5.7. The points b1 and b3
were chosen to split the boundary into three equal segments roughly 2.3 kilometers long; the point
b2 is the midpoint between b1 and b3.
We illustrate how to estimate point-specific effects by analyzing the middle point, b2. Using
the latitude and longitude coordinates of every observation as inputs, we start by calculating the
chordal distance from each observation to b2. Figure 5.8 shows the histogram of the chordal distance
to boundary point b2 measured in kilometers, separately for treated and control observations. The
density of observations near the boundary is low, which is typical in geographic RD applications
where the boundary splits less populated areas. We also see that the distances do not get all the
way to zero. For example, the minimum distance in the treatment group is 0.30689 km, and the
minimum distance in the control group is 0.4239642 km. It is important for researchers to check the
density of the distance measure; very few observations with distances near zero may indicate that
the areas surrounding the boundary are not sufficiently populated, which will result in excessive
extrapolation when estimating RD effects.
The outcome of interest is an indicator equal to one if the person voted in the 2008 general
election. Recall that the treatment assignment indicator is equal to one if the person’s residence is
located in the Philadelphia DMA, where political TV ads were plentiful, and zero if the person’s
93

<!-- p.96 -->
5
MULTI-DIMENSIONAL RD DESIGNS
0
500
1000
0.0
2.5
5.0
7.5
Chordal distance to b2
Frequency
(a) Treated observations
0
300
600
900
1
2
3
4
5
Chordal distance to b2
Frequency
(b) Control observations
Figure 5.8: Histogram of Chordal Distance to Boundary Point b2—DMA data
residence is in the New York DMA, where the volume of ads was very low. Under appropriate
assumptions, the RD effect thus captures the effect of a high volume of political TV ads on voter
turnout, for voters in the WWP school district who reside right at the boundary between the
Philadelphia and New York DMAs.
We estimate the RD effect at b2 with local polynomials implemented with rdrobust, using the
chordal distance from each person’s residence to this point as the score. (We omit the code that
calculates the chordal distance to conserve space, but provide it in the accompanying replication
materials.)
R Snippet 5.12
> out <- rdrobust(data$e2008g, data$dist2)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
-0.002
0.074
-0.027
0.978
[-0.148 , 0.144]
Robust
-
-
-0.205
0.838
[-0.197 , 0.160]
=============================================================================
The local linear point estimate is very small, −0.002, with a robust p-value of 0.838 and a
robust confidence interval roughly centered around zero. Thus, we see no effect of residing in the
Philadelphia DMA on voter turnout in 2008. The effects at b1 and b3 can be estimated analogously.
The default implementation with rdrobust used above chooses the bandwidth optimally; when
the analysis is performed for each boundary point, this strategy may result in some observations
being included in the analysis of more than one point. If researchers want to avoid reusing obser-
vations between boundary points, they can choose the bandwidth manually. For example, in this
application, the distance between b2 and each of the boundary points b1 and b3 is roughly 1.15
94

<!-- p.97 -->
5
MULTI-DIMENSIONAL RD DESIGNS
km; thus, to ensure that each observation is used in exactly one boundary point, researchers could
set the bandwidth manually to 0.575 km (assuming that there are enough observations). We omit
this analysis because of space considerations.
We can also use the rdms command for analysis, but this will only be useful if the researcher
is interested in using Euclidean distance, as rdms only uses this metric to calculate the distances
between each observation’s location and each boundary point.
R Snippet 5.13
> lat <- data$lat_cutoff[1:3]
> lon <- data$long_cutoff[1:3]
> out <- rdms(data$e2008g, data$latitude, lat, data$longitude, data$treat, lon)
================================================================================
Cutoff
Coef.
P-value
95% CI
hl
hr
Nh
================================================================================
(40.32,-74.62)
-0.031
0.682
-0.224
0.147
0.020
0.020
2843
(40.32,-74.60)
0.034
0.900
-0.197
0.224
0.014
0.014
1737
(40.31,-74.59)
0.035
0.711
-0.183
0.269
0.019
0.019
2307
================================================================================
The middle row corresponds to the effect for the boundary point b2, which is 0.034. This effect
is different from the point estimate of −0.002 estimated above for the same point. The discrepancy
occurs because rdms uses the Euclidean metric to calculate the distances between the raw latitude
and longitude inputs passed to the function and the boundary point. In contrast, our result above
obtained with rdrobust used the chordal distance as the score, which we calculated manually.
Despite the difference in point estimate, the conclusions are the same, as both robust p-values are
similar (between 0.8 and 0.9), and both robust confidence intervals are roughly symmetrical around
zero.
Finally, we use rdrobust to calculate the pooled RD effect for all observations together, using
the perpendicular distance to the boundary as the score (calculated by Keele and Titiunik using
GIS software).
R Snippet 5.14
> out <- rdrobust(data$e2008g, data$perp_dist)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.050
0.064
0.777
0.437
[-0.075 , 0.174]
Robust
-
-
0.848
0.396
[-0.083 , 0.211]
=============================================================================
5.3
Further Reading
Cattaneo, Keele, Titiunik, and Vazquez-Bare (2016) introduce an RD framework based on potential
95

<!-- p.98 -->
5
MULTI-DIMENSIONAL RD DESIGNS
outcomes and continuity conditions to analyze the Multi-Cutoff RD design, studying the interpreta-
tion of the normalizing-and-pooling estimator and introducing the distinction between cumulative
and non-cumulative cutoffs. They also provide analogous results for Fuzzy and Kink RD designs,
and discuss the connections between Multi-Score and Multi-Cutoff RD designs in the supplemental
appendix. Cattaneo, Keele, Titiunik, and Vazquez-Bare (2021) propose to use a Multi-Cutoff RD
framework for extrapolation of treatment effects; they present multi-cutoff extrapolation for both
the continuity-based and the local randomization approaches (the latter is covered in supplemental
appendix). Papay, Willett, and Murnane (2011), Reardon and Robinson (2012), and Wong, Steiner,
and Cook (2013) discuss generic Multi-Score RD settings, and Keele and Titiunik (2015) discuss
a geographic continuity-based RD design. Banerjee (2005) discusses different metrics appropriate
for measuring distance between geographic locations on Earth. Keele and Titiunik (2018) discuss
the application of a Geographic RD design to the study of all-mail voting in Colorado, considering
the possibility of spillovers between treated and control areas. Cattaneo, Titiunik, and Yu (2024)
develop uniform inference methods for boundary discontinuity designs and study the properties
of two approaches—one using the raw two-dimensional score and the other using the collapsed
one-dimensional score. Further references are provided in Cattaneo and Titiunik (2022).
96

<!-- p.99 -->
6
FINAL REMARKS
6
Final Remarks
This monograph continues the practical discussion of RD analysis that we started in Foundations.
In that first volume, we focused on the canonical RD setup where the running variable has a single
dimension and is continuously distributed, there is only one cutoff, compliance with the treatment
assignment is perfect, and all effects are defined at the cutoff and estimated via local polynomi-
als based on extrapolation and continuity assumptions. This volume explored the implications of
relaxing these assumptions.
Section 2 presented the local randomization framework as an alternative way of analyzing and
interpreting RD designs. Instead of focusing on the cutoff at which the assignment switches from
control to treatment, this approach defines a window around the cutoff and deploys assumptions
akin to those in a randomized controlled experiment to define and analyze treatment effects. Be-
cause these assumptions are stronger than the standard RD continuity assumptions, we presented
this alternative approach as a complement to the continuity-based methods in Foundations. Still,
local randomization methods are an important part of the RD toolkit because it is common to
justify the RD assumptions by invoking a similarity between the RD treatment assignment and
the way the treatment is assigned in a randomized experiment. This similarity was invoked by
Thistlethwaite and Campbell (1960) to justify the RD design in their foundational paper. We hope
that our discussion of the advantages and limitations of the local randomization approach is useful
in clarifying the analogy between RD designs and randomized experiments that is so often invoked
in practice.
Section 3 focused on Fuzzy RD designs and discussed best practices for analysis when compliance
with treatment is imperfect. This is relevant to many real-world applications of the RD design. For
example, in social programs and other policies that are assigned via RD rules, individuals are
encouraged to receive a treatment when their score is above a cutoff rather than coerced to take
a treatment. We introduced and discussed several treatment effects in the context of Fuzzy RD
designs, and explained how continuity-based and local randomization methods can be effectively
deployed in such a context. We also highlighted the role of validation and falsification methods.
Section 4 discussed the features and limitations of continuity-based and local randomization
methods when the running variable is discrete and thus different observations have the same value
of the score. Continuity-based methods are not applicable to the analysis of RD designs with discrete
running variables without further assumptions allowing extrapolation, while local randomization
methods are often more appropriate. Our discussion illustrated how local randomization concepts
and methods can be effectively deployed to estimate useful treatment effects in this case, focusing
on both standard parameters as well as new parameters arising from the discreteness of the score.
Finally, Section 5 studied Multidimensional RD designs, covering Multi-Cutoff, Multi-Score,
and Geographic RD designs. These are RD designs where there is more than one cutoff or the score
has more than one dimension, or both. Although most of the concepts and assumptions remain
97
