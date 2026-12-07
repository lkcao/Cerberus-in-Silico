# The Fuzzy RD Design (part 3/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 56-58. Cite as [RDExt/008_the_fuzzy_rd_design_part_3_3.md p.N].

<!-- p.56 -->
3
THE FUZZY RD DESIGN
We then formally estimate ITT effects on pre-determined covariates in the continuity-based and
local randomization frameworks using, respectively, the commands rdrobust and rdrandinf. For
example, for the covariate icfes female, we estimate
R Snippet 3.9
> out <- rdrobust(data$icfes_female, X1, bwselect = "cerrd")
with continuity-based methods, and
R Snippet 3.10
> out <- rdrandinf(data$icfes_female, X1, wl = -0.13000107, wr = 0.13000107)
with local randomization methods, where we omit the outputs to conserve space.
The ITT falsification effects for all the pre-determined covariates are reported in Table 3.1
using continuity-based methods and Table 3.2 using local randomization methods. The goal of
these falsification analyses is inference, not point estimation, because we know that the effect of
the treatment assignment on any pre-determined covariate is zero. For this reason, we implement
the local polynomial analysis with a bandwidth that optimizes the coverage-error (CER) of the
confidence intervals.
Variable
CER-Optimal
Robust Inference
Number of
Bandwidth
p-value
95% CI
Observations
=1 if female in exam day (icfes female)
4.91
0.52
[−0.09, 0.05]
4, 276
Age in exam day (icfes age)
5.50
0.36
[−0.16, 0.46]
4, 746
=1 if self-identifies as ethnic minority in exam day (icfes urm)
6.68
0.49
[−0.04, 0.02]
5, 775
Household residential stratum (icfes stratum)
6.56
0.47
[−0.05, 0.12]
5, 678
Family size in exam day (icfes famsize)
5.51
0.16
[−0.29, 0.05]
4, 783
Table 3.1: Sharp Continuity-Based Analysis for Covariates—SPP data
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
=1 if female in exam day (icfes female)
0.52
0.39
−0.13
0.21
119
Age in exam day (icfes age)
16.41
16.89
0.48
0.56
119
=1 if self-identifies as ethnic minority in exam day (icfes urm)
0.02
0.02
0.00
1.00
119
Household residential stratum (icfes stratum)
2.19
2.27
0.08
0.67
119
Family size in exam day (icfes famsize)
4.06
4.02
−0.05
0.90
119
Table 3.2: Local Randomization Analysis (ITT) for Covariates—SPP data
Both frameworks lead to the same conclusion: there is no evidence that the treatment assignment
is correlated with the covariates at or near the cutoff. In other words, students who are barely
eligible to receive SPP funding are similar to students who are barely ineligible in terms of age,
sex, minority status, household stratum, and family size. This kind of evidence suggests that the
continuity and local randomization assumptions are plausible in this application.
54

<!-- p.57 -->
3
THE FUZZY RD DESIGN
3.4
Further Reading
Identification in Fuzzy RD designs was first discussed in Hahn, Todd, and van der Klaauw (2001),
and later in a sequence of papers including Dong (2018), Cattaneo, Keele, Titiunik, and Vazquez-
Bare (2016) and Arai, Hsu, Kitagawa, Mourifi´e, and Wan (2022). Estimation and inference methods
are discussed in Calonico, Cattaneo, and Titiunik (2014b), Calonico, Cattaneo, Farrell, and Titiunik
(2019) and Calonico, Cattaneo, and Farrell (2020) within the continuity-based framework, and in
Cattaneo, Frandsen, and Titiunik (2015) and Cattaneo, Titiunik, and Vazquez-Bare (2017) within
the local randomization framework. Weak instrument issues in the RD context are discussed in
Feir, Lemieux, and Marmer (2016); see also Cattaneo and Titiunik (2022) for more references. For
a review of weak instrument methods in IV regression, see Andrews, Stock, and Sun (2019).
55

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
