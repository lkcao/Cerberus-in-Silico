# RD Designs with Discrete Running Variables (part 1/2)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 58-67. Cite as [RDExt/009_rd_designs_with_discrete_running_variables_part.md p.N].

<!-- p.58 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
4
RD Designs with Discrete Running Variables
The canonical continuity-based RD design assumes that the score that determines treatment as-
signment is a continuous random variable. A random variable is continuous when it can take an
uncountable number of values. For example, a share such as a party’s proportion of the vote is
continuous because it can take any value in the [0, 1] interval. In practical terms, when the score
is continuous, all the observations in the dataset have distinct score values—i.e., there are no ties.
In contrast, a discrete score such as date of birth can only take a finite number of values; as a
result, a random sample of a discrete running variable will exhibit “mass points”—that is, many
observations share the same value of the score.
When the RD score is not a continuous random variable, the continuity-based local polynomial
methods we discussed in Foundations are not directly applicable. This is practically important
because many RD applications have a discrete score. The key issue when deciding how to analyze
an RD design with a discrete score is the number of distinct mass points. Local polynomial methods
will behave essentially as if each mass point is a single observation; therefore, if the score is discrete
but the number of mass points is sufficiently large (and ideally close to the cutoff), then using local
polynomial methods may still be appropriate under reasonable assumptions. In contrast, if the
number of mass points is small (and sparse, away from the cutoff), then local polynomial methods
will not be directly applicable in the absence of more restrictive assumptions. In this case, analyzing
the RD design using the local randomization approach is a natural alternative. When the score is
discrete, the local randomization approach has the advantage that the window selection procedure is
often no longer needed, as the smallest window is well-defined and typically has enough observations.
In both cases, the discreteness of the running variable leads to unavoidable extrapolation to the
cutoff, a point that must be taken into account when interpreting the continuity-based and the
local randomization RD treatment effects.
We devote the rest of this section to discuss an empirical RD example with a discrete running
variable in order to illustrate how identification, estimation, and inference can be modified when
the dataset contains multiple observations with the same value of the RD score. We illustrate how
to count the number of mass points, how to implement a continuity-based analysis using both the
raw and collapsed data, and how to implement a local randomization analysis in the smallest (or a
small) window around the cutoff.
4.1
The Effect of Academic Probation on Future Academic Achievement
We analyze the study by Lindo, Sanders, and Oreopoulos (2010), who used an RD design to inves-
tigate the impact of placing students on academic probation on their future academic performance.
Our choice of an education example is intentional. The origins of the RD design can be traced to
the education literature, and RD methods continue to be used extensively in education because in-
terventions such as scholarships or remedial programs are often assigned on the basis of a test score
56

