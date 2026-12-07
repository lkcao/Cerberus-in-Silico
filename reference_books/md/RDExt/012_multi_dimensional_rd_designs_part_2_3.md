# Multi-Dimensional RD Designs (part 2/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 82-91. Cite as [RDExt/012_multi_dimensional_rd_designs_part_2_3.md p.N].

<!-- p.82 -->
5
MULTI-DIMENSIONAL RD DESIGNS
R Snippet 5.3
> data$area <- NA
> data$area[data$sisben_area == "Main metro area"] <- 1
> data$area[data$sisben_area == "Other urban area"] <- 2
> data$area[data$sisben_area == "Rural area"] <- 3
> data$xnorm <- NA
> data$xnorm[data$area == 1] <- data$sisben_score[data$area == 1] + 57.21
> data$xnorm[data$area == 2] <- data$sisben_score[data$area == 2] + 56.32
> data$xnorm[data$area == 3] <- data$sisben_score[data$area == 3] + 40.75
> out <- rdrobust(data$spadies_any, data$xnorm, c = 0)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.269
0.023
11.709
0.000
[0.224 , 0.314]
Robust
-
-
10.047
0.000
[0.221 , 0.328]
=============================================================================
The normalizing-and-pooling parameter is a weighted average of the cutoff-specific effects, where
each effect receives weight ω(c) = P[Ci = c| ˜Xi = 0]. The Weighted row in the rdmulti output
multiplies each cutoff-specific cutoff by the estimated weights, implemented as ˆw(c) = ˆP(Ci =
c| ˜Xi = 0) = Pn
i=1 1(Ci = c, −h < ˜Xi < h)/ Pn
i=1 1(−h < ˜Xi < h), for bandwidth h > 0. In other
words, in the row labeled Weighted, the weights that are implicitly imposed by normalizing and
pooling are directly estimated and then used to calculate the estimated pooled effect by multiplying
each cutoff-specific effect by its corresponding weight—this explains why the point estimates in
rows Weighted and Pooled are so similar. The point estimate in the Weighted column can thus
be obtained by multiplying each cutoff-specific effect by the estimated weights, both of which are
returned by rdmc:
R Snippet 5.4
> out <- rdmc(data$spadies_any, data$sisben_score, data$cutoff)
> Coefs <- out$Coefs
> W <- out$W
> print(Coefs)
1
2
3
weighted
pooled
[1,] 0.3464321 0.2029025 0.208945 0.2585151 0.2690397
> print(W)
[,1]
[,2]
[,3]
[1,] 0.3840234 0.5342466 0.08173003
> print(Coefs[1, 1] * W[1, 1] + Coefs[1, 2] * W[1, 2] + Coefs[1, 3] * W[1, 3])
1
0.2585151
The weights are approximately 0.384 for Area 1, 0.534 for Area 2, and 0.082 for Area 3. The
relatively lower weight for Area 3 is expected, as this comprises all rural areas where the number
80

