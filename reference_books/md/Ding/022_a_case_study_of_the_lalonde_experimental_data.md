# II Randomized experiments > The Completely Randomized Experiment and the Fisher Randomization Test > A case study of the LaLonde experimental data

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 59-61. Cite as [Ding/022_a_case_study_of_the_lalonde_experimental_data.md p.N].

<!-- p.59 -->
3.4 A case study of the LaLonde experimental data
33
based on which we calculate an asymptotic p-value (Van der Vaart, 2000). In
R, the function ks.test can compute both exact and asymptotic p-values.
3.4
A case study of the LaLonde experimental data
I use LaLonde (1986)’s experimental data to illustrate the FRT. The data are
available in the Matching package (Sekhon, 2011):
> library(Matching)
> data(lalonde)
> z = lalonde$treat
> y = lalonde$re78
In the above, z denotes the binary treatment vector indicating whether a
unit was randomly assigned to the job training program or not, and y is the
outcome vector representing a unit’s real earnings in 1978. Figure 3.2 shows
the histograms of the outcomes under the treatment and control.
The following code computes the observed values of the test statistics using
existing functions:
> tauhat = t.test(y[z == 1], y[z == 0],
+
var.equal = TRUE)$statistic
> tauhat
t
2.835321
> student = t.test(y[z == 1], y[z == 0],
+
var.equal = FALSE)$statistic
> student
t
2.674146
> W = wilcox.test(y[z == 1], y[z == 0])$statistic
> W
W
27402.5
> D = ks.test(y[z == 1], y[z == 0])$statistic
> D
D
0.1321206
By randomly permuting the treatment vector, we can obtain the Monte
Carlo approximation of the randomization distributions of the test statistics,
stored in four vectors Tauhat, Student, Wilcox, and Ks.
> MC = 10^4
> Tauhat
= rep(0, MC)
> Student
= rep(0, MC)
> Wilcox
= rep(0, MC)

<!-- p.60 -->
34
3 Completely Randomized Experiment and FRT
real earnings in 1978
density
0
10000
20000
30000
40000
treatment mean
control mean
FIGURE 3.2: Histograms of the outcomes in the LaLonde experimental data:
the treatment in white and the control in grey. The vertical lines are the sample
means of the outcomes: the solid line for the treatment and the dashed line
for the control.
> Ks
= rep(0, MC)
> for(mc in 1:MC)
+ {
+
zperm
= sample(z)
+
Tauhat[mc]
= t.test(y[zperm == 1], y[zperm == 0],
+
var.equal = TRUE)$statistic
+
Student[mc] = t.test(y[zperm == 1], y[zperm == 0],
+
var.equal = FALSE)$statistic
+
Wilcox[mc]
= wilcox.test(y[zperm == 1],
+
y[zperm == 0])$statistic
+
Ks[mc]
= ks.test(y[zperm == 1],
+
y[zperm == 0])$statistic
+ }
The one-sided p-values based on the FRT are all smaller than 0.05:
> exact.pv = c(mean(Tauhat
>= tauhat),
+
mean(Student
>= student),

<!-- p.61 -->
3.5 Some history of randomized experiments and FRT
35
+
mean(Wilcox
>= W),
+
mean(Ks
>= D))
> round(exact.pv , 3)
[1] 0.002
0.002
0.006
0.040
Without using Monte Carlo, we can also compute the asymptotic p-values
which are all smaller than 0.05:
> asym.pv = c(t.test(y[z == 1], y[z == 0],
+
var.equal = TRUE)$p.value ,
+
t.test(y[z == 1], y[z == 0],
+
var.equal = FALSE)$p.value ,
+
wilcox.test(y[z == 1], y[z == 0])$p.value ,
+
ks.test(y[z == 1], y[z == 0])$p.value)
> round(asym.pv , 3)
[1] 0.005
0.008
0.011
0.046
The differences between the p-values are due to the asymptotic approxi-
mations as well as the fact that the default choices for t.test and wilcox.test
are two-sided tests. To make fair comparisons, we need to multiply the first
three pfrt’s by a factor of 2.
Figure 3.3 shows the histograms of the randomization distributions of four
test statistics, as well as their corresponding observed values. For the first
three test statistics, the Normal approximations work quite well even though
the underlying outcome data distribution is far from Normal as shown in
Figure 3.2. In general, a figure like Figure 3.3 can give clearer information for
testing the sharp null hypothesis. Recently, Bind and Rubin (2020) proposes,
in the title of their paper, that “when possible, report a Fisher-exact p-value
and display its underlying null randomization distribution.” I agree.
3.5
Some history of randomized experiments and FRT
3.5.1
James Lind’s experiment
James Lind (1716—1794) was a Scottish doctor and a pioneer of naval hygiene
in the Royal Navy. At his time, scurvy was a major cause of death among
sailors. He conducted one of the earliest randomized experiments with clear
documentation of the details and concluded that citrus fruits cured scurvy
before the discovery of Vitamin C.
In Lind (1753), he described the following randomized experiment with
12 patients of scurvy assigned to 6 groups. With some simplifications, the 6
groups are:
1. two received a quart of cider every day;
2. two received twenty-five drops of sulfuric acid three times every day;
