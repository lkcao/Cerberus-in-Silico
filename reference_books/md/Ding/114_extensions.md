# IV Difficulties and challenges of observational studies > E-Value: Evidence for Causation in Observational Studies with Unmeasured Confounding > Extensions

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 263-267. Cite as [Ding/114_extensions.md p.N].

<!-- p.263 -->
17.4 Extensions
237
to explain away the lower confidence limit, the E-value is
8.02 +
p
8.02 × (8.02 −1) = 15.52.
Figure 17.1 shows the joint values of the two confounding measures to
explain away the point estimate and lower confidence limit of the risk ratio.
In particular, to explain away the point estimate, they must lie in the area
above the solid curve; to explain away the lower confidence limit, they must
lie in the area above the dashed curve.3
The simple R code below computes the numbers in Example 17.1:
> ## e-value
based on RR
> evalue = function(rr)
+ {
+
rr + sqrt(rr*(rr - 1))
+ }
>
> p1
= 397/(397+78557)
> p0
= 51/(51+108778)
> rr
= p1/p0
> logrr = log(p1/p0)
> se
= sqrt (1/397+1/51-1/(397+78557) -1/ (51+108778))
> upper = exp(logrr +1.96*se)
> lower = exp(logrr -1.96*se)
>
> ## point
estimate
> rr
[1]
10.72978
> ## lower CI
> lower
[1]
8.017414
> ## e-value
based on rr
> evalue(rr)
[1]
20.94733
> ## e-value
based on lower CI
> evalue(lower)
[1]
15.51818
17.4
Extensions
17.4.1
E-value and Bradford Hill’s criteria for causation
The E-value provides evidence for causation. But evidence is not a proof.
With a larger E-value, we need a stronger unmeasured confounder to explain
3Based on some simple algebra, the solid curve and dashed curve are both hyperbolas.

<!-- p.264 -->
238
17 E-Value
RRZU
RRUY
G
G
5
10
15
20
25
30
35
40
5
10
15
20
25
30
35
40
(15.52, 15.52)
(20.95, 20.95)
RRZURRUY (RRZU + RRUY −1) = 10.73
RRZURRUY (RRZU + RRUY −1) = 8.02
FIGURE 17.1: Magnitude of confounding to explain away the observed risk
ratio based on the data from Hammond and Horn (1958)
away the observed risk ratio; the evidence for causation is stronger. With a
smaller E-value, we need a weaker unmeasured confounder to explain away
the observed risk ratio; the evidence for causation is weaker. Coupled with the
discussion in Section 17.5.1, a larger observed risk ratio has stronger evidence
for causation. This is closely related to Sir Bradford Hill’s first criterion for
causation: strength of the association (Bradford Hill, 1965). Theorem 17.1
provides a mathematical quantification of his heuristic argument.
In a famous paper, Bradford Hill (1965) proposed a set of nine criteria to
provide evidence for causation between a presumed cause and outcome.
Definition 17.2 Bradford Hill gave nine criteria for causation:
1. strength;
2. consistency;
3. specificity;
4. temporality;

<!-- p.265 -->
17.4 Extensions
239
5. biological gradient;
6. plausibility;
7. coherence;
8. experiment;
9. analogy.
The E-value is a way to justify his first criterion. That is, stronger as-
sociation often provides stronger evidence for causation because to explain
away stronger association, we need stronger confounding measures. We have
discussed randomized experiments in Part II, which corroborates his eighth
criterion. Due to the space limit, I omit the detailed discussion of his other
criteria and encourage the readers to read Bradford Hill (1965). Recently, this
paper has been re-printed as Bradford Hill (2020) with insightful comments
from many leading researchers in causal inference.
17.4.2
E-value after logistic regression
With a binary outcome, it is common for epidemiologists to use a logistic
regression of the outcome Yi on the treatment indicator Zi and covariates Xi:
pr(Yi = 1 | Zi, Xi) =
eβ0+β1Zi+βT
2Xi
1 + eβ0+β1Zi+βT
2Xi .
In the logistic model above, the coefficient of Zi is the log of the conditional
odds ratio between the treatment and the outcome given the covariates:
β1 = log pr(Yi = 1 | Zi = 1, Xi = x)/pr(Yi = 0 | Zi = 1, Xi = x)
pr(Yi = 1 | Zi = 0, Xi = x)/pr(Yi = 0 | Zi = 0, Xi = x).
Importantly, the logistic model assumes a common odds ratio across all values
of the covariates. Moreover, when the outcome is rare in that pr(Yi = 1 | Zi =
1, Xi = x) and pr(Yi = 1 | Zi = 0, Xi = x) are close to 0, the conditional odds
ratio approximates the conditional risk ratio (see Proposition 1.1(3)):
β1 ≈log pr(Yi = 1 | Zi = 1, Xi = x)
pr(Yi = 1 | Zi = 0, Xi = x) = log rrobs
ZY |x.
Therefore, based on the estimated logistic regression coefficient and the cor-
responding confidence limits, we can calculate the E-value immediately. This
is the leading application of the E-value.
Example 17.2 The NCHS2003.txt contains the National Center for Health
Statistics birth certificate data, with the following binary indicator variables
useful for us:

