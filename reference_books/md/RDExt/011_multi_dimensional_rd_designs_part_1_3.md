# Multi-Dimensional RD Designs (part 1/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 72-81. Cite as [RDExt/011_multi_dimensional_rd_designs_part_1_3.md p.N].

<!-- p.72 -->
5
MULTI-DIMENSIONAL RD DESIGNS
5
Multi-Dimensional RD Designs
The standard RD design assumes that the treatment is assigned on the basis of a score Xi and a
cutoff c according to the rule Ti = 1(Xi ≥c), where both the score and the cutoff are scalars (i.e.,
one-dimensional variables). In contrast, multi-dimensional RD designs occur when the treatment is
assigned on the basis of more than one score or more than one cutoff—or both.
In the Multi-Cutoff RD design, the treatment is assigned on the basis of a scalar score, but
different groups of units face different cutoff values. A common instance occurs when a federal
program is administered by sub-national agencies, and each agency chooses a different cutoff value
to determine program eligibility. For example, in order to target the most disadvantaged households
in a given area, the Mexican conditional cash transfer program Progresa determined program
eligibility based on a household-level poverty index. In rural areas, the cutoff that determined
program eligibility varied geographically, with seven different cutoffs used in seven different regions.
In the Multi-Score RD design, the treatment is assigned on the basis of two or more scores,
where typically a different cutoff is used for each score, and the treatment is assigned to a unit only
if all scores simultaneously exceed their respective cutoffs. For example, in education settings, it is
common to award scholarships to students who score above a cutoff in both a mathematics exam
and a language exam. This leads to two running variables—the student’s grade in the mathematics
exam and her grade in the language exam—and two (possibly different) cutoffs. Another common
example of a Multi-Score RD design is the Geographic RD design, where treatment eligibility is
determined based on the location of the units relative to a geographic boundary. This type of RD
settings are also known as Boundary Discontinuity Designs.
We discuss both types of multi-dimensional RD designs. We start with the Multi-Cutoff RD de-
sign in the next section and continue with the Multi-Score RD design. We discuss interpretation and
analysis and use different empirical examples to illustrate how to implement estimation, inference,
and falsification using both the continuity-based and the local randomization frameworks.
5.1
Multi-Cutoff RD Design
To formalize the Multi-Cutoff RD design we assume that the cutoff is a random variable Ci taking
on J distinct values C = {c1, c2, . . . , cJ}, instead of a single known constant as in the standard
RD design. (Although the setup could be generalized to a continuously distributed Ci, we do not
consider this possibility because most practical applications focus on finitely many cutoffs.) The
treatment assignment is extended to Ti = 1(Xi ≥Ci) for Ci ∈C, and we also define the treatment
assignment rule for each cutoff value Ti(c) = 1(Xi ≥c) so that Ti = Ti(Ci). The single-cutoff RD
design is a particular case of this setup when C = {c} and thus P[Ci = c] = 1. In the Multi-Cutoff
RD design, we have P[Ci = c] ∈(0, 1) for each c ∈C.
We continue to employ standard potential outcomes notation. Because the particular cutoff to
70

