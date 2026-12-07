# VII Appendices > Probability and Statistics > Two famous problems in statistics

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 441-443. Cite as [Ding/198_two_famous_problems_in_statistics.md p.N].

<!-- p.441 -->
A.4 Two famous problems in statistics
415
A.3.2
Estimation with two-by-two tables
Based on the model in Section A.3.1, we can estimate the parameters p1 and
p0 by sample frequencies:
ˆp1 = n11
n1
,
ˆp0 = n01
n0
.
Therefore, we can estimate the risk difference, log risk ratio, and log odds
ratio
rd
=
p1 −p0,
log rr
=
log p1
p0
,
log or
=
log p1/(1 −p1)
p0/(1 −p0)
by the sample analogs
ˆ
rd
=
ˆp1 −ˆp0,
log ˆ
rr
=
log ˆp1
ˆp0
,
log ˆ
or
=
log ˆp1/(1 −ˆp1)
ˆp0/(1 −ˆp0) = log n11n00
n10n01
.
Based on the asymptotic approximation (see Problem A.5), the estimated
variance for the above parameters are
ˆp1(1 −ˆp1)
n1
+ ˆp0(1 −ˆp0)
n0
,
1 −ˆp1
n1ˆp1
+ 1 −ˆp0
n0ˆp0
,
1
n1ˆp1(1 −ˆp1) +
1
n0ˆp0(1 −ˆp0),
respectively. The log transformation above yields better Normal approxima-
tions because the risk ratio and odds ratio are always positive.
A.4
Two famous problems in statistics
A.4.1
Behrens–Fisher problem
Consider the two-sample problem with n1 units under the treatment and n0
units under the control, respectively. Assume the outcomes under the treat-
ment {Yi : Zi = 1} are IID from N(µ1, σ2
1) and the outcomes under the

<!-- p.442 -->
416
A Probability and Statistics
control {Yi : Zi = 0} are IID from N(µ0, σ2
0), respectively. The goal is to test
H0 : µ1 = µ0.
Start with the easier case with σ2
1 = σ2
0. Coherent with Chapter 3, let
ˆ¯Y (1) = n−1
1
X
Zi=1
Yi,
ˆ¯Y (0) = n−1
0
X
Zi=0
Yi
denote the sample means of the outcomes under the treatment and control,
respectively. A standard result is that
tequal =
ˆ¯Y (1) −ˆ¯Y (0)
r
n
n1n0(n−2)
hP
Zi=1{Yi −ˆ¯Y (1)}2 + P
Zi=0{Yi −ˆ¯Y (0)}2
i ∼tn−2.
Based on tequal, we can construct a test for H0.
Now consider the more difficult case with possibly different σ2
1 and σ2
0. The
distribution of tequal is no longer tn−2. Estimating the variances separately,
we can also define
tunequal =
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
are the sample variances of the outcomes under the treatment and control,
respectively. Unfortunately, the exact distribution of tunequal depends on the
known variances. Testing H0 without assuming equal variances is the famous
Behrens–Fisher problem. With large sample sizes n1 and n0, the CLT ensures
that tunequal is approximately N(0, 1). So we can construct an approximate test
for H0. By duality, a large-sample Wald-type confidence interval for µ1 −µ0
is
ˆ¯Y (1) −ˆ¯Y (0) ± z1−α/2
s
ˆS2(1)
n1
+
ˆS2(0)
n0
where z1−α/2 is the 1 −α/2 upper quantile of the standard Normal random
variable.
A.4.2
Fieller–Creasy problem
Consider the two-sample problem with n1 units under the treatment and n0
units under the control, respectively. Assume the outcomes under the treat-
ment {Yi : Zi = 1} are IID from N(µ1, 1) and the outcomes under the control
{Yi : Zi = 0} are IID from N(µ0, 1), respectively. The goal is to estimate

<!-- p.443 -->
A.6 Monte Carlo method in statistics
417
γ = µ1/µ0. We can use ˆγ = ˆ¯Y (1)/ ˆ¯Y (0) to estimate γ. However, the point esti-
mator has a complicated distribution, which does not yield a simple procedure
to construct the confidence interval for γ.
Fieller’s confidence interval can be formulated as inverting tests for a se-
quence of null hypotheses: H0(c) : γ = c. Under H0(c), we have
ˆ¯Y (1) −c ˆ¯Y (0)
p
1/n1 + c2/n0
∼N(0, 1)
which motivates the confidence interval
(
c :

ˆ¯Y (1) −c ˆ¯Y (0)
p
1/n1 + c2/n0
 ≤z1−α/2
)
where z1−α/2 is the 1 −α/2 upper quantile of the standard Normal random
variable.
A.5
Monte Carlo method in statistics
The Monte Carlo method is a powerful tool in statistics. I will review its
basic use in approximating expectations or averages, which is fundamental in
understanding the idea of FRT introduced in Chapter 3.
If our goal is to calculate θ = E{g(Y )} with Y being a random variable,
we can simply draw IID samples Y1, . . . , Yn from the distribution of Y and
obtain the moment estimator for θ:
ˆθ = n−1
n
X
i=1
g(Yi).
As a special case, Y is a uniform distribution over {y1, . . . , yN} and θ =
N −1 PN
i=1 g(yi). We can draw n IID samples {Y1, . . . , Yn} from {y1, . . . , yN}
to obtain the moment estimator ˆθ defined above. This is called sampling with
replacement, which is different from sampling without replacement reviewed in
Chapter C.
A.6
Bootstrap
It is often very tedious to derive the variance formulas for complex estimators.
Efron (1979) proposed the bootstrap as a general tool for variance estimation.
