# I Introduction > Correlation, Association, and the Yule–Simpson Paradox > Traditional view of statistics

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 29-30. Cite as [Ding/007_traditional_view_of_statistics.md p.N].

<!-- p.29 -->
1
Correlation, Association, and the
Yule–Simpson Paradox
Causality is central to human knowledge. Two famous quotes from ancient
Greeks are below.
“I would rather discover one causal law than be King of Persia.”
— Democritus
“We do not have knowledge of a thing until we grasped its cause.”
— Aristotle
However, the major part of classic statistics is about association rather
than causation. This chapter will review some basic association measures and
point out their fundamental limitations.
1.1
Traditional view of statistics
A traditional view of statistics is to infer correlation or association among
variables. Based on this view, there is no role for causal inference in statistics.
Two famous aphorisms associated with this view are as follows:
• “Correlation does not imply causation.”
• “You can not prove causality with statistics.”
This book has a very different view: statistics is crucial for understanding
causality. The main focus of this book is to introduce the formal language for
causal inference and develop statistical methods to estimate causal effects in
randomized experiments and observational studies.
3

<!-- p.30 -->
4
1 Correlation, Association, and the Yule–Simpson Paradox
1.2
Some commonly-used measures of association
1.2.1
Correlation and regression
The Pearson correlation coefficient between two random variables Z and Y is
ρZY =
cov(Z, Y )
p
var(Z)var(Y )
,
which measures the linear dependence of Z and Y.
The linear regression of Y on Z is the model
Y = α + βZ + ε,
(1.1)
where E(ε) = 0 and E(εZ) = 0. We can show that the regression coefficient
β equals
β = cov(Z, Y )
var(Z)
= ρZY
s
var(Y )
var(Z).
So β and ρZY always have the same sign.
We can also define multiple regression of Y on Z and X:
Y = α + βZ + γX + ε,
(1.2)
where E(ε) = 0, E(εZ) = 0 and E(εX) = 0. We usually interpret β as the
“effect” of Z on Y , holding X constant or conditioning on X or controlling
for X. Chapter B reviews the basics of linear regression.
More interestingly, the β’s in the above two regressions (1.1) and (1.2)
can be different; they can even have different signs. The following R code
reanalyzed the LaLonde observational data used by Hainmueller (2012). The
main question of interest is the “causal effect” of a job training program
on earnings. The regression controlling for all covariates gives a coefficient
1067.5461 for treat, whereas the regression not controlling for any covariates
gives a coefficient -8506.4954 for treat.
> dat <- read.table("cps1re74.csv", header = TRUE)
> dat$u74 <- as.numeric(dat$re74 ==0)
> dat$u75 <- as.numeric(dat$re75 ==0)
>
> ## linear
regression on the
outcome
> ## . means
regression on all other
variable in dat
> lmoutcome = lm(re78 ~ ., data = dat)
> round(summary(lmoutcome)$coef[2, ], 3)
Estimate
Std. Error
t value
Pr(>|t|)
1067.546
554.060
1.927
0.054
>
> lmoutcome = lm(re78 ~ treat , data = dat)