<!-- p.266 -->
240
17 E-Value
PTbirth
pre-term birth
preeclampsia
pre-eclampsia
ageabove35
an older mother with age ≥35 (the treatment)
somecollege
college education
mar
marital status
smoking
smoking status
drinking
drinking status
hispanic
mother’s ethnicity
black
mother’s ethnicity
nativeamerican
mother’s ethnicity
asian
mother’s ethnicity
This version of the data is from Valeri and Vanderweele (2014). This ex-
ample focuses on the outcome PTbirth and Problem 17.5 focuses on the out-
come pre-eclampsia, a multisystem hypertensive disorder of pregnancy. The
following R code computes the E-values after fitting a logistic regression. Based
on the E-values, we conclude that to explain away the point estimate, the max-
imum confounding measure must be larger than 1.94, and to explain away the
lower confidence limit, the maximum confounding measure must be larger than
1.91. Although these confounding measures are not as strong as those in Sec-
tion 17.3, they appear to be fairly large in epidemiologic studies.
The simple R code below computes the numbers in Example 17.2:
> NCHS2003 = read.table("NCHS2003.txt", header = TRUE , sep = "\t")
> ## outcome: PTbirth
> y_logit = glm(PTbirth ~ ageabove35 +
+
mar + smoking + drinking + somecollege +
+
hispanic + black + nativeamerican + asian ,
+
data = NCHS2003 ,
+
family = binomial)
> log_or
= summary(y_logit)$coef[2, 1:2]
> est
= exp(log_or [1])
> lower.ci = exp(log_or[1] - 1.96*log_or [2])
> est
Estimate
1.305982
> evalue(est)
Estimate
1.938127
> lower.ci
Estimate
1.294619
> evalue(lower.ci)
Estimate
1.912211

<!-- p.267 -->
17.5 Critiques and responses
241
17.4.3
Non-zero true causal effect
Theorem 17.1 assumes no true causal effect of the treatment on the outcome.
Ding and VanderWeele (2016) proved a general theorem allowing for a non-
zero true causal effect.
Theorem 17.2 Modify the definition of rrUY |x as
rrUY |x = max
z=0,1
pr(Y = 1 | Z = z, U = 1, X = x)
pr(Y = 1 | Z = z, U = 0, X = x).
Assume (17.1). We have
rrtrue
ZY |x ≥rrobs
ZY |x
.
rrZU|xrrUY |x
rrZU|x + rrUY |x −1.
Theorem 17.1 is a special case of Theorem 17.2 with rrtrue
ZY |x = 1. See the
original paper of Ding and VanderWeele (2016) for the proof of Theorem 17.2.
Without assuming any additional assumptions, Theorem 17.2 states a lower
bound of the true risk ratio rrtrue
ZY |x given the observed risk ratio rrobs
ZY |x and
the two sensitivity parameters rrZU|x and rrUY |x.
When the treatment is apparently preventive to the outcome, the observed
risk ratio is smaller than 1. In this case, Theorems 17.1 and 17.2 are not
directly useful, and we must re-label the treatment levels and calculate the
E-value based on 1/rrobs
ZY |x.
17.5
Critiques and responses
Since the original paper was published, the E-value has become a standard
number reported in many epidemiologic studies. Nevertheless, it also attracted
critiques (Ioannidis et al., 2019). I will review some limitations of E-values
below.
17.5.1
E-value is just a monotone transformation of the risk
ratio
From Figure 17.2, we can see that if the risk ratio is large, then the E-value
rrobs
ZY |x +
q
rrobs
ZY |x(rrobs
ZY |x −1) is nearly 2rrobs
ZY |x which is linear in the risk
ratio. For a small risk ratio, the E-value is more nonlinear in rrobs
ZY |x. Critics
often say that the E-value is merely a monotone transformation of the point
estimator or the confidence limits of the risk ratio. So it does not provide any
additional information.
This is partially true. Indeed, the E-value is entirely based on the point