<!-- p.59 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
and a fixed approving threshold. Moreover, despite being continuous in principle, it is common for
test scores and grades to be discrete in practice.
This application analyzes a policy at a Canadian university that places students on academic
probation when their grade point average (GPA) falls below a threshold. The treatment involves
setting a standard for the student’s future academic performance: a student who is placed on
probation in a given term must improve her GPA in the next term according to campus-specific
standards, or face suspension. Thus, in this RD design, the unit of analysis is the student, the score
is the student’s GPA, the treatment of interest is placing the student on probation, and the cutoff
is the GPA value that triggers probation placement. Students come from three different campuses.
In campuses 1 and 2, the cutoff is 1.5; in campus 3 the cutoff is 1.6. In their original analysis,
Lindo, Sanders, and Oreopoulos (2010) normalized the score, centering each student’s GPA at the
appropriate cutoff, and pooling the observations from the three campuses in a single dataset. (This
approach is standard in Multi-Cutoff RD design settings, as we discuss in Section 5.) The resulting
running variable is, therefore, the difference between the student’s GPA and the cutoff; this variable
ranges from −1.6 to 2.8, with negative values indicating that the student was placed on probation,
and positive values indicating that the student was not placed on probation, with a cutoff of zero.
There are 40, 582 student-level observations coming from the 1996–2005 period. The outcome
we analyze is the GPA obtained by the student in the term immediately after he was placed on
probation (Next Term GPA). Naturally, this variable is only observed for students who decide to
continue at the university; thus, the effects of probation on this outcome must be interpreted with
caution, as the decision to leave the university may itself be affected by the treatment. (The original
study contains an analysis of the effects of the treatment on dropout rates; we omit this outcome
to simplify our illustration.) We also investigate some predetermined covariates: the percentile of
the student’s average GPA in standard high school classes (hsgrade pct), the total number of
credits for which the student enrolled in the first year (totcredits year1), the student’s age at
entry (age), an indicator for whether the student is male (male), and an indicator for whether the
student was born in North America (bpl north america).
4.2
Counting the Number of Mass Points in the RD Score
The crucial issue in the practical analysis of RD designs with discrete scores is the number of mass
points (i.e., unique values) that actually occur in the dataset. When this number is large, it may
be possible to apply continuity-based methods for RD analysis, after changing the interpretation
of the treatment effect of interest and imposing additional assumptions enabling extrapolation. In
contrast, when the number of unique score values is either moderately small or very small, a local
randomization approach may be more appropriate. With few mass points, local or global polynomial
fitting will be useful only as an exploratory strategy but not as a formal method of analysis, unless
the researcher is willing to impose strong parametric assumptions. Therefore, the first step in the
analysis of an RD design with a discrete running variable is to analyze the empirical distribution of
57

<!-- p.60 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
the score and determine (i) the total number of observations, (ii) the total number of mass points,
and (iii) the total number of observations per mass point. We illustrate this step with the academic
probation application.
Since only students who have a GPA below a threshold are placed on probation, the treatment
is administered to students whose GPA is to the left of the cutoff. It is customary to define the RD
treatment indicator as equal to one for units whose score is greater than the cutoff. To conform
to this convention, we multiply the original running variable (the distance between GPA and the
campus cutoff) by −1, so that students placed on probation are now above the cutoff. For example,
a student who has Xi = −0.2 in the original score is placed on probation because her GPA is 0.2
units below the threshold. The value of the transformed running variable for this treated student
is ˜Xi = 0.2. Moreover, since we define the treatment as 1( ˜Xi ≥0), this student will now be placed
above the cutoff. The only caveat is that we must shift slightly those students whose original GPA
is exactly equal to the cutoff (and thus are not placed on probation), since for these students the
original normalized running variable is exactly zero and thus multiplying by −1 does not alter their
score. In the scale of the transformed variable, we need these students to be below zero to continue
to assign them to the control (i.e., non-probation) condition. We manually change the score of
students who are exactly at zero to Xi = −0.000005 so that the rule 1( ˜Xi ≥0) correctly identifies
treated and control students. A histogram of the transformed running variable is shown in Figure
4.1a.
0
500
1000
1500
2000
−3
−2
−1
0
1
Normalized GPA
Number of Observations
(a) Histogram
0
1
2
3
4
−0.2
−0.1
0.0
0.1
0.2
Normalized GPA
Next Term GPA (normalized)
(b) Scatter plot
Figure 4.1: Distribution of Score and Outcome—Academic Probation Data
We first check how many total observations we have in the dataset, that is, how many observa-
tions have a non-missing value of the score.
R Snippet 4.1
> length(X[!is.na(X)])
[1] 40582
The total sample size in this application is large: 40, 582 observations. However, because the
58

