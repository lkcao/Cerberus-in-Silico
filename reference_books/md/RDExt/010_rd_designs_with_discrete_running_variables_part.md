# RD Designs with Discrete Running Variables (part 2/2)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 68-72. Cite as [RDExt/010_rd_designs_with_discrete_running_variables_part.md p.N].

<!-- p.68 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
measured in years, and the outcome is overall health, the difference between E[Yi(0)|Xi = x−1] and
E[Yi(0)|Xi = c] may be considerable if one extra year of age at 64 is enough to affect overall average
health.
Our discussion shows that, when the score is discrete, the local randomization approach for RD
analysis does not typically require choosing a window in most applications, because the researcher
knows the exact location of the minimum window around the cutoff: W = [x−1, c]. Crucially, if local
randomization holds, then it must hold for the smallest window in the absence of design failures
such as manipulation of the running variable. As shown in Table 4.1, in the academic probation
application the original score has a mass point at zero where all observations are control (because
they reach the minimum GPA required to avoid probation), and the mass point immediately be-
low it occurs at −0.01, where all students are placed on probation because they fall short of the
threshold to avoid probation. Thus, the smallest window around the cutoff in the scale of the
original score is W = [0.00, −0.01]. In the scale of the transformed score, the minimum window is
W = [−0.000005, 0.01].
Regardless of the scale used, the important point is that the minimum window around the cutoff
in a local randomization analysis of an RD design with a discrete score is precisely the interval
between the two consecutive mass points where the treatment status changes from zero to one.
The particular values taken by the score are irrelevant, as the analysis will proceed to assume that
the treated and control groups were assigned to treatment as-if randomly, and will typically make
the exclusion restriction assumption that the particular value of the score has no direct impact on
the outcome of interest. Moreover, the location of the cutoff is no longer meaningful, as any cutoff
value between the minimum value of the score on the treated side and the maximum value of the
score on the control side will produce identical treatment and control groups. Once the researcher
finds the treated and control observations located at the two mass points around the cutoff, the
local randomization analysis can proceed as explained in Section 2.
In applications where the smallest window contains too few observations, estimation of θSRD for
W = [x−1, c] will not be possible. In such cases, researchers can use the covariate-based window
selection procedure discussed in Section 2 to select a larger window with enough observations
where pre-treatment covariates are balanced, enlarging the window one mass point at a time in
each direction.
Finally, in some applications it may be of interest to redefine the parameter to θSDS = E[Yi(1)|Xi =
c] −E[Yi(0)|Xi = x−1] (where SDS refers to sharp discrete score and we are again using random
potential outcomes for simplicity). This parameter is always nonparametrically identifiable and it
explicitly indicates the inability to identify E[Yi(0)|Xi = c] without additional assumptions. With-
out invoking the local randomization assumptions, however, the interpretation of this parameter
can only be descriptive, not causal.
We proceed to illustrate the local randomization analysis using the academic probation example.
We first conduct a falsification analysis to determine whether the assumption of local randomization
66

<!-- p.69 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
in the window [−0.00005, 0.1] seems consistent with the empirical evidence. We conduct a binomial
hypothesis test to test whether the density of observations in this window is consistent with the
density that would have been observed in a series of unbiased coin flips.
R Snippet 4.8
> binom.test(67, 275, 1/2)
As shown previously in Table 4.1, there are 208 control observations immediately below the
cutoff and 67 above the cutoff. In other words, there are 208 students who get exactly the minimum
GPA needed to avoid probation, and 67 students who get the maximum possible GPA that still
places them on probation. The number of control observations is roughly three times higher than the
number of treated observations, a ratio that is inconsistent with the assumption that the probability
of treatment assignment in this window was 1/2—the p-value of the Binomial test (not shown) is
indistinguishable from zero.
Although these results alone do not imply that the local randomization RD assumptions are
violated, the imbalance in the number of observations is consistent with what one would expect if
students were actively avoiding probation (presumably an undesirable outcome). The results raise
some concern that students may have been aware of the probation cutoff, and may have tried
to appeal their final GPA in order to avoid being placed on probation. This may justify seeking
additional qualitative evidence; for example, it would be helpful to know whether there is a record
of requests for GPA modifications, and whether those requests were more likely among students
whose GPAs would have just placed them on probation.
It is also possible that, given the typical number of courses taken by students, the typical grades
given in each course, and the number of credits associated with each course, GPA values are not all
equally likely. In particular, if obtaining a GPA of 1.50 or 1.60 were more likely than obtaining a
GPA of 1.49 or 1.59, we would expect to see fewer students just assigned to the probation treatment
than just assigned to the control. Investigating this issue is beyond the scope of our practical guide,
but we note that if the probabilities of obtaining different GPA values could be approximated
or estimated, one could implement the local randomization framework using these probabilities
instead of assuming that both GPA values in the window around the cutoff are equally likely. This
might also resolve imbalances in pre-determined covariates, which would be expected to occur if
the wrong probabilities are used.
Strictly speaking, an imbalanced number of observations would not pose any problems if the
types of students in the treated and control groups were on average similar. To establish whether
treated and control students at the cutoff are similar in terms of observable characteristics, we
use rdrandinf to estimate the RD effect of probation on the predetermined covariates introduced
above. A summary of the results is reported in Table 4.3. Treated and control students seem
indistinguishable in terms of prior high school grade, total number of credits, age, sex, and place
of birth. The minimum p-value is 0.138, which is slightly smaller than our recommended value of
67

