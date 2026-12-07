# I Introduction > Correlation, Association, and the Yule–Simpson Paradox > Some commonly-used measures of association

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 30-33. Cite as [Ding/008_some_commonly_used_measures_of_association.md p.N].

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

<!-- p.31 -->
1.2 Some commonly-used measures of association
5
> round(summary(lmoutcome)$coef[2, ], 3)
Estimate
Std. Error
t value
Pr(>|t|)
-8506.495
712.766
-11.934
0.000
1.2.2
Contingency tables
We can represent the joint distribution of two binary variables Z and Y by a
two-by-two contingency table. With pzy = pr(Z = z, Y = y), we can summa-
rize the joint distribution in the following table:
Y = 1
Y = 0
Z = 1
p11
p10
Z = 0
p01
p00
Viewing Z as the treatment or exposure and Y as the outcome, we can
define the risk difference as
rd
=
pr(Y = 1 | Z = 1) −pr(Y = 1 | Z = 0)
=
p11
p11 + p10
−
p01
p01 + p00
,
the risk ratio as
rr
=
pr(Y = 1 | Z = 1)
pr(Y = 1 | Z = 0)
=
p11
p11 + p10
.
p01
p01 + p00
,
and the odds ratio1 as
or
=
pr(Y = 1 | Z = 1)/pr(Y = 0 | Z = 1)
pr(Y = 1 | Z = 0)/pr(Y = 0 | Z = 0)
=
p11
p11+p10 /
p10
p11+p10
p01
p01+p00 /
p00
p01+p00
=
p11p00
p10p01
.
The terminology “risk difference”, “risk ratio”, and “odds ratio” comes
from epidemiology. Because the outcomes in epidemiology are often diseases,
it is natural to use the name “risk” for the probability of having diseases.
We have the following simple facts about these measures.
Proposition 1.1 (1) The following statements are all equivalent2: Z
Y ,
1In probability theory, the odds of an event is defined as the ratio of the probability that
the event happens over the probability that the event does not happen.
2This book uses the notation
to denote independence or conditional independence of
random variables. The notation is due to Dawid (1979).

<!-- p.32 -->
6
1 Correlation, Association, and the Yule–Simpson Paradox
rd = 0, rr = 1, and or = 1. (2) If pzy’s are all positive, then rd > 0
is equivalent to rr > 1 and is also equivalent to or > 1. (3) or ≈rr if
pr(Y = 1 | Z = 1) and pr(Y = 1 | Z = 0) are small.
I leave the proofs of statements (1) and (2) as Problem 1.1. Statement (3)
is informal. The approximation holds because the odds p/(1 −p) is close to
the probability p for rare diseases with p ≈0: by Taylor expansion p/(1−p) =
p + p2 + · · · ≈p. In epidemiology, if the outcome represents the occurrence of
a rare disease, then it is reasonable to assume that pr(Y = 1 | X = 1) and
pr(Y = 1 | X = 0) are small.
We can also define conditional versions of the rd, rr, and or if the prob-
abilities are replaced by the conditional probabilities given another variable
X, i.e., pr(Y = 1 | Z = 1, X = x) and pr(Y = 1 | Z = 0, X = x).
With counts nzy = #{i : Zi = z, Yi = y}, we can summarize the observed
data in the following two-by-two table:
Y = 1
Y = 0
Z = 1
n11
n10
Z = 0
n01
n00
We can estimate rd, rr, and or by replacing the true probabilities by the
sample proportions ˆpzy = nzy/n, where n is the total sample size (see Chapter
A.3.2). In R, functions fisher.test performs an exact test and chisq.test
performs an asymptotic test for Z
Y based on a two-by-two table of observed
data.
Example 1.1 Bertrand and Mullainathan (2004) conducted a randomized ex-
periment on resumes to study the effect of perceived race on callbacks for in-
terviews. They randomly assigned Black-sounding or White-sounding names
on fictitious resumes to help-wanted ads in Boston and Chicago newspapers.
The following two-by-two table summarizes perceived race and callback:
> resume = read.csv("resume.csv")
> Alltable = table(resume$race , resume$call)
> Alltable
0
1
black
2278
157
white
2200
235
The two rows have the same total count, so it is apparent that White-
sounding names received more callbacks. Fisher’s exact test below shows that
this difference is statistically significant.
> fisher.test(Alltable)
Fisher ’s Exact
Test for Count
Data
data:
Alltable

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