<!-- p.61 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
running variable is discrete, the crucial step is to calculate how many mass points we have.
R Snippet 4.2
> length(unique(X))
[1] 429
The 40, 582 total observations in the dataset take only 429 distinct values. This means that,
on average, there are roughly 95 observations per value. To have a better idea of the density of
observations near the cutoff, Table 4.1 shows the number of observations for the six mass points
closest to the cutoff; this table also illustrates how the score is transformed. Since the original score
ranges between −1.6 and 2.8, our transformed score ranges from −2.8 to 1.6. Both the original and
the transformed running variables are discrete, because the GPA increases in increments of 0.01
units and there are many students with the same GPA value. For example, there are 72 students
who are 0.02 GPA units above the cutoff. Of these 72 students, 41 + 5 = 46 have a GPA of 1.52
(because the cutoff in Campuses 1 and 2 is 1.5), and 26 students have a GPA of 1.62 (because the
cutoff in Campus 3 is 1.6). The same phenomenon of multiple observations with the same value of
the score occurs at all other values of the score; for example, there are 208 students who have a
value of zero in the original score (and −0.000005 in our transformed score).
Original
Transformed
Treatment
Number of Observations
Score
Score
Status
All Campuses
Campus 1
Campus 2
Campus 3
...
...
...
...
...
...
...
0.02
−0.02
Control
72
41
5
26
0.01
−0.01
Control
65
23
13
29
0.00
−0.000005
Control
208
94
50
64
−0.01
0.01
Treated
67
28
10
29
−0.02
0.02
Treated
122
52
29
41
−0.03
0.03
Treated
47
16
4
27
...
...
...
...
...
...
...
Table 4.1: Observations at Closest Mass Points—Academic Probation data
4.3
Using the Continuity-Based Approach when the Number of Mass Points is
Large
When the number of mass points in the discrete score is sufficiently large, we can use the continuity-
based approach to RD analysis that we discussed extensively in Foundations. The academic proba-
tion application illustrates a case in which a continuity-based analysis might be possible, since the
total number of mass points is 429, a moderate value. Because there are mass points, extrapolation
59

<!-- p.62 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
between these points is unavoidable; however, in practical terms, this is no different from analyzing
a dataset from any continuous score RD design with a sample of size 429.
We start with a falsification analysis, doing a continuity-based density test and a continuity-
based analysis of the effect of the treatment on predetermined covariates. First, we use rddensity
to test whether the density of the score is continuous at the cutoff.
R Snippet 4.3
> out <- rddensity(X, bino = FALSE)
The p-value is 0.082, and we fail to reject the hypothesis that the density of the score changes
discontinuously at the cutoff point at the conventional 5% level. However, the p-value is below 10%,
suggesting a possible density imbalance. This is consistent with the local randomization binomial
density test that we discuss below, and with the jump from 208 to 67 observations in the mass
points closest to the cutoff shown in Table 4.1.
Next, we employ local polynomial methods to perform falsification analyses on several prede-
termined covariates. We use rdrobust with the default polynomial of order one. Because the focus
is on inference and not on point estimation, we select the bandwidth to be coverage-error (CER)
optimal. (For further discussion, see Section 5 in Foundations.)
Table 4.2 presents a summary of the results for the five predetermined covariates presented
above. The results indicate that the probation treatment has no effect on the covariates, with the
exception of totcredits year1, which has an associated p-value of 0.001, rejecting the hypothesis
of no effect at standard levels. The point estimate of the effect on this covariate (not shown,
estimated with MSE-optimal bandwidth) is small: treated students take an additional 0.08 credits
in the first year, but the average value of totcredits year1 in the overall sample is 4.43, with
a standard deviation of roughly 0.5. This covariate imbalance might require further investigation
if there were reasons to believe that small differences in prior credits could affect future academic
performance—but such investigation is beyond the scope of our illustration.
Variable
CER-Optimal
RD
Robust Inference
Number of
Bandwidth
Estimator
p-value
95% CI
Observations
High school grade percentile
0.30
1.43
0.28
[−1.25, 4.29]
5, 769
Credits attempted in first year
0.17
0.13
0.00
[0.05, 0.22]
3, 276
Age at entry
0.25
0.00
0.94
[−0.10, 0.10]
4, 590
Male
0.31
−0.02
0.49
[−0.08, 0.04]
5, 885
Born in North America
0.26
0.01
0.69
[−0.03, 0.05]
4, 875
Table 4.2: RD Effects on Predetermined Covariates—Academic Probation data
Next, we analyze the effect of being placed on probation on the outcome of interest, nextGPA,
the GPA in the following academic term. We first visualize the effect with an RD plot, shown in
60

