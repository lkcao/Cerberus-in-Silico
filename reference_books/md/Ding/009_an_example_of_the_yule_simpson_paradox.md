# I Introduction > Correlation, Association, and the Yule–Simpson Paradox > An example of the Yule–Simpson Paradox

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 33-36. Cite as [Ding/009_an_example_of_the_yule_simpson_paradox.md p.N].

<!-- p.33 -->
1.3 An example of the Yule–Simpson Paradox
7
p-value = 4.759e-05
alternative
hypothesis: true odds
ratio is not equal to 1
95 percent
confidence
interval:
1.249828
1.925573
sample
estimates:
odds
ratio
1.549732
1.3
An example of the Yule–Simpson Paradox
1.3.1
Data
The classic kidney stone example is from Charig et al. (1986), where Z is the
treatment with 1 for an open surgical procedure and 0 for a small puncture
procedure, and Y is the outcome with 1 for success and 0 for failure. The
treatment and outcome data can be summarized in the following two-by-two
table:
Y = 1
Y = 0
Z = 1
273
77
Z = 0
289
61
The estimated rd is
c
rd =
273
273 + 77 −
289
289 + 61 = 78% −83% = −5% < 0.
Treatment 0 seems better, that is, the small puncture leads to a higher success
rate compared to the open surgical procedure.
However, the data were not from a randomized controlled trial (RCT)3.
Patients receiving treatment 1 can be very different from patients receiving
treatment 0. A “lurking variable” in this study is the severity of the case:
some patients have smaller stones and some patients have larger stones. We
can split the data according to the size of the stones.
For patients with smaller stones, the treatment and outcome data can be
summarized in the following two-by-two table:
Y = 1
Y = 0
Z = 1
81
6
Z = 0
234
36
For patients with larger stones, the treatment and outcome data can be sum-
marized in the following two-by-two table:
3In an RCT, patients are randomly assigned to the treatment arms. Part II of this book
will focus on RCTs.

<!-- p.34 -->
8
1 Correlation, Association, and the Yule–Simpson Paradox
Y = 1
Y = 0
Z = 1
192
71
Z = 0
55
25
The latter two tables must add up to the first table:
81 + 192 = 273,
6 + 71 = 77,
234 + 55 = 289,
36 + 25 = 61.
From the table for patients with smaller stones, the estimated rd is
c
rdsmaller =
81
81 + 6 −
234
234 + 36 = 93% −87% = 6% > 0,
suggesting that treatment 1 is better. From the table for patients with larger
stones, the estimated rd is
c
rdlarger =
192
192 + 71 −
55
55 + 25 = 73% −69% = 4% > 0,
also suggesting that treatment 1 is better.
The above data analysis leads to
c
rd < 0,
c
rdsmaller > 0,
c
rdlarger > 0.
Informally, treatment 1 is better for both patients with smaller and larger
stones, but treatment 1 is worse for the whole population. This interpretation
is quite confusing if the goal is to infer the treatment effect. In statistics, this is
called the Yule–Simpson Paradox or Simpson’s Paradox in which the marginal
association has the opposite sign to the conditional associations at all levels.
1.3.2
Explanation
Let X be the binary indicator with X = 1 for smaller stones and X = 0 for
larger stones. Let us first take a look at the X–Z relationship by comparing
the probabilities of receiving treatment 1 among patients with smaller and
larger stones:
bpr(Z = 1 | X = 1) −bpr(Z = 1 | X = 0)
=
81 + 6
81 + 6 + 234 + 36 −
192 + 71
192 + 71 + 55 + 25
=
24% −77%
=
−53% < 0.
So patients with larger stones tend to take treatment 1 more frequently. Sta-
tistically, X and Z have negative association.
Let us then take a look at the X–Y relationship by comparing the probabil-
ities of success among patients with smaller and larger stones: under treatment

<!-- p.35 -->
1.3 An example of the Yule–Simpson Paradox
9
X
−
~
+
 
Z
+
/ Y
FIGURE 1.1: A diagram for the kidney stone example. The signs indicate the
associations of two variables, conditioning on other variables pointing to the
downstream variable.
1,
bpr(Y = 1 | Z = 1, X = 1) −bpr(Y = 1 | Z = 1, X = 0)
=
81
81 + 6 −
192
192 + 71
=
93% −73%
=
20% > 0;
under treatment 0,
bpr(Y = 1 | Z = 0, X = 1) −bpr(Y = 1 | Z = 0, X = 0)
=
234
234 + 36 −
55
55 + 25
=
87% −69%
=
18% > 0.
So under both treatment levels, patients with smaller stones have higher suc-
cess probabilities. Statistically, X and Y have positive association conditional
on both treatment levels.
We can summarize the qualitative associations in the diagram in Figure
1.1. In technical terms, the treatment has a positive path (Z →Y ) and a
more negative path (Z ←X →Y ) to the outcome, so the overall association
is negative between the treatment and outcome. In plain English, when less
effective treatment 0 is applied more frequently to the less severe cases, it can
appear to be a more effective treatment.
In general, the association between Z and Y can differ qualitatively from
the conditional association between Z and Y given X due to the associa-
tion between X and Z and the association between X and Y . When the
Yule–Simpson Paradox happens, we say that X is a confounding variable or
confounder for the relationship between Z and Y , or Z and Y are confounded
by X. See Chapters 10 and 17 for more in-depth discussion.
1.3.3
Geometry of the Yule–Simpson Paradox
Assume that the two-by-two table based on the aggregated data has counts

<!-- p.36 -->
10
1 Correlation, Association, and the Yule–Simpson Paradox
whole population
Y = 1
Y = 0
Z = 1
n11
n10
Z = 0
n01
n00
The two two-by-two tables based on subgroups have counts
subpopulation X = 1
Y = 1
Y = 0
Z = 1
n11|1
n10|1
Z = 0
n01|1
n00|1
for the subgroup with X = 1 and
subpopulation X = 0
Y = 1
Y = 0
Z = 1
n11|0
n10|0
Z = 0
n01|0
n00|0
for the subgroup with X = 0.
Figure 1.2 shows the geometry of the Yule–Simpson Paradox. The y-axis
shows the count of successes with Y = 1 and the x-axis shows the count of
failures with Y = 0. The two parallelograms correspond to aggregating the
counts of successes and failures under two treatment levels. The slope of OA1
is larger than that of OB1, and the slope of OA0 is larger than that of OB0.
So the treatment seems beneficial to the outcome within both levels of X.
However, the slope of OA is smaller than that of OB. So the treatment seems
harmful to the outcome for the whole population. The Yule–Simpson Paradox
arises.
1.4
The Berkeley graduate school admission data
Bickel et al. (1975) investigated the admission rates of male and female stu-
dents into the graduate school of Berkeley. The R package datasets contains
the original data UCBAdmissions. The raw data by the six largest departments
are shown below:
> library(datasets)
> UCBAdmissions = aperm(UCBAdmissions , c(2, 1, 3))
> UCBAdmissions
, , Dept = A
Admit
Gender
Admitted
Rejected
Male
512
313
Female
89
19
, , Dept = B
