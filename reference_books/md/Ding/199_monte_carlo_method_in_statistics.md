# VII Appendices > Probability and Statistics > Monte Carlo method in statistics

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 443-443. Cite as [Ding/199_monte_carlo_method_in_statistics.md p.N].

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