<!-- p.73 -->
5
MULTI-DIMENSIONAL RD DESIGNS
which a unit is exposed may affect the potential outcomes, treatment effects can display heterogene-
ity. In this sense, the cutoff c ∈C may be understood as indexing a subpopulation type (Ci = c),
with different types having possibly different potential outcome distributions.
5.1.1
Cumulative versus Non-cumulative Cutoffs
An important practical issue in the Multi-Cutoff RD design is the relationship between the multiple
cutoffs and the score induced by the treatment assignment mechanism. If a unit with score Xi = x
can be exposed to any cutoff c ∈C, we say that the cutoffs are non-cumulative. Figure 5.1a shows
a hypothetical Multi-Cutoff RD design with three different non-cumulative cutoffs, c1, c2, and c3,
where a particular value x is shown for the three subpopulations exposed to each of the three
cutoffs. Panels I, II, and III show that a unit with Xi = x could be exposed to any one of the three
cutoff values. Although the process that determines whether a unit faces c1, c2 or c3 may be related
to Xi, the support of the score is common across the three subpopulations.
In contrast, when cutoffs are cumulative, a unit’s score value restricts the number of cutoffs to
which the unit can be exposed. This case arises most frequently when different doses of a treatment
are given for different ranges of the running variable, making the cutoff faced by each unit a
deterministic function of the unit’s score. In Figure 5.1b, units with Xi < c1 receive treatment A,
units with c1 ≤Xi < c2 receive treatment B, units with c2 ≤Xi < c3 receive treatment C, and
units with c3 ≤Xi receive treatment D. Thus, a unit’s score value is sufficient to know which cutoff
(or pair of cutoffs) the unit faces.
There are three important practical consequences of this distinction. First, in Multi-Cutoff
RD designs with non-cumulative cutoffs, it is common for all units to receive the same treatment
regardless of which cutoff they are exposed to. In contrast, when cutoffs are cumulative, it is
common for the treatment to vary by cutoff. For example, in the SPP program introduced in
Section 3, all students in Colombia receive the same subsidy, but the cutoff for eligibility varies
by geographic region. This is a case of a non-cumulative Multi-Cutoff RD design. Alternatively,
for example, municipalities may receive a different amount of federal transfers depending on the
municipality’s population, or patients may receive different medicine dosages depending on the
result of some continuously distributed laboratory result. With cumulative cutoffs, every time a
different cutoff is crossed, the treatment received typically increases or decreases—but it could also
change altogether. Researchers interested in an overall effect may need to redefine the treatment
of interest. In the federal transfers example, we can redefine the treatment as receiving higher
transfers regardless of the particular amount, and treat all units exposed to different cutoffs as
receiving the same treatment. From this perspective, the presence of multiple cutoffs can imply
observable heterogeneity in the treatment.
Second, the cumulative rule implies a lack of common support in the value of the running
variable for units facing different cutoffs. For example, in Figure 5.1b, a unit with Xi = x for
71

<!-- p.74 -->
5
MULTI-DIMENSIONAL RD DESIGNS
c1 < x < c2 can only be exposed to cutoffs c1 or c2 but not c3, and all units exposed to the
highest cutoff c3 must have score higher than or equal to c2. In general, with cumulative cutoffs,
the subpopulations of units exposed to different cutoffs will have systematically different values
of the running variable. If the score is related to the potential outcomes, as is common, the type
of units exposed to one cutoff may thus be different from the type of units exposed to a different
cutoff, which may lead to important heterogeneity in treatment effects, and even lack of meaningful
comparability across treatment effects.
Finally, the subpopulations exposed to the different cutoffs are well-defined in the non-cumulative
case but are ambiguously defined in the cumulative case. When cutoffs are non-cumulative as in
the scenario in Figure 5.1a, every unit is exposed to exactly one cutoff, and the subpopulations
exposed to each cutoff c1, c2, . . . , cJ are defined straightforwardly by selecting units with Ci = c1,
Ci = c2, . . ., Ci = cJ. In contrast, when cutoffs are cumulative, the same unit may be exposed to
two cutoffs. For example, in Figure 5.1b, the unit with Xi = x is above the cutoff c1 and below
the cutoff c2. Thus, a cutoff-specific analysis of c1 may include this unit as a treated unit, while a
cutoff-specific analysis of c2 may include the same unit as a control. This would lead the estimated
cutoff-specific effects to be correlated with each other, in addition to altering the interpretation of
the treatment effects. To avoid this, researchers can calculate some midpoint between c1 and c2
such as c21 = c2−c1
2
or c21 = median(Xi : c1 ≤Xi < c2), and use units with Xi ≤c21 in the analysis
of the effect at c1, and units with Xi > c21 in the analysis of the effect at c2.
Assigned to
control
Assigned to
treatment
c1
x
Panel I: Units exposed to cutoff c1
Assigned to
control
Assigned to
treatment
x
c2
Panel II: Units exposed to cutoff c2
Assigned to
control
Assigned to
treatment
A unit with X=x may
face any cutoff
x
c3
Score (X)
Panel III: Units exposed to cutoff c3
Non-Cumulative Cutoffs
(a) Non-cumulative Cutoffs
Units exposed to
c1
Units exposed to
c1 and c2
Units exposed to
c2 and c3
Units exposed to
c3
Assigned to
treatment A
Assigned to
treatment B
Assigned to
treatment C
Assigned to
treatment D
A unit with X=x
may not face c3
c1
x
c2
c3
Score (X)
Units exposed to cutoffs c1, c2, and c3
Cumulative Cutoffs
(b) Cumulative Cutoffs
Figure 5.1: Non-cumulative vs. Cumulative Cutoffs in Multi-Cutoff RD Design
72