<!-- p.83 -->
5
MULTI-DIMENSIONAL RD DESIGNS
of observations is much smaller than in the urban areas (see Table 5.1). Although the other two
areas have similar numbers of total observations, Area 2’s estimated weight is larger than Area
1’s weight. The difference arises because, compared to Area 1, Area 2 has relatively more students
with SISBEN wealth scores near the cutoff.
Both the cutoff-specific analysis and the normalizing-and-pooling analysis lead to similar conclu-
sions: eligibility for the SPP program leads to a 20 to 30 percentage-point increase in the probability
of enrolling in a HEI. Finally, we show how to formally test whether the effects at each specific
cutoff are different from each other by manually calculating the t statistic and its corresponding
two-sided p-value.
R Snippet 5.5
> out <- rdmc(data$spadies_any, data$sisben_score, data$cutoff)
> round(out$B[1, 1] - out$B[1, 2], 3)
1
0.163
> round(sqrt(out$V[1, 1] + out$V[1, 2]), 3)
1
0.064
> round((out$B[1, 1] - out$B[1, 2])/sqrt(out$V[1, 1] + out$V[1, 2]), 3)
1
2.556
> round(2 * pnorm(-abs((out$B[1, 1] - out$B[1, 2])/sqrt(out$V[1, 1] + out$V[1, 2]))), 3)
1
0.011
The SPP eligibility effect is estimated to be roughly 34.6 percentage points in Area 1; this
effect is statistically significantly different from the effect in Area 2, with a p-value of 0.011. (The
estimated effect in Area 2 is roughly 20 percentage points. The difference shown in the output
above is 16.3 percentage points, larger than 34.6 −20 = 14.6, because the point estimates used
to construct the z-statistic are the bias-corrected estimates, not the conventional point estimates
reported in the printed output.) In contrast, the effects for the smallest two cutoffs (Areas 2 and
3) are indistinguishable from each other.
5.2
Multi-Score RD Design
In the Multi-Score RD Design, two or more running variables determine the treatment assignment.
To formalize, we assume that each unit’s score is a bivariate vector denoted by Xi = (X1i, X2i)′.
Then, the treatment assignment is Ti = a(Xi) for some assignment function a : R2 7→{0, 1}. A
common treatment assignment rule is one that requires both scores to be above a cutoff, which
leads to a(Xi) = 1(X1i > b1) · 1(X2i > b2) where b1 and b2 denote the cutoffs for each dimension.
More complex treatment assignment rules have a varying boundary on the plane, as is common in
Geographic RD designs.
81

<!-- p.84 -->
5
MULTI-DIMENSIONAL RD DESIGNS
To consider a hypothetical education example, we assume that a scholarship is given to all
students who score above 60 in a language exam and above 80 in a mathematics exam, letting
X1i denote the language score and X2i the math score, and b1 = 80 and b2 = 60 be the respective
cutoffs. According to this treatment assignment rule, a student with score xi = (80, 59.9) is assigned
to the control condition, since 1(80 ≥80) · 1(59.9 ≥60) = 1 · 0 = 0, and misses the treatment only
barely—had she scored an additional 1/10 of a point in the mathematics exam, she would have
received the scholarship. Without a doubt, this student is close to the cutoff criteria for receiving
the treatment. However, scoring very close to both cutoffs is not the only way for a student to
be barely assigned to treatment or control. A student with a perfect 100 score in language would
still be barely assigned to control if he scored 59.9 in the mathematics exam, and a student with
a perfect math score would be barely assigned to control if she got 79.9 points in the language
exam. Thus, with multiple running variables, there is no longer a single cutoff value at which the
treatment status of units changes from control to treated; instead, the discontinuity in the treatment
assignment occurs along a boundary of points. This is illustrated graphically in Figure 5.5a.
Boundary
Control Area
Treated
Area
Language Cutoff
Mathematics Cutoff
0
20
40
60
80
100
0
20
40
60
80
100
Language Score (X1)
Mathematics Score (X2)
(a) Hard-threshold Assignment
Control Area
Treated Area
39°N
40°N
41°N
42°N
43°N
44°N
45°N
80°W
78°W
76°W
74°W
72°W
Longitude (X1)
Latitude (X2)
(b) Geographic Assignment
Figure 5.5: Multi-Score RD Designs: Treated and Control Areas
In Multi-Score RD designs, the boundary where treatment assignment changes discontinuously
is B = {x ∈R2 : x ∈(bd(A1)∩bd(A0))} with A1 = {x ∈R2 : a(x) = 1} and A0 = {x ∈R2 : a(x) =
0} denoting the treated and control areas, respectively, and where bd(A) denotes the frontier or
boundary of the set A, defined as the set’s closure minus its interior (bd(A) ≡cl(A) \ int(A)).
In the education example depicted in Figure 5.5a, the assignment boundary takes the simple form
B = {x = (x1, x2)′ : (x1 ≥80 and x2 = 60) or (x1 = 80 and x2 ≥60)}.
An important special case of the Multi-Score RD design is the Geographic RD design, which
often arises when adjacent administrative units such as counties, municipalities, or states are as-
signed opposite treatment status. In this case, the boundary B at which the treatment assignment
changes discontinuously is the border that separates the adjacent administrative units—in other
82