<!-- p.70 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
0.15, but still considerably larger than conventional levels.
Variable
Mean of
Mean of
Diff-in-Means
Fisherian
Number of
Controls
Treated
Statistic
p-value
Observations
High school grade percentile
29.13
33.13
4.01
0.17
275
Credits attempted in first year
4.23
4.33
0.10
0.14
275
Age at entry
18.79
18.70
−0.09
0.36
275
Male
0.38
0.42
0.03
0.67
275
Born in North America
0.88
0.84
−0.04
0.40
275
Table 4.3: RD Effects on Predetermined Covariates—Academic Probation data
In order to compare the smallest window around the cutoff including only two mass points
to slightly larger windows, we employ the window selector discussed in Section 2. This selector
considers a sequence of nested windows, starting with the smallest, and in each window conducts
balance tests for each covariate specified. We use the command rdwinselect with the default
randomization inference method for the difference in means test statistic:
R Snippet 4.9
> Z <- data[, c("hsgrade_pct", "totcredits_year1", "age_at_entry", "male", "bpl_north_america")]
> out <- rdwinselect(X, Z, seed = 50, wmin = 0.01, wstep = 0.01, cutoff = 5e-06, level = 0.135)
================================================================================
Window
p-value
Var. name
Bin.test
Obs<c
Obs>=c
================================================================================
-0.0100
0.0100
0.138 totcredits_year
0.000
208
67
-0.0200
0.0200
0.000 totcredits_year
0.000
273
189
-0.0300
0.0300
0.010 totcredits_year
0.000
345
236
-0.0400
0.0400
0.000 totcredits_year
0.000
452
326
-0.0500
0.0500
0.077 totcredits_year
0.000
587
365
-0.0600
0.0600
0.033 totcredits_year
0.000
656
430
-0.0700
0.0700
0.240
male
0.000
740
583
-0.0800
0.0800
0.280 bpl_north_ameri
0.000
807
638
-0.0900
0.0900
0.177 totcredits_year
0.000
964
719
-0.1000
0.1000
0.075 totcredits_year
0.000
1038
854
================================================================================
Recommended window is [-0.01;0.01] with 275 observations (208 below, 67 above).
The empirical results show that the minimum p-value in the smallest window is 0.138, as we had
seen in Table 4.3. The results also show that as soon as we consider the next largest window, the
minimum p-value drops to less than 0.00005, suggesting the treated and control students are not
comparable in larger windows around the cutoff. Given this, we only report the outcome analysis
in the smallest window.
We investigate the local randomization RD treatment effect on the main outcome of interest
using rdrandinf.
68

<!-- p.71 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
R Snippet 4.10
> out <- rdrandinf(nextGPA, X, wl = -0.005, wr = 0.01, seed = 50)
================================================================================
Finite sample
Large sample
------------------
-----------------------------
Statistic
T
P>|T|
P>|T|
Power vs d =
0.434
================================================================================
Diff. in means
0.234
0.057
0.051
0.952
================================================================================
The difference-in-means between the 208 control students and the 67 treated students in the
smallest window around the cutoff is 0.234 grade points, remarkably similar to the continuity-based
local polynomial RD effects of 0.224 and 0.246 that we found using the raw and aggregated data,
respectively. Moreover, we can reject the null hypothesis of no effect at 6% level using both the
Fisherian and the large-sample inference approaches. This shows that the results for next term
GPA are generally robust: we found similar results using the 208+67 = 275 observations closest to
the cutoff in a local randomization analysis, the total 40, 582 observations using a continuity-based
analysis, and the 429 collapsed observations in a continuity-based analysis.
4.5
Further Reading
Lee and Card (2008) discuss alternative local polynomial methods in the continuity-based RD
framework when the running variable is discrete. Dong (2015) and Barreca, Lindo, and Waddell
(2016) discuss issues of rounding and heaping in the running variable. Cattaneo, Frandsen, and
Titiunik (2015, Section 6.2) discuss explicitly the connections between discrete scores and the
local randomization approach; see also Cattaneo, Titiunik, and Vazquez-Bare (2017). Cattaneo
and Titiunik (2022) review other methods and extensions.
69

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
