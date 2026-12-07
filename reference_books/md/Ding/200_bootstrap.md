# VII Appendices > Probability and Statistics > Bootstrap

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 443-445. Cite as [Ding/200_bootstrap.md p.N].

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

<!-- p.444 -->
418
A Probability and Statistics
There are many versions of the bootstrap (Davison and Hinkley, 1997). In this
book, we only need the most basic one: the nonparametric bootstrap, which
will be simply called the bootstrap.
Consider the generic setting with
Y1, . . . , Yn
IID
∼Y,
where Yi can be a general random element denoting the observed data for
unit i. An estimator ˆθ is a function of the observed data: ˆθ = T(Y1, . . . , Yn).
When T is a complex function, it may not be easy to obtain the variance or
asymptotic variance of ˆθ.
The uncertainty of ˆθ is driven by the IID sampling of Y1, . . . , Yn from the
true distribution. Although the true distribution is unknown, it can be well
approximated by its empirical version
ˆFn(y) = n−1
n
X
i=1
I(Yi ≤y),
when the sample size n is large. If we believe this approximation, we can
simulate ˆθ by sampling
(Y ∗
1 , . . . , Y ∗
n )
IID
∼ˆFn(y).
Because ˆFn(y) is a discrete distribution with mass 1/n on each observed data
point, the simulation of ˆθ reduces to the following procedure:
1.
sample (Y ∗
1 , . . . , Y ∗
n ) from {Y1, . . . , Yn} with replacement;
2.
compute ˆθ∗= T(Y ∗
1 , . . . , Y ∗
n );
3.
repeat the above two steps B times to obtain the bootstrap repli-
cates {ˆθ∗
1, . . . , ˆθ∗
B}.
We can then approximate the (asymptotic) variance of ˆθ by the sample
variance of the bootstrap replicates:
ˆVboot = (B −1)−1
B
X
b=1
(ˆθ∗
b −¯θ∗)2,
where ¯θ∗= B−1 PB
b=1 ˆθ∗
b. The bootstrap confidence interval based on the
Normal approximation is then
ˆθ ± z1−α/2
q
ˆVboot,
where z1−α/2 is the 1 −α/2 upper quantile of the standard Normal random
variable.
I use the following simple example to illustrate the idea of the bootstrap.

<!-- p.445 -->
A.7 Homework problems
419
With n = 100 IID observations Yi’s from N(1, 1), the sample mean should
be close to 1 with variance 1/100 = 0.01. Over 500 simulations, the classic
variance estimator and the bootstrap variance estimator with B = 200 both
have average values close to 0.01.
> ## sample
size
> n
= 100
> ## number of Monte
Carlo
simulations
> MC = 500
> ## number of bootstrap
replicates B
> n.boot = 200
> simulation = replicate(MC , {
+
Y = rnorm(n, 1, 1)
+
boot.mu.hat = replicate(n.boot , {
+
index = sample (1:n, n, replace = TRUE)
+
mean(Y[index ])
+
})
+
c(mean(Y), var(Y)/n, var(boot.mu.hat))
+ })
> ## summarize
the
results
> apply(simulation , 1, mean)
[1]
0.997602961
0.010006303
0.009921895
A.7
Homework problems
A.1
Independent but not IID data
Assume that the Yi’s are independent with mean µi and variances σ2
i for
i = 1, . . . , n. The parameter of interest is µ = n−1 Pn
i=1 µi. Show that
ˆµ = n−1 Pn
i=1 Yi is unbiased for µ and find its variance. Show that the usual
variance estimator for IID data
ˆv = {n(n −1)}−1
n
X
i=1
(Yi −ˆµ)2
is a conservative estimator for the variance of ˆµ in the sense that
E(ˆv) −var(ˆµ) = {n(n −1)}−1
n
X
i=1
(µi −µ)2 ≥0.
Remark: Consider a simpler case with µi = µ and σ2
i = σ2 for all i =
1, . . . , n. The sample mean is unbiased for µ with variance σ2/n. Moreover,
an unbiased estimator for the variance σ2/n is ˆσ2/n = ˆv, where ˆσ2 = (n −
1)−1 Pn
i=1(Yi −ˆµ)2. This problem states a more general result for the case
with independent but not identically distributed observations. The result has