<!-- p.75 -->
5
MULTI-DIMENSIONAL RD DESIGNS
5.1.2
Multi-Cutoff Treatment Effects
One direct consequence of the multi-dimensionality of the Multi-Cutoff RD design is that we can
define multiple average treatment effects of interest. We discuss three kinds of parameters: cutoff-
specific effects that capture the average treatment effect for units exposed to one of the multiple
cutoffs, a pooled effect that combines all observations into a single RD parameter by normalizing
the score, and extrapolated RD effects for values of the score in between the cutoffs.
Cutoff-specific Treatment Effects
When cutoffs are non-cumulative, the cutoff-specific RD treatment effects are defined anal-
ogously to the standard one-dimensional RD effects. For example, focusing on sharp treatment
effects for c ∈C,
τSRD(c) ≡E[Yi(1) −Yi(0)|Xi = c, Ci = c]
within the continuity-based framework, and
θSRD(c) ≡
1
NWc
X
i:Xi∈Wc
EWc [Yi(1) −Yi(0)] ,
within the local randomization framework, where Wc = [c −w, c + w] is a window around the
specific cutoff c, NWc denotes the number of units with Xi ∈Wc, and EWc is defined as in Section
2 for each Wc.
The interpretation of these treatment effects follows closely the interpretation of the effect in
the standard single-cutoff RD design: it is the average change in outcomes that would be observed
near the cutoff if we changed the status of all units exposed to cutoff c from control to treated.
Because each of the effects τSRD(c) and θSRD(c) focuses on the subpopulation of units exposed to the
cutoff c, a cutoff-specific analysis allows researchers to explore the heterogeneity of the treatment
effect across the subpopulations exposed to different cutoffs. Figure 5.2 illustrates a hypothetical
continuity-based Multi-Cutoff RD design with two non-cumulative cutoffs. The figure shows the two
cutoff-specific effects, τSRD(c1) and τSRD(c2), as well as two infeasible effects τc2(c1) (effect at cutoff
c1 for the subpopulation exposed to cutoff c2) and τc1(c2) (effect at cutoff c2 for the subpopulation
exposed to cutoff c1). (The notation τc(x) will be explained when we discuss extrapolation effects
below.)
Estimation, inference, and falsification for τSRD(c) and θSRD(c) can be implemented using the
one-dimensional continuity-based methods discussed in Foundations and the one-dimensional local
randomization methods discussed in Section 2, respectively. These methods are implemented by
considering each subsample defined by all units i with Ci = c, for c ∈C, and analyzing each
subsample separately. These effects can then be collected for further analysis and interpretation
under additional conditions.
Restricting the analysis to units with cutoff equal to c, a continuity-based analysis can be based
73

<!-- p.76 -->
5
MULTI-DIMENSIONAL RD DESIGNS
Population Exposed
to Cutoff c1
Population Exposed
to Cutoff c2
µ1c1(x)
µ0c1(x)
µ1c2(x)
µ0c2(x)
τSRD(c1)
τSRD(c2)
τc1(c2)
τc2(c1)
c1
c2
Score (x)
Outcome
Figure 5.2: Multi-Cutoff RD Design with Two Non-cumulative Cutoffs
on the standard single-cutoff identification result for the Sharp RD design,
τSRD(c) = lim
x↓c E[Yi|Xi = x, Ci = c] −lim
x↑c E[Yi|Xi = x, Ci = c],
and a local randomization analysis can be based on the analogous result
θSRD(c) =
1
NWc
X
i:Xi∈Wc
EWc

TiYi
PWc[Ti = 1]

−
1
NWc
X
i:Xi∈Wc
EWc

(1 −Ti)Yi
1 −PWc[Ti = 1]

,
where NWc, PWc and EWc are defined as in Section 2 for each Wc, c ∈C. Plug-in estimators and
related inference procedures proceed as discussed in previous sections.
Cutoff-specific treatment effects can also be defined when the cutoffs are cumulative. Denoting
the different values or doses of the treatment as tj, j = 0, 1, . . . , J, the treatment level variable
is Li = PJ
j=1(tj −tj−1)1(Xi ≥cj) ∈{t1, t2, . . . , tJ} with t−1 = 0. This assignment rule is an
RD assignment because for each cutoff the assignment of treatment still obeys the rule Ti(c) =
1(Xi ≥c). It follows that τSRD(c) and θSRD(c) continue to have the same interpretation as before
with the caveat that now each treatment effect is defined relative to the previous treatment level
in a cumulative way. As discussed above, observations that are exposed to two different cutoffs
can be used to estimate two different but consecutive treatment effects. For example, a unit with
score cj < Xi < cj+1 will receive treatment dosage tj and could be used both as a treatment
unit when estimating τSRD(cj) and as a control unit when estimating τSRD(cj+1). As a result, cutoff-
specific estimators may not be independent, although the dependence disappears if the bandwidths
74