<!-- p.63 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
Figure 4.2.
0
1
2
3
4
−3
−2
−1
0
1
Normalized GPA
Next Term GPA (normalized)
Figure 4.2: RD Plot: nextGPA—Academic Probation data
The RD plot suggests a negative relationship between the running variable and the outcome:
students who have a low GPA in the current term (and thus have a higher value of the running
variable) tend to also have a low GPA in the following term. The plot also shows that students with
scores just above the cutoff (who are just placed on probation) tend to have a higher GPA in the
following term relative to students who are just below the cutoff and just avoided probation. These
results are confirmed when we use a local linear polynomial and robust bias-corrected inference to
provide a formal statistical analysis of the RD effect.
R Snippet 4.4
> out <- rdrobust(nextGPA, X, kernel = "triangular", p = 1, bwselect = "mserd")
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.224
0.038
5.852
0.000
[0.149 , 0.299]
Robust
-
-
4.726
0.000
[0.126 , 0.304]
=============================================================================
As shown, students who are just placed on probation improve their GPA in the following term by
approximately 0.224 additional points, relative to students who just miss probation. The robust p-
61

<!-- p.64 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
value is less than 0.00005, and the robust 95% confidence interval ranges from 0.126 to 0.304. Thus,
the evidence indicates that, conditional on not leaving the university, being placed on academic
probation translates into an increase in future GPA. The point estimate of 0.224—obtained with
rdrobust within a MSE-optimal bandwidth of 0.470—is very similar to the effect of 0.23 grade
points found in the original study (which employed an ad-hoc bandwidth of 0.6).
To better understand this treatment effect, we may be interested in knowing the point estimate
for the controls and treated students separately. To see this information, we explore the information
returned by rdrobust.
R Snippet 4.5
> rdout <- rdrobust(nextGPA, X, kernel = "triangular", p = 1, bwselect = "mserd")
> print(rdout$beta_Y_p_l)
[1]
1.8444877 -0.6853278
This output shows the estimated intercept and slope from the two local regressions estimated
separately to the right (beta Y p r) and left (beta Y p l) of the cutoff. At the cutoff, the average
GPA in the following term for control students who just avoid probation is 1.844, while the average
future GPA for treated students who are just placed on probation is 2.068. The increase is the
estimated RD effect reported above, 2.068 −1.844 = 0.224. This represents approximately a 11%
GPA increase relative to the control group.
In some applications, it may be desirable to cluster the standard errors by every value of the
score. We implement this using the cluster option in rdrobust.
R Snippet 4.6
> clustervar <- X
> out <- rdrobust(nextGPA, X, vce = "hc0", cluster = clustervar)
> summary(out)
The conclusions remain essentially unaltered, as the 95% robust confidence interval changes
only slightly from [0.126, 0.304] to [0.140, 0.284]. The point estimate moves slightly from 0.224 to
0.221 because the MSE-optimal bandwidth with clustering shrinks to 0.428 from 0.470, and the
bias bandwidth also decreases (output not shown).
4.3.1
Interpreting Continuity-Based RD Analysis with Mass Points
Provided that the number of mass points in the score is reasonably large, it is possible to analyze
an RD design with a discrete score using the tools from the continuity-based approach. However,
it is important to understand how to correctly interpret the results from such analysis. We discuss
the academic probation application further, with the goal of clarifying these issues.
When there are mass points in the running variable, local polynomial methods for RD analysis
behave essentially as if we had as many observations as mass points. In other words, when applied to
62