<!-- p.85 -->
5
MULTI-DIMENSIONAL RD DESIGNS
words, B separates a geographic treated area from a geographic control area. For example, in the
2010 primary election in Colorado in the United States, some counties had all-mail elections where
voting could only be conducted by mail and in-person voting was not allowed, while other coun-
ties had traditional in-person voting. In areas where the two types of counties are adjacent, the
administrative border between the counties induces a discontinuous treatment assignment between
in-person and all-mail voting, and a Geographic RD design can be used to estimate the effect of
adopting all-mail elections on voter turnout. A hypothetical geographic assignment is shown in
Figure 5.5b.
In the Geographic RD design, the score Xi = (X1i, X2i)′ is a vector of two coordinates such
as latitude and longitude that determine the exact geographic location of unit i. In practice, this
score is calculated using Geographic Information Systems (GIS) software, which allows researchers
to obtain the coordinates corresponding to the geographic location of each unit in the study, as well
as to locate the entire treated and control areas, and all points on the boundary between them.
The assignment function a(x) is thus determined by the administrative or otherwise geographic
boundary, which is often more complex than the simple function shown in the education example in
Figure 5.5a. In the upcoming sections, we present two empirical illustrations: one has an assignment
boundary similar to 5.5a, while the other one has an assignment boundary similar to 5.5b.
Analogously to the Multi-Cutoff RD design, the parameters of interest in the Multi-Score RD
design change because there is no longer a single cutoff at which the probability of treatment
assignment changes discontinuously; instead, the probability of treatment assignment changes dis-
continuously at an often uncountable collection of locations along the boundary B induced by the
assignment function a(x). One approach is to consider different RD treatment effects for location-
specific points on the boundary B, analogous to cutoff-specific effects in the Multi-Cutoff RD design.
Another approach is to consider a single treatment effect along the boundary B by normalizing-
and-pooling. We now we discuss both approaches to identification, estimation, and inference when
implemented by either considering the multi-dimensional score Xi directly or reducing the score
dimension to scalar score via a distance function. As in the Multi-Cutoff RD design, extrapolation
treatment effects can also be defined in the Multi-Score RD design, though we omit them from our
discussion to conserve space.
5.2.1
Multi-Score Treatment Effects
We assume perfect compliance and no spillovers to simplify the exposition, and thus focus on a
Sharp RD setting with multiple scores. The continuity-based parameter of interest in the Multi-
Score RD design is a generalization of the standard Sharp RD design parameter, where the average
treatment effect is calculated at all points along the boundary B where the treatment assignment
changes discontinuously from zero to one:
τSMS(b) ≡E[Yi(1) −Yi(0)|Xi = b],
b ∈B.
83

<!-- p.86 -->
5
MULTI-DIMENSIONAL RD DESIGNS
Identification of the Multi-Score RD effect within the continuity-based framework is analogous to
the single-score case,
τSMS(b) =
lim
x→b:x∈A1 E[Yi|Xi = x] −
lim
x→b:x∈A0 E[Yi|Xi = x],
b ∈B,
with the difference that now limits are taken along two dimensions. In words, for each two-
dimensional cutoff point b along the boundary B, the treatment effect at that point is identifiable
by the limits of the observed bivariate regression functions for the treated and control groups. The
important distinction with respect to the one-dimensional score case is that the Multi-Score RD de-
sign generates a family or curve of treatment effects τSMS(b), one for each boundary point b ∈B. For
instance, in the context of the example in Figure 5.5, two different Sharp RD treatment effects are
τSMS(80, 70) and τSMS(90, 60). Treatment effects and related methods within the local randomization
framework can also be defined and applied following the analogy with the single-score case.
As we illustrate below, a simple approach for implementation is to choose a grid of points in B
and study treatment effects for each point on the grid, which effectively maps (via discretization of
B) the problem to a Multi-Cutoff RD design. In some applications, it may be important to account
for joint estimation and inference along the boundary.
Estimation and inference of Multi-Score RD effects can be implemented in two different ways.
One is to use the original bivariate score, and modify the continuity-based and local randomization
methods to account for the two dimensions. This involves, for example, estimating a local polyno-
mial with two dimensions and selecting a two-dimensional optimal bandwidth. The other is to first
reduce the bivariate score to one dimension by using as the score the distance from every unit’s
location to the particular point on the boundary where the effect is being calculated. The advan-
tage of collapsing the score to one dimension is that all the one-dimensional methods discussed in
Foundations and the previous sections of this manuscript are directly applicable. However, there
are two caveats. First, collapsing the score to one dimension may lead to too much misspecification
error when the boundary point is near a kink or otherwise irregular section of the boundary. This
may result in inferences that are not uniformly valid—though pointwise validity remains intact.
Second, applying MSE-optimal bandwidth selection to the collapsed one-dimensional score results
in a bandwidth that is too small in an asymptotic sense, since the optimal one-dimensional band-
width selection procedures disregard the intrinsic two dimensions underlying the distance-based
score. This implementation approach still controls misspecification error, but the implied under-
smoothing may lead to efficiency loss.
Our empirical illustration in the rest of this section follows the approach of collapsing the score
to one dimension for the analysis of both location-specific and normalized-and-pooled treatment
effects. Theory and methods based on the bivariate score are in current development (Cattaneo,
Titiunik, and Yu, 2024).
Location-specific Treatment Effects
84