<!-- p.77 -->
5
MULTI-DIMENSIONAL RD DESIGNS
or window lengths are chosen so that they do not overlap across cutoffs, which implies that units
contribute to estimation and inference for only one cutoff. Once the observations have been assigned
to each cutoff under analysis, local polynomial or local randomization methods can be applied cutoff
by cutoff.
Normalized-and-pooled Treatment Effects
It is also common to define a single treatment effect for all units after normalizing the score. We
define the normalized score ˜Xi = Xi −Ci, pool all observations using the normalized score instead
of the original score, and use zero as the cutoff for all observations. The treatment assignment
indicator is therefore Ti = 1(Xi −Ci ≥0) = 1( ˜Xi ≥0) for all units. This normalizing-and-pooling
strategy combines all observations exposed to different cutoffs into a single parameter, called the
normalized-and-pooled RD treatment effect. For example, for the continuity-based Sharp RD case,
this treatment effect is
τ P
SRD = lim
x↓0 E[Yi| ˜Xi = x] −lim
x↑0 E[Yi| ˜Xi = x].
Like in the cutoff-specific case, estimation and inference for τ P
SRD can proceed in the same way as
in the standard Sharp RD design with a single cutoff, using the methods discussed in Foundations
with ˜Xi as the score and c = 0 as the cutoff. The local randomization parameter can be defined
analogously using the notation introduced in Section 2:
θP
SRD =
1
N ˜
W
X
i: ˜
Xi∈˜
W
E ˜
W
h
TiYi
P ˜
W[Ti = 1]
i
−
1
N ˜
W
X
i: ˜
Xi∈˜
W
E ˜
W
h
(1 −Ti)Yi
1 −P ˜
W[Ti = 1]
i
,
where ˜
W = [−w, w] for w > 0, N ˜
W denotes the number of observations with normalized score ˜Xi
within ˜
W, and P ˜
W[·] and E ˜
W[·] denote probability and expectations computed conditionally for
those units with normalized score ˜Xi within ˜
W.
Under regularity conditions, these pooled treatment effects are equal to a weighted average
of the corresponding cutoff-specific RD treatment effects. For example, in the continuity-based
framework,
τ P
SRD =
X
c∈C
τSRD(c)ω(c),
ω(c) ≡P[Ci = c| ˜Xi = 0] =
fX|C(c|c)P[Ci = c]
P
c∈C fX|C(c|c)P[Ci = c]
with fX|C(x|c) denoting the conditional density of the score given the cutoff. In the local random-
ization framework, a similar representation of θP
SRD as a weighted average of θSRD(c), c ∈C, can be
derived. These results show that the cutoff-specific effects that contribute the most to τ P
SRD and θP
SRD
are those whose cutoffs have a relatively high number of observations near them.
Extrapolation Treatment Effects
It is also possible to define extrapolation parameters, which capture the effect of the treatment
at values of the score other than the cutoff c ∈C. These parameters are useful because they allow
75