<!-- p.65 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
an RD design with a discrete score, the effective number of observations used by continuity-based
methods is the number of mass points or distinct values, not the total number of observations.
In practical terms, this means that fitting a local polynomial to the raw data with mass points
is roughly equivalent to fitting a local polynomial to a “collapsed” version of the data where we
aggregate the original observations by the discrete score values, calculating the average outcome for
all observations that share the same score value. The total number of observations in the collapsed
dataset is equal to the number of mass points in the running variable.
More formally, suppose that the score variable takes on values {xK−, . . . , x−2, x−1, x0 = c, x1, x2,
. . . , xK+}, where K−denotes the number of unique values below the cutoff, K+ denotes the number
of unique values above the cutoff, and the cutoff c is assumed to be one of the possible values of the
score. The process of collapsing the data reduces the original observations to the pairs (xK−, ¯YK−),
. . . , (x−1, ¯Y−1), (c, ¯Yc), (x1, ¯Y1), . . . , (xK+, ¯YK+), where ¯Yk =
1
#{i:Xi=xk}
Pn
i=1 Yi · 1(Xi = xk) and
#{A} denotes the number of elements in the set A. The number of observations in this collapsed
dataset is K−+ K+ + 1. Once the collapsed dataset is constructed, the continuity-based analysis
can proceed as described in Foundations. The exception is the RD plot; instead of using data-driven
criteria to choose the number of bins, the most natural way of constructing the RD plot is to graph
the sample average of the outcome for each score value against the unique score values.
To illustrate this procedure with the academic probation application, we calculate the average
outcome for each of the 429 mass points in the score value. The resulting dataset has 429 observa-
tions, where each observation consists of a score-outcome pair: every score value is paired with the
average outcome across all students in the original dataset whose score is equal to that value. We
then use rdrobust to estimate the RD effect with a local polynomial.
R Snippet 4.7
> data2 <- data.frame(nextGPA, X)
> dim(data2)
[1] 40582
2
> collapsed <- aggregate(nextGPA ~ X, data = data2, mean)
> dim(collapsed)
[1] 429
2
> out <- rdrobust(collapsed$nextGPA, collapsed$X)
> summary(out)
=============================================================================
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
0.246
0.032
7.650
0.000
[0.183 , 0.308]
Robust
-
-
6.278
0.000
[0.166 , 0.316]
=============================================================================
The estimated effect is 0.246, with a robust p-value less than 0.00005. This is similar to the 0.224
point estimate obtained with the raw dataset. The two estimates are very similar, even though the
former is calculated using 429 observations, while the latter is calculated using 40, 582 observations.
63

<!-- p.66 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
The difference stems from the fact that different bandwidths are estimated in each case. Moreover,
the inference conclusions from both analyses are consistent, as the robust 95% confidence interval
using the raw data is [0.126, 0.304], while the robust confidence interval using the collapsed data is
[0.166, 0.316], indicating that plausible values of the effect are in roughly the same positive range
in both cases.
This analysis shows that the seemingly large number of observations in the raw dataset is
effectively much smaller, and that the behavior of the continuity-based results is governed by the
average behavior of the data at every mass point. Thus, a natural point of departure for researchers
who wish to study an RD design with a discrete score and many mass points is to collapse the data
and estimate the effects on the aggregate results. As a second step, these aggregate results can be
compared to the results using the raw, uncollapsed data—in most cases, both sets of results should
lead to the same conclusions.
While the mechanics of local polynomial fitting using a discrete running variable are clear,
the actual relevance and interpretation of the treatment effect may change. As we discuss below,
researchers may want to change the parameter of interest when the score is discrete; if they do not,
then parametric extrapolation will be unavoidable to achieve point identification. Because the score
is discrete, it is not possible to nonparametrically point identify the continuity-based RD treatment
effect at the cutoff, τSRD = E[Yi(1)|Xi = c]−E[Yi(0)|Xi = c], because the lack of denseness of Xi near
the cutoff makes it impossible to appeal to limit arguments and large sample approximations. Put
differently, if the researcher insists on retaining the same parameter of interest as in the canonical
RD design, then extrapolation via additional parametric assumptions from the closest mass points
above and below the cutoff to the cutoff point will be needed, no matter how large the sample size
is.
Since parametric extrapolation is unavoidable when the running variable is discrete and the
parameter τSRD is still of interest, a simple local linear extrapolation towards the cutoff may be
a reasonable strategy. This extrapolation approach will always operate in the background when
continuity-based methods are used to analyze an RD design with discrete score. However, if the
number of mass points is very small, bandwidth selection methods will not be appropriate; in this
case, the researcher may conduct linear parametric extrapolation globally, fitting the polynomial
using all the observations (i.e., employing the few unique values of the score). This runs counter to
the local nature of the RD parameter, but it is essentially the only possibility for implementation
if the goal is to estimate the canonical continuity-based RD parameter and the number of mass
points is small.
4.4
Local Randomization RD Analysis with Discrete Score
A natural alternative for the analysis of an RD design with a discrete running variable is to use
the local randomization approach discussed in Section 2, which effectively changes the parameter
64