<!-- p.87 -->
5
MULTI-DIMENSIONAL RD DESIGNS
For estimation of treatment effects at specific locations along the boundary B, the bivariate
score Xi is reduced to a scalar score by computing the distance of each unit’s multi-dimensional
score to the desired location on the boundary. To formalize this approach, suppose b = (b1, b2)′ ∈B
is the location-specific point. Define
Di(b) = d(Xi, b)a(Xi) −d(Xi, b)(1 −a(Xi)),
for each unit i = 1, 2, . . . , n, where d : R2 × R2 7→R+ denotes a distance metric. The choice of
distance metric depends on the particular application. For non-geographic applications, this is typ-
ically the Euclidean distance, d(Xi, b) =
p
(X1i −b1)2 + (X2i −b2)2. For geographic applications,
the Euclidean distance may not be appropriate if calculated over a large geographic area, because
it fails to account for the approximately spherical shape of Earth. In this case, the geodetic dis-
tance (the shortest great-arc distance between points that lie on a spherical surface) or the chordal
distance (the distance of the chord joining two points on a sphere), may be more appropriate. In
some geographic RD designs, researchers might also be interested in other measures of distance
to the boundary such as the driving or walking distance, or the distance along paved roads; these
distances will require more geographic information in addition to the unit’s geographic coordinates
and are typically calculated with GIS software.
Given (Yi, Di(b)), i = 1, 2, . . . , n, we can identify and estimate the location-specific treatment
effect at the point b ∈B using a one-dimensional RD analysis for all observations together with
Xi = Di(b) as the scalar running variable and c = 0 as the cutoff, employing either the continuity-
based or local randomization frameworks.
In the continuity-based case,
τSMS(b) = lim
x↓0 E[Yi|Di(b) = x] −lim
x↑0 E[Yi|Di(b) = x],
and hence the analysis of the location-specific continuity-based treatment effects requires analo-
gous assumptions to the one-dimensional RD design for each boundary point studied and can be
implemented using the methods discussed in Foundations.
Similarly, in the local randomization case,
θSRD(b) =
1
NWb
X
i:Di(b)∈Wb
EWb

TiYi
PWb[Ti = 1]

−
1
NWb
X
i:Di(b)∈Wb
EWb

(1 −Ti)Yi
1 −PWb[Ti = 1]

where NWb, PWb and EWb are defined as in Section 2 for each Wb = [−w, w], w > 0, and b ∈B.
A local randomization analysis of location-specific effects can be implemented using the methods
discussed in Section 2.
In practice, both approaches are implemented for a finite collection of evaluation points along
the boundary B. The choice of the particular boundary points should be generally guided by
85