<!-- p.78 -->
5
MULTI-DIMENSIONAL RD DESIGNS
researchers to learn about the effect of the treatment for units whose score values are not necessarily
close to the specific cutoff used for treatment assignment. Because the treatment assignment is still
based on the RD rule, the fundamental problem of causal inference makes it impossible to learn
about effects arbitrarily far away from the cutoff in the absence of additional assumptions. We
discuss one possible assumption that explicitly exploits the presence of multiple cutoffs.
We focus on the continuity-based Sharp RD case for simplicity. Letting the treatment effect
include an additional subscript indicating the cutoff to which units are exposed, we define
τc(x) ≡E[Yi(1) −Yi(0)|Xi = x, Ci = c] = µ1,c(x) −µ0,c(x),
where µ1,c(x) = E[Yi(1)|Xi = x, Ci = c] and µ0,c(x) = E[Yi(0)|Xi = x, Ci = c] denote the regression
functions of the potential outcomes under treatment and control, respectively, for a given cutoff c.
This notation separates the cutoff to which each population is exposed (c subindex) from the value
of the score being conditioned on (x argument). In the Multi-Cutoff RD design, τc(x) is the average
treatment effect that a population exposed to cutoff c would exhibit at the score value x. For a
fixed cutoff c, this parameter captures how the average treatment effect varies for a subpopulation
as the score changes. Our previously defined continuity-based Sharp RD parameter τSRD(c) is thus
τc(c).
Suppose we have two cutoffs, c1 and c2, with c2 > c1. This means that there are two subpopu-
lations: units exposed to the low cutoff, c1, and units exposed to the high cutoff, c2. The standard
RD effects at each cutoff are τc1(c1) and τc2(c2), which are easily estimated with the methods al-
ready discussed. In contrast, the problem of extrapolation is to study an effect such as τc1(x), for
c1 < x ≤c2, that is, the average effect of the treatment at a score value away from the cutoffs
for the subpopulation of units exposed to the low cutoff c1. The main challenge to identification
is that all units exposed to the cutoff c1 are treated for values of the score above c1. That is, for
x ∈(c1, c2], the treatment response function µ1,c1(x) and the control response function µ0,c2(x) are
estimable, while the needed control response of the population exposed to c1, µ0,c1(x), is not.
A natural approach to identify and estimate τc1(x) = µ1,c1(x) −µ0,c1(x) for c1 < x ≤c2 is to
use the control group of the subpopulation of units exposed to cutoff c2 to learn about µ0,c1(x)
under appropriate conditions. A na¨ıve approach would assume µ0,c2(x) = µ0,c1(x), that is, the
control response of the units exposed to c1 at x would have been the same as the control response
of the units exposed to c2 at x. This assumption would ignore any systematic differences between
both subpopulations; it would be valid if, for example, the cutoffs were randomly assigned to units.
An alternative assumption is that any pre-existing differences between the two subpopulations are
constant for all values of the score. Then, we can use the “bias” or difference B(c1) ≡µ0,c2(c1) −
µ0,c1(c1), which is estimable from the data, to calculate the difference B(x) ≡µ0,c2(x)−µ0,c1(x) for
c1 < x ≤c2, because such difference is assumed constant, B(c1) = B(x). The assumption, which
is illustrated in Figure 5.3, is analogous to the “parallel trends” assumption in the difference-in-
76

<!-- p.79 -->
5
MULTI-DIMENSIONAL RD DESIGNS
differences design. With this assumption, we obtain the identification result
τc1(x) = µ1,c1(x) −{µ0,c2(x) + µ0,c1(c1) −µ0,c2(c1)} ,
x ∈(c1, c2],
where estimation and inference for the four conditional expectations can be conducted with the
local polynomial methods discussed in Foundations at boundary and interior points (for example,
c1 is a boundary point for estimation of µ0,c1(c1) but an interior point for estimation of µ0,c2(c1)).
An analogous assumption can be invoked in a window around the cutoff to identify, estimate, and
conduct inference on extrapolation RD treatment effects using local randomization methods.
µ1c1(x)
µ0c1(x)
µ1c2(x)
µ0c2(x)
τc1(c1)
τc1(x)
B(x)
B(c1)
c1
c2
Score (x)
Outcome
Figure 5.3: Multi-Cutoff RD Extrapolation with Constant Bias (B(c1) = B(x)).
5.1.3
The Effect of Financial Aid on Post-Secondary Education Attainment with
Multiple Cutoffs
We illustrate the analysis of Multi-Cutoff RD designs with the Londo˜no-V´elez, Rodr´ıguez, and
S´anchez (2020) application. As in Section 3, we keep the subset of students in the 2014 cohort
whose SABER 11 score is above the merit cutoff, which results in an RD design with a single
score—the SISBEN wealth index. Recall that SPP program eligibility was assigned according to
three different cutoffs that varied with the student’s area of residence: 40.75 in rural areas, 57.21
in the fourteen main metropolitan areas, and 56.32 in the rest of the urban areas. For simplicity
of exposition, we ignore compliance issues and focus on intention-to-treat effects, using a Sharp
Multi-Cutoff RD design where the running variable is the SISBEN wealth score, the cutoff varies
by region, and the treatment is eligibility to receive the SPP program. As before, the outcome of
77