<!-- p.67 -->
4
RD DESIGNS WITH DISCRETE RUNNING VARIABLES
of interest from the RD treatment effect at the cutoff (τSRD) to the RD treatment effect in the
neighborhood W around the cutoff where local randomization is assumed to hold (θSRD). A key
advantage of this alternative framework is that, unlike the continuity-based approach, it can be
used even when there are very few mass points in the running variable; indeed, it can be used with
as few as two mass points (one on each side of the cutoff).
Consider a hypothetical example where the score takes five values, Xi ∈{−3, −2, −1, 0, 1, 2},
the RD cutoff is c = 0, and the treatment assignment is therefore Ti = 1(Xi ≥0). In this case,
the continuity-based RD treatment effect at the cutoff is τSRD = E[Yi(1)|Xi = 0] −E[Yi(0)|Xi = 0],
which is not identifiable nonparametrically because the score can never get close enough to 0 for
untreated observations (the closest score value that an untreated observation can have is −1).
However, if the local randomization assumptions hold in the window W = [−1, 0], we can define
the local randomization parameter θSRD = E[Yi(1) −Yi(0)|Xi ∈[−1, 0]], which is nonparametrically
identifiable under the conditions discussed in Section 2 (we are assuming random potential outcomes
for simplicity). These conditions imply that changing the score from -1 to 0 does not change the
average potential outcome under control, E[Yi(0)|Xi = −1] = E[Yi(0)|Xi = 0]—that is, the average
control outcome at the score value just below the cutoff is the same as the average control outcome
we would have observed if we had increased the score by one but had not changed the units’ status
to treated.
More generally, if Xi ∈{xK−, . . . , x−2, x−1, c, x1, x2, . . . , xK+}, a natural local randomization RD
treatment effect parameter is θSRD =
1
NW
P
i:Xi∈W EW[Yi(1) −Yi(0)] for W = [x−1, c], that is, the
average difference between treated and control potential outcomes for observations with scores in the
smallest possible window around the cutoff, which ranges from the smallest score value that leads
to treatment assignment to the largest score value that leads to control assignment. In applications
with a large number of observations per cutoff, there will be enough observations with Xi = c and
Xi = x−1 so that ¯Yc and ¯Y−1 can be used as consistent estimators of
1
NW
P
i:Xi∈W EW[Yi(1)] and
1
NW
P
i:Xi∈W EW[Yi(0)], respectively. In this case, window selection is not necessary, because the
smallest possible window is W = [x−1, c], and the number of observations permits estimation of the
effect in this window. Because this is the window where extrapolation is smallest, if the effect can
be estimated in this window, it is not necessary to consider other windows.
The plausibility of the local randomization assumptions in W = [x−1, c] may depend on the
scale of measurement of the running variable. For example, if the running variable is the date
of birth measured in days and individuals become eligible to vote when they turn 18 years old,
E[Yi(0)|Xi = x−1] represents the average control outcome the day before turning 18. Since age is
measured in days for most social science purposes, we do not expect that the 23 hours and 59 minutes
of additional age will significantly affect average potential outcomes such as political knowledge,
and thus we expect E[Yi(0)|Xi = x−1] and E[Yi(0)|Xi = c] to be largely similar. In contrast, in
other applications, the extrapolation may be significant and have stronger conceptual consequences.
For example, if the policy is receiving social security benefits at age 65, the running variable is
65
