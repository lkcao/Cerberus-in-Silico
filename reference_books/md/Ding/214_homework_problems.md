# VII Appendices > Some Useful Lemmas for Simple Random Sampling From a Finite Population > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 464-465. Cite as [Ding/214_homework_problems.md p.N].

<!-- p.464 -->
438
C Simple Random Sampling
C.4
Homework Problems
C.1
Sampling without replacement and the Hypergeometric distribution
Consider a special case of Lemma C.2 with ci’s being binary. Assume the
total number of 1’s equals T so the total number of 0’s equals n −T. Let
t = Pn
i=1 Zici denote the total number of 1’s in the sample of size n1.
Find the distribution, mean, and variance of t.
Remark: t follows a Hypergeometric distribution.
C.2
Vector form of Lemma C.2
Assume the ci’s are vectors and define
S2
c = (n −1)−1
n
X
i=1
(ci −¯c)(ci −¯c)T,
ˆS2
c = (n1 −1)−1
n
X
i=1
Zi(ci −ˆ¯c)(ci −ˆ¯c)T.
Show that
E(ˆ¯c) = ¯c,
cov(ˆ¯c) = n0
nn1
S2
c,
E( ˆS2
c) = S2
c.

<!-- p.465 -->
Bibliography
Abadie, A., Athey, S., Imbens, G. W., and Wooldridge, J. M. (2020).
Sampling-based versus design-based uncertainty in regression analysis.
Econometrica, 88:265–296.
Abadie, A. and Imbens, G. W. (2006). Large sample properties of matching
estimators for average treatment effects. Econometrica, 74:235–267.
Abadie, A. and Imbens, G. W. (2008). On the failure of the bootstrap for
matching estimators. Econometrica, 76:1537–1557.
Abadie, A. and Imbens, G. W. (2011). Bias-corrected matching estimators
for average treatment effects. Journal of Business and Economic Statistics,
29:1–11.
Abadie, A. and Imbens, G. W. (2016). Matching on the estimated propensity
score. Econometrica, 84:781–807.
Alwin, D. F. and Hauser, R. M. (1975). The decomposition of effects in path
analysis. American Sociological Review, 40:37–47.
Amarante, V., Manacorda, M., Miguel, E., and Vigorito, A. (2016). Do cash
transfers improve birth outcomes? evidence from matched vital statistics,
program, and social security data. American Economic Journal: Economic
Policy, 8:1–43.
Anderson, T. W. and Rubin, H. (1950). The asymptotic properties of estimates
of the parameters of a single equation in a complete system of stochastic
equations. Annals of Mathematical Statistics, 21:570–582.
Angrist, J., Lang, D., and Oreopoulos, P. (2009). Incentives and services for
college achievement: Evidence from a randomized trial. American Economic
Journal: Applied Economics, 1:136–163.
Angrist, J. and Lavy, V. (2009). The effects of high stakes high school achieve-
ment awards: Evidence from a randomized trial. American Economic Re-
view, 99:1384–1414.
Angrist, J. D. (1990). Lifetime earnings and the Vietnam era draft lottery:
evidence from social security administrative records. American Economic
Review, 80:313–336.
439
