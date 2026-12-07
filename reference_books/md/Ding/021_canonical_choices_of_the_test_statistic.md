# II Randomized experiments > The Completely Randomized Experiment and the Fisher Randomization Test > Canonical choices of the test statistic

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 54-59. Cite as [Ding/021_canonical_choices_of_the_test_statistic.md p.N].

<!-- p.54 -->
28
3 Completely Randomized Experiment and FRT
FIGURE 3.1: Illustration of the FRT
In practice, M is often too large (e.g., with n = 100, n1 = 50, we have
M > 1029), and it is computationally infeasible to enumerate all possible
values of the treatment vector. We often approximate pfrt by Monte Carlo
(see Section A.5 for a review of the basic Monte Carlo method). To be more
specific, we take independent random draws from all possible values of the
treatment vector, or, equivalently, we randomly permute Z, and approximate
pfrt by
ˆpfrt = R−1
R
X
r=1
I{T(zr, Y ) ≥T(Z, Y )},
(3.4)
where the zr’s are the R random permutations of Z. The p-value in (3.4)
has Monte Carlo error decreasing fast with an increasing R; see Problem 3.2.
Because the calculation of the p-value in (3.4) involves permutations of Z,
the FRT is sometimes called the permutation test in the context of the CRE.
However, the idea of FRT is more general than the permutation test in more
complex experiments.
3.3
Canonical choices of the test statistic
From the above discussion, the FRT generates finite-sample exact p-value for
any choice of the test statistic. This is a feature of the FRT. However, this
feature should not encourage arbitrary choice of the test statistic. Intuitively,
we must choose test statistics that give information for possible violations of
H0f. Below I will review some canonical choices.
The discreteness of T does cause some technical issues in the proof, yielding an inequality
instead of an equality. I leave the technical details to Problem 3.1.

<!-- p.55 -->
3.3 Canonical choices of the test statistic
29
Example 3.1 (difference-in-means) The difference-in-means statistic is
ˆτ = ˆ¯Y (1) −ˆ¯Y (0)
where
ˆ¯Y (1) = n−1
1
X
Zi=1
Yi = n−1
1
n
X
i=1
ZiYi
is the sample mean of the outcomes under the treatment and
ˆ¯Y (0) = n−1
0
X
Zi=0
Yi = n−1
0
n
X
i=1
(1 −Zi)Yi
is the sample mean of the outcomes under the control, respectively. Under H0f,
it has mean
E(ˆτ) = n−1
1
n
X
i=1
E(Zi)Yi −n−1
0
n
X
i=1
E(1 −Zi)Yi = 0
and variance
var(ˆτ)
=
var
(
n−1
1
n
X
i=1
ZiYi −n−1
0
n
X
i=1
(1 −Zi)Yi
)
=
var
 
n
n0
1
n1
n
X
i=1
ZiYi
!
=∗
n2
n2
0

1 −n1
n
 s2
n1
=
n
n1n0
s2,
where =∗follows from Lemma C.2 for simple random sampling with
¯Y = n−1
n
X
i=1
Yi,
s2 = (n −1)−1
n
X
i=1
(Yi −¯Y )2.
Furthermore, the randomization distribution of ˆτ is approximately Normal due
to the finite population central limit theorem (CLT) in Lemma C.4:
ˆτ
q
n
n1n0 s2 →N(0, 1)
(3.5)
in distribution. Since s2 is fixed under H0f, it is equivalent to use
ˆτ
q
n
n1n0 s2
as the test statistic in the FRT, which is asymptotically N(0, 1) as shown in
(3.5). Then we can calculate an approximate p-value.

<!-- p.56 -->
30
3 Completely Randomized Experiment and FRT
The observed data are {Yi : Zi = 1} and {Yi : Zi = 0}, so the problem is
essentially a two-sample problem. Under the assumption of independent and
identically distributed (IID) Normal outcomes (see Section A.4.1), the classic
two-sample t-test assuming equal variance is based on
ˆτ
r
n
n1n0(n−2)
hP
Zi=1{Yi −ˆ¯Y (1)}2 + P
Zi=0{Yi −ˆ¯Y (0)}2
i ∼tn−2.
(3.6)
Based on some algebra (see Problem 3.8), we have the expansion
(n −1)s2 =
X
Zi=1
{Yi −ˆ¯Y (1)}2 +
X
Zi=0
{Yi −ˆ¯Y (0)}2 + n1n0
n
ˆτ 2.
(3.7)
With a large sample size n, we can ignore the difference between N(0, 1) and
tn−2 and the difference between n −1 and n −2. Moreover, under H0f, ˆτ
converges to zero in probability, so n1n0/nˆτ 2 can be ignored asymptotically.
Therefore, under H0f, the approximate p-value in Example 3.1 is close to the
p-value from the classic two-sample t-test assuming equal variance, which can
be calculated by t.test with var.equal = TRUE. Under alternative hypotheses
with nonzero τ, the additional term n1n0
n
ˆτ 2 in the expansion (3.7) can make
the FRT less powerful than the usual t-test; Ding (2016) made this point.
Based on the above discussion, the FRT with ˆτ effectively uses a pooled
variance ignoring the heteroskedasticity between these two groups. In classical
statistics, the two-sample problem with heteroskedastic Normal outcomes is
called the Behrens–Fisher problem (see Section A.4.1). In the Behrens–Fisher
problem, a standard choice of the test statistic is the studentized statistic
below.
Example 3.2 (studentized statistic) The studentized statistic5 is
t =
ˆ¯Y (1) −ˆ¯Y (0)
q
ˆS2(1)
n1
+
ˆS2(0)
n0
,
where
ˆS2(1) = (n1 −1)−1 X
Zi=1
{Yi −ˆ¯Y (1)}2,
ˆS2(0) = (n0 −1)−1 X
Zi=0
{Yi −ˆ¯Y (0)}2
are the sample variances of the observed outcomes under the treatment and
control, respectively. Under H0f, the finite population CLT again implies that
t is asymptotically Normal:
t →N(0, 1)
in distribution. Then we can calculate an approximate p-value which is close
to the p-value from t.test with var.equal = FALSE.
5The t notation is intentional because it is related to the t distribution. But it should not
be confused with the notation tν, which denotes the t distribution with degrees of freedom
ν.