<!-- p.88 -->
5
MULTI-DIMENSIONAL RD DESIGNS
application-specific considerations, particularly in cases where researchers have substantive reasons
to focus on specific sections of the boundary. However, a general principle that can be applied
to selecting boundary points for analysis is related to the density of observations. It is common
to see sections of the boundary where the number of observations is small, particularly close to
the boundary, which will result in excessive extrapolation. In these cases, researchers may wish to
analyze boundary points where the density of observations close to the boundary is high for both
treated and control groups. Moreover, as in the Multi-Cutoff RD design, reusing observations for
multiple boundary points will result in correlated treatment effect estimates; if researchers wish to
avoid this, they may restrict each observation to contribute to no more than one analysis.
Normalized-and-Pooled Treatment Effects
It is also possible to analyze all boundary points simultaneously by considering the normalized-
and-pooled treatment effect. Instead of performing estimation and inference for multiple treatment
effects located at a specific point on the boundary, this approach considers the effects at all boundary
points simultaneously by using as the running variable the shortest distance to the boundary and
then pooling all observations in a one-dimensional RD analysis.
Formally, the score for each unit is set to be Xi = Di = d(Xi)a(Xi) −d(Xi)(1 −a(Xi)) with
d(Xi) = minb∈B d(Xi, b), and the cutoff is c = 0. This approach is analogous to the normalizing-
and-pooling approach in the Multi-Cutoff RD design. Because the resulting score is a scalar, esti-
mation and inference use the methods discussed for scalar, single-score RD designs.
Normalizing and pooling is often an effective strategy to summarize the treatment effect, and it
is a reasonable first step in the analysis of Multi-Score RD designs. However, by construction, the
pooled parameter cannot convey heterogeneity along the boundary. Depending on the application,
this may be a limitation. For example, if the boundary is “long” and the density of observations
along the boundary is different for treated and control groups, treated units close to the boundary
may be arbitrarily far from control units close to the boundary, because the normalizing and
pooling approach considers only the closest distance to the boundary but not the location along
the boundary. Researchers working with long boundaries should complement the normalizing and
pooling approach with location-specific effects, to assess whether the conclusions change when the
two dimensions are incorporated in the analysis.
5.2.2
The Effect of Financial Aid on Post-Secondary Education Attainment with
Multiple Scores
We first illustrate a non-geographic Multi-Score RD design using both dimensions in the Londo˜no-
V´elez, Rodr´ıguez, and S´anchez (2020) study. Recall that eligibility for the SPP program was de-
termined by both academic merit and economic need, and the score is a vector of two dimensions,
where the first dimension is the SABER11 score (X1i = SABER11i), and the second dimension is the
SISBEN wealth score (X2i = SISBENi), so that the bivariate score is Xi = (SABER11i, SISBENi). We
86

<!-- p.89 -->
5
MULTI-DIMENSIONAL RD DESIGNS
normalized both scores so that all students face a cutoff of zero in each dimension. Figure 5.6 shows
a scatterplot of one score against the other, using the full sample of students in the 2014 cohort
(a total of 574, 269 observations) and using different symbols for eligible (“treated”) and ineligi-
ble (“control”) students. The two-dimensional nature of the RD score creates a boundary in the
(SABER11, SISBEN)-plane along which assignment to treatment changes discontinuously. In this case,
the boundary set is B = {(SABER11, SISBEN) : (SABER11, SISBEN) ∈{SABER11 ≥0 and SISBEN =
0} ∪{SABER11 = 0 and SISBEN ≥0}}.
Figure 5.6: Treated and Control Regions—SPP data
We begin by analyzing location-specific RD treatment effects along the boundary, taking care
to choose points where the density of observations is sufficiently high. We consider three points in
B: b1 = (0, 0), b2 = (30, 0), and b3 = (0, 50). Students with scores near b1 are barely above/below
the cutoff in both dimensions, while students near b2 are well above the SABER11 cutoff but just
above/below the SISBEN cutoff, and students near the point b3 are well above the wealth cutoff
but just above/below the merit cutoff. These points are all in B, but the subpopulations near each
one of them differ and thus lead to potentially heterogeneous effects.
For continuity-based estimation and inference at the points b1, b2 and b3, we use the rdms
command. When we call the command, we include the outcome (spadies any), the two normalized
scores (running sisben and running saber11), a variable that indicates which observations are
assigned to treatment versus control (tr), and the coordinates of each boundary point (which must
be passed via the C and C2 options, corresponding to the two dimensions).
87