<!-- p.80 -->
5
MULTI-DIMENSIONAL RD DESIGNS
interest is an indicator equal to one if the student enrolled in a HEI immediately after program
eligibility.
Table 5.1 shows the three different cutoff values, the number of observations exposed to each
cutoff, and the maximum and minimum SISBEN score for the subpopulation exposed to each cutoff.
Subpopulation
Cutoff
Sample Size
Min Xi
Max Xi
Area 1 (14 metropolitan areas)
57.21
11,238
.98
83.15
Area 2 (other urban areas)
56.32
10,053
1.78
91.91
Area 3 (rural areas)
40.75
1,841
2.89
84.23
Table 5.1: Subpopulations exposed to different cutoffs—SPP data
Because SPP eligibility is given to students with wealth below the cutoffs, we multiply all cutoffs
and all scores by −1 to follow the convention that the active treatment is assigned to units above
the cutoff. The analysis can be implemented with rdrobust after subsetting the data accordingly,
or with rdmulti, which employs rdrobust to perform estimation, inference, and plotting in Multi-
Cutoff RD designs. We begin by plotting the data using rdplot for the cutoff Ci = 57.21 and
rdmcplot for all three cutoffs. Figure 5.4a employs a global linear (p = 1) polynomial fit to avoid
Runge’s phenomenon near the cutoff and for comparability with the accompanying Figure 5.4b,
which reports all cutoffs in a single plot also employing a linear global fit (this figure uses half of
the mimicking variance optimal number of bins, JMV
+ and JMV
−, to reduce the overall cluttering and
improve visualization).
0.00
0.25
0.50
0.75
1.00
−80
−60
−40
−20
0
Distance to SISBEN cutoff
Enrollment in any HEI
(a) Cutoff Ci = 57.21 (JMV
−, JMV
+ , p = 1)
0.00
0.25
0.50
0.75
1.00
−75
−50
−25
0
Distance to SISBEN cutoff
Enrollment in any HEI
(b) All Cutoffs (JMV
−/2, JMV
+ /2, p = 1)
Figure 5.4: RD Plots—SPP data
We now use rdrobust to conduct cutoff-specific and normalizing-and-pooling analyses. We first
estimate the RD effect of SPP eligibility on HEI enrollment for the subpopulation of students
78

<!-- p.81 -->
5
MULTI-DIMENSIONAL RD DESIGNS
exposed to the highest cutoff of 57.21 (SISBEN Area 1), using rdrobust with default specifications
(local linear, common MSE bandwidth, and triangular weights) only on the subset of observations
exposed to this cutoff.
R Snippet 5.1
> data.cut1 <- data[data$cutoff == -57.21, c("spadies_any", "sisben_score")]
> out <- rdrobust(data.cut1$spadies_any, data.cut1$sisben_score, c = -57.21)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.346
0.040
8.582
0.000
[0.267 , 0.426]
Robust
-
-
7.706
0.000
[0.269 , 0.452]
=============================================================================
In this subpopulation, students who are barely eligible to receive the SPP subsidy are 34.6
percentage points more likely to enroll in a HEI than students who are barely ineligible. The effect
is statistically distinguishable from zero, with a robust 95% confidence interval of approximately
[0.269, 0.452]. Although this analysis can be repeated for each cutoff using rdrobust for each
subpopulation, the analysis can be conducted more succinctly using rdmulti.
R Snippet 5.2
> out <- rdmc(data$spadies_any, data$sisben_score, data$cutoff)
Cutoff-specific RD estimation with robust bias-corrected inference
================================================================================
Cutoff
Coef.
P-value
95% CI
hl
hr
Nh
Weight
================================================================================
-57.210
0.346
0.000
0.269
0.452
5.083
5.083
2495
0.384
-56.320
0.203
0.000
0.112
0.282
10.605
10.605
3471
0.534
-40.750
0.209
0.112
-0.042
0.408
8.790
8.790
531
0.082
--------------------------------------------------------------------------------
Weighted
0.259
0.000
0.198
0.319
.
.
6497
.
Pooled
0.269
0.000
0.221
0.328
9.041
9.041
7785
.
================================================================================
The first three rows show the cutoff-specific effects, which can be directly reproduced by using
rdrobust on the subset of the observations exposed to each individual cutoff. The results in the
first row therefore coincide with the rdrobust output for the subpopulation of students in Area
1 just shown. The last two rows show two different versions of the normalized-and-pooled Multi-
Cutoff RD effect. The Pooled row displays the normalizing-and-pooling effect, which can also be
implemented with rdobust by first creating the normalized score and then using it with a cutoff of
zero. We illustrate this next.
79