<!-- p.57 -->
3.3 Canonical choices of the test statistic
31
An extremely important point is that the FRT justifies the traditional t-
tests using t.test with either var.equal = TRUE or var.equal = FALSE, even
if the underlying distributions are not Normal. Standard statistics textbooks
motivate the t-tests based on the Normality assumption, but the assumption
can be too strong in practice. Fortunately, the t-test procedures can still be
used as long as the finite population CLTs hold. Even if we do not believe
the CLTs, we can still use ˆτ and t as test statistics in the FRT to obtain
finite-sample exact p-values.
We will motivate this studentized statistic from another perspective in
Chapter 8. The theory there shows that using t in FRT is more robust to
heteroskedasticity across the two groups.
The following test statistic is robust to outliers resulting from heavy-tailed
outcome data.
Example 3.3 (Wilcoxon rank sum) The difference-in-means statistic ˆτ
uses the sample means of the original outcomes, and its sampling distribu-
tion depends on the variances of the outcomes. The studentized statistic t uses
the sample means and variances of the original outcomes, and its sampling
distribution depends on higher moments of the outcomes. This makes ˆτ and t
sensitive to outliers.
Another popular test statistic is based on the ranks of the pooled observed
outcomes. Let Ri denote the rank of Yi in the pooled samples Y :
Ri = #{j : Yj ≤Yi}.
The Wilcoxon rank sum statistic is the sum of the ranks under treatment:
W =
n
X
i=1
ZiRi.
For algebraic simplicity, we assume that there are no ties in the outcomes.6
Because the sum of the ranks of the pooled samples is fixed at 1+2+· · ·+n =
n(n + 1)/2, the Wilcoxon statistic is equivalent to the difference in the means
of the ranks under the treatment and control. Under H0f, the Ri’s are fixed,
so W has mean
E(W) =
n
X
i=1
E(Zi)Ri = n1
n
n
X
i=1
i = n1
n × n(n + 1)
2
= n1(n + 1)
2
6The FRT can be applied regardless of the existence of ties. With ties, we can either add
small random noises to the original outcomes or use the average ranks for the tied outcomes.
For the case with ties, see Lehmann (1975, Chapter 1 Section 4).

<!-- p.58 -->
32
3 Completely Randomized Experiment and FRT
and variance
var(W)
=
var
 
n1
1
n1
n
X
i=1
ZiRi
!
=∗
n2
1

1 −n1
n
 1
n1
1
n −1
n
X
i=1

Ri −n + 1
2
2
=
n1n0
n(n −1)
n
X
i=1

i −n + 1
2
2
=
n1n0
n(n −1)
( n
X
i=1
i2 −n
n + 1
2
2)
=
n1n0
n(n −1)
(
n(n + 1)(2n + 1)
6
−n
n + 1
2
2)
=
n1n0(n + 1)
12
,
where =∗follows from Lemma C.2. Furthermore, under H0f, the finite popu-
lation CLT ensures that the randomization distribution of bτ is approximately
Normal:
Pn
i=1 ZiRi −n1(n+1)
2
q
n1n0(n+1)
12
→N(0, 1)
(3.8)
in distribution. Based on (3.8), we can conduct an asymptotic test. In R, the
function wilcox.test can compute both exact and asymptotic p-values based on
the statistic W −n1(n1 + 1)/2. Based on some asymptotic analyses, Lehmann
(1975) showed that the FRT using W has reasonable power over a wide range
of data-generating processes.
Example 3.4 (Kolmogorov–Smirnov statistic) The treatment may af-
fect the outcome in different ways. It seems natural to summarize the treatment
outcomes and control outcomes based on the empirical distributions:
ˆF1(y) = n−1
1
n
X
i=1
ZiI(Yi ≤y),
ˆF0(y) = n−1
0
n
X
i=1
(1 −Zi)I(Yi ≤y).
Comparing these two empirical distributions yields the famous Kolmogorov–
Smirnov statistic
D = max
y
 ˆF1(y) −ˆF0(y)
.
It is a challenging mathematics problem to derive the distribution of D. With
large sample sizes n1 →∞and n0 →∞, its distribution function converges
to
pr
n1n0
n
D ≤x

→
√
2π
x
∞
X
j=1
e−(2j−1)2π2/(8x2),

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
