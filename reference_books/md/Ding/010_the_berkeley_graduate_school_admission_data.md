# I Introduction > Correlation, Association, and the Yule–Simpson Paradox > The Berkeley graduate school admission data

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 36-39. Cite as [Ding/010_the_berkeley_graduate_school_admission_data.md p.N].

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

<!-- p.37 -->
1.4 The Berkeley graduate school admission data
11
FIGURE 1.2: Geometry of the Yule–Simpson Paradox

<!-- p.38 -->
12
1 Correlation, Association, and the Yule–Simpson Paradox
Admit
Gender
Admitted
Rejected
Male
353
207
Female
17
8
, , Dept = C
Admit
Gender
Admitted
Rejected
Male
120
205
Female
202
391
, , Dept = D
Admit
Gender
Admitted
Rejected
Male
138
279
Female
131
244
, , Dept = E
Admit
Gender
Admitted
Rejected
Male
53
138
Female
94
299
, , Dept = F
Admit
Gender
Admitted
Rejected
Male
22
351
Female
24
317
Aggregating the data over departments, we have a simple two-by-two table:
> UCBAdmissions.sum = apply(UCBAdmissions , c(1, 2), sum)
> UCBAdmissions.sum
Admit
Gender
Admitted
Rejected
Male
1198
1493
Female
557
1278
The following function, building upon chisq.test, have a two-by-two table
as the input and the estimated rd and p-value as output:
> risk.difference = function(tb2)
+ {
+
p1
= tb2[1, 1]/(tb2[1, 1] + tb2[1, 2])
+
p2
= tb2[2, 1]/(tb2[2, 1] + tb2[2, 2])
+
testp
= chisq.test(tb2)

<!-- p.39 -->
1.5 Homework Problems
13
+
+
return(list(p.diff = p1 - p2 ,
+
pv = testp$p.value ))
+ }
With this function, we find a large, significant difference between the admission
rates of male and female students:
> risk.difference(UCBAdmissions .sum)
$p.diff
[1]
0.1416454
$pv
[1]
1.055797e-21
Stratifying on the departments, we find smaller and insignificant differences
between the admission rates of male and female students. In department A,
the difference is significant but negative.
> P.diff = rep(0, 6)
> PV
= rep(0, 6)
> for(dd in 1:6)
+ {
+
department = risk.difference( UCBAdmissions [, , dd])
+
P.diff[dd] = department$p.diff
+
PV[dd]
= department$pv
+ }
>
> round(P.diff , 2)
[1]
-0.20
-0.05
0.03
-0.02
0.04
-0.01
> round(PV , 2)
[1] 0.00 0.77 0.43 0.64 0.37 0.64
1.5
Homework Problems
1.1
Independence in two-by-two tables
Prove (1) and (2) in Proposition 1.1.
1.2
More examples of the Yule–Simpson Paradox
Give a numeric example of a two-by-two-by-two table in which the Yule–
Simpson Paradox arises.
Find a real-life example in which the Yule–Simpson Paradox arises.