<!-- p.90 -->
5
MULTI-DIMENSIONAL RD DESIGNS
R Snippet 5.6
> cvec <- c(0, 30, 0)
> cvec2 <- c(0, 0, 50)
> Y <- data$spadies_any
> X <- data$running_sisben
> X2 <- data$running_saber11
> Zvar <- data$tr
> out <- rdms(Y = Y, X = X, X2 = X2, zvar = Zvar, C = cvec, C2 = cvec2)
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
================================================================================
The results indicate, once again, that students who are barely eligible for the SPP program enroll
in a HEI at much higher rates than students who are barely ineligible, with some heterogeneity
across boundary points. While the effects at b1 = (0, 0) and b2 = (30, 0) are roughly similar
at roughly 32 percentage points, the effect at b3 = (0, 50) is substantially smaller (around 23
percentage points), suggesting that the effects are greater for students who are above the merit
cutoff but marginal in terms of economic need than for poorer students who are marginal in terms
of merit (students at b3 are further from and above the wealth cutoff and are thus poorer than
students at b1 and b2).
We can replicate the results from rdmc by following the steps outlined above: first, calculate the
Euclidean distance of every observation to the point, and then use that distance in a one-dimensional
RD analysis. We implement this for b1 = (30, 0),
R Snippet 5.7
> pdim1 <- 30
> pdim2 <- 0
> data$dist <- sqrt((data$running_sisben - pdim1)^2 + (data$running_saber11 - pdim2)^2)
> data$dist <- data$dist * (2 * data$tr - 1)
> out <- rdrobust(data$spadies_any, data$dist)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.315
0.013
24.231
0.000
[0.290 , 0.341]
Robust
-
-
17.933
0.000
[0.286 , 0.356]
=============================================================================
which leads to the same results given by rdms for this point.
88

<!-- p.91 -->
5
MULTI-DIMENSIONAL RD DESIGNS
In addition to location-specific RD effects, we can investigate the normalizing-and-pooling RD
effect as we did for the Multi-Cutoff RD case. We first calculate, for each student, the distance
between their two-dimensional score value Xi = (X1i, X2i) and the point on the boundary closest
to Xi. In this case, because the boundary is composed of two straight lines, we can calculate the
perpendicular distance between Xi and the closest of the two straight lines that comprise the
boundary. There are two straight lines, one X1 ≡SABER11 = 0 and the other X2 ≡SISBEN = 0,
and the perpendicular distances from the point (x1, x2) to each of them are |x1| = |SABER11| and
|x2| = |SISBEN|, respectively.
All treated observations have X1i ≥0 and X2i ≥0 (upper right corner of Figure 5.6). For
these observations, the closest distance to the boundary is therefore min{|x1|, |x2|}. For the control
observations, the closest distance to the boundary depends on where they are located: for students
with SABER11i ≤0 and SISBENi ≥0, the closest distance to the boundary is the distance to the line
SABER11 = 0; for students with SABER11i ≥0 and SISBENi ≤0, the closest distance to the boundary
is the distance to the line SISBEN = 0; and for students with SABER11i ≤0 and SISBENi ≤0, the
closest distance to the boundary is the distance to the point (0, 0). We summarize these distances
in Table 5.2.
Subgroup of observations
d(Xi) = minb∈B d(Xi, b)
SABER11i ≥0 and SISBENi ≥0
min{|SABER11i|, |SISBENi|}
SABER11i ≤0 and SISBENi ≥0
|SABER11i|
SABER11i ≥0 and SISBENi ≤0
|SISBENi|
SABER11i ≤0 and SISBENi ≤0
q
SABER112
i + SISBEN2
i
Table 5.2: Shortest distance to the SPP assignment boundary
For the analysis, we use the information in Table 5.2 to calculate the shortest distance to the
boundary for every observation, d(Xi) = minb∈B d(Xi, b).
89
