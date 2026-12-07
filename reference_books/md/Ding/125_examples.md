# IV Difficulties and challenges of observational studies > Rosenbaum-Style p-Values for Matched Observational Studies with Unmeasured Confounding > Examples

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 285-289. Cite as [Ding/125_examples.md p.N].

<!-- p.285 -->
19.3 Examples
259
where (R1, . . . , Rn) are the ranks of (|ˆτ1|, . . . , |ˆτn|).
What is the null distribution of the test statistic T under Assumption 19.1
with a general Γ? It can be quite complicated because Assumption 19.1 does
not fully specify the exact values of the πi1’s. Fortunately, we do not need
to know the exact distribution of T but rather the worst-case distribution
of T that yields the largest p-value under Assumption 19.1. This worst-case
distribution corresponds to
Si
IID
∼Bernoulli

Γ
1 + Γ

.
The corresponding distribution of T has mean
EΓ(T) =
Γ
1 + Γ
n
X
i=1
qi,
and variance
varΓ(T) =
Γ
(1 + Γ)2
n
X
i=1
q2
i ,
with a Normal approximation
T −
Γ
1+Γ
Pn
i=1 qi
q
Γ
(1+Γ)2
Pn
i=1 q2
i
→N(0, 1)
in distribution. In practice, we can report a sequence of p-values as a function
of Γ.
19.3
Examples
19.3.1
Revisiting the LaLonde data
We conduct Rosenbaum-style sensitivity analysis in the matched LaLonde
data. Using the Matching package, we can construct the matched dataset.
library("Matching")
library("sensitivitymv ")
library("sensitivitymw ")
dat <- read.table("cps1re74.csv",header=T)
dat$u74 <- as.numeric(dat$re74 ==0)
dat$u75 <- as.numeric(dat$re75 ==0)
y = dat$re78
z = dat$treat
x = as.matrix(dat[, c("age", "educ", "black",
"hispan", "married", "nodegree",

<!-- p.286 -->
260
19 Sensitivity Analysis in Matching
"re74", "re75", "u74", "u75")])
matchest = Match(Y = y, Tr = z, X = x)
ytreated = y[matchest$index.treated]
ycontrol = y[matchest$index.control]
datamatched = cbind(ytreated , ycontrol)
We consider using the test statistic T = Pn
i=1 Si|ˆτi|. Under the ideal MPE
with Γ = 1, we can simulate the distribution of T and obtain the p-value 0.002,
as shown in the first subfigure in Figure 19.1. With a slightly larger Γ = 1.1,
the worst-case distribution of T shifts to the right, and the p-value increases
to 0.011. If we further increase Γ to 1.3, then the worst-case distribution of T
shifts further and the p-value exceeds 0.05. Figure 19.2 shows the histogram of
the ˆτi’s and the p-value as a function of Γ; Γ = 1.233 measures the maximum
confounding that we can still reject the null hypothesis at level 0.05.
We can also use the senmw function in the sensitivitymw package to obtain
a sequence of p-values against Γ.
Gamma
= seq(1, 1.4, 0.001)
Pvalue = Gamma
for(i in 1: length(Gamma ))
{
Pvalue[i] = senmw(datamatched , gamma = Gamma[i],
method = "t")$pval
}
Figure 19.2 shows the plot of the p-value against Γ.
19.3.2
Two examples from Rosenbaum’s packages
The erpcp dataset is from the R package sensitivitymw. It contains n = 39
matched pairs of a welder and a control, based on observed covariates age
and smoking. The outcome is the DNA elution rate. Figure 19.3(a) shows
the histogram of the within-pair differences of the outcomes and the p-value
against Γ based on the pair t-statistic. The following R code generates Figure
19.3a.
par(mfrow = c(1, 2), mai = c(0.8 , 0.8, 0.3, 0.3))
data(erpcp)
hist(erpcp[, 1] - erpcp[, 2], main = "erpcp",
xlab = expression(hat(tau)[i]),
freq = FALSE)
Gamma
= seq(1, 5, 0.005)
Pvalue = Gamma
for(i in 1: length(Gamma ))
{
Pvalue[i] = senmw(erpcp , gamma = Gamma[i], method = "t")$pval
}
gammastar = Gamma[which(Pvalue
>= 0.05)[1]]

<!-- p.287 -->
19.3 Examples
261
500000
600000
700000
800000
900000
1000000
1100000
p =  0.002
Γ = 1
500000
600000
700000
800000
900000
1000000
1100000
p =  0.011
Γ = 1.1
500000
600000
700000
800000
900000
1000000
1100000
p =  0.084
Γ = 1.3
FIGURE 19.1: The worst-case distributions of T = Pn
i=1 Si|ˆτi| with Si IID
Bernoulli(Γ/(1 + Γ)), based on the matched LaLonde data.

<!-- p.288 -->
262
19 Sensitivity Analysis in Matching
τ^i
Density
−20000
0
20000
40000
60000
0e+00
2e−05
4e−05
6e−05
8e−05
1.0
1.1
1.2
1.3
1.4
0.00
0.05
0.10
0.15
Γ
p−value
FIGURE 19.2: p-value as a function of Γ, based on the matched LaLonde
data.

<!-- p.289 -->
19.4 Homework Problems
263
gammastar
plot(Pvalue ~ Gamma , type = "l",
xlab = expression(Gamma),
ylab = "p-value")
abline(h = 0.05, lty = 2)
abline(v = gammastar , lty = 2)
The lead250 dataset is from the R package sensitivitymw. It contains
n = 250 matched pairs of a daily smoker and a control of nonsmoker, based
on observed covariates gender, age, race education level, and household income
from NHANES. The outcome is the blood lead level in µg/l. Figure 19.3(b)
shows the histogram of the within-pair differences of the outcomes and the
p-value against Γ based on the pair t-statistic. The following R code generates
Figure 19.3b.
par(mfrow = c(1, 2), mai = c(0.8 , 0.8, 0.3, 0.3))
data(lead250)
hist(lead250[, 1] - lead250[, 2],
main = "lead250",
xlab = expression(hat(tau)[i]),
freq = FALSE)
Gamma
= seq(1, 2.5, 0.001)
Pvalue = Gamma
for(i in 1: length(Gamma ))
{
Pvalue[i] = senmw(lead250 , gamma = Gamma[i], method = "t")$pval
}
gammastar = Gamma[which(Pvalue
>= 0.05)[1]]
gammastar
plot(Pvalue ~ Gamma , type = "l",
xlab = expression(Gamma), ylab = "p-value")
abline(h = 0.05, lty = 2)
abline(v = gammastar , lty = 2)
19.4
Homework Problems
19.1
A model for Assumption 19.1
Assumption 19.1 has the following equivalent form.
Assumption 19.2 The propensity score satisfies the following model
log
πij
1 −πij
= g(Xi) + γUij,
(i = 1, . . . , n; j = 1, 2)
