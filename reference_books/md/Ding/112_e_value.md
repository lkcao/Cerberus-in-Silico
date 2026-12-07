# IV Difficulties and challenges of observational studies > E-Value: Evidence for Causation in Observational Studies with Unmeasured Confounding > E-value

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 261-262. Cite as [Ding/112_e_value.md p.N].

<!-- p.261 -->
17.2 E-value
235
17.2
E-value
Lemma 17.1 below is useful for deriving interesting corollaries of Theorem
17.1. I relegate its proof to Problem 17.3.
Lemma 17.1 Define β(w1, w2) = w1w2/(w1+w2−1) for w1 > 1 and w2 > 1.
1.β(w1, w2) is symmetric in w1 and w2;
2.β(w1, w2) is increasing in both w1 and w2;
3.β(w1, w2) ≤w1 and β(w1, w2) ≤w2;
4.β(w1, w2) ≤w2/(2w −1), where w = max(w1, w2).
Using Theorem 17.1 and Lemma 17.1(3), we have
rrZU|x ≥rrobs
ZY |x,
rrUY |x ≥rrobs
ZY |x,
or, equivalently,
min(rrZU|x, rrUY |x) ≥rrobs
ZY |x.
Therefore, to explain away the observed relative risk, both confounding mea-
sures rrZU|x and rrUY |x must be at least as large as rrobs
ZY |x. Cornfield et al.
(1959) first derived the inequality rrZU|x ≥rrobs
ZY |x, also called the Cornfield
inequality (Gastwirth et al., 1998). Schlesselman (1978) derived the inequality
rrUY |x ≥rrobs
ZY |x. These are related to to the data processing inequality in
information theory2.
If we define w = max(rrZU|x, rrUY |x), then we can use Theorem 17.1 and
Lemma 17.1(4) to obtain
w2/(2w −1) ≥β(rrZU|x, rrUY |x) ≥rrobs
ZY |x
=⇒
w2 −2rrobs
ZY |xw + rrobs
ZY |x ≥0,
which is a quadratic inequality. One root rrobs
ZY |x −
q
rrobs
ZY |x(rrobs
ZY |x −1) is
always smaller than or equal to 1, so we have
w = max(rrZU|x, rrUY |x) ≥rrobs
ZY |x +
q
rrobs
ZY |x(rrobs
ZY |x −1).
2In information theory, the mutual information
I(A, B) =
ZZ
p(a, b) log2
p(a, b)
p(a)p(b) dadb
measures the dependence between two random variables A and B, where p(·) denotes the
joint or marginal density of (A, B). The data processing inequality is a famous result: if
Z
Y | U, then I(Z, Y ) ≤I(Z, U) and I(Z, Y ) ≤I(U, Y ). Lihua Lei and Bin Yu both
pointed out to me the connection between Cornfield’s inequality and the data processing
inequality.

<!-- p.262 -->
236
17 E-Value
Therefore, to explain away the observed relative risk, the maximum of the
confounding measures rrZU|x and rrUY |x must be at least as large as
rrobs
ZY |x +
q
rrobs
ZY |x(rrobs
ZY |x −1). Based on this result, VanderWeele and Ding
(2017) introduced the following notion of E-value for measuring the evidence
of causation with observational studies.
Definition 17.1 (E-Value) With the observed conditional risk ratio rrobs
ZY |x,
define the E-Value as
rrobs
ZY |x +
q
rrobs
ZY |x(rrobs
ZY |x −1).
The E-value is defined for the parameter rrobs
ZY |x. In practice, rrobs
ZY |x is
estimated with sampling error. We can calculate the E-value based on the
estimated rrobs
ZY |x, as well as the corresponding E-values for the lower and
upper confidence limits of rrobs
ZY |x.
Fisher’s p-value measures the evidence for causal effects in randomized
experiments. We have discussed the p-value based on the FRT in Part II of this
book. However, in observational studies with large sample sizes, p-values can
be a poor measure of evidence for causal effects. Even if the true causal effects
are 0, a tiny amount of unmeasured confounding can bias the estimate, which
can result in extremely small p-values given the small sampling uncertainty.
The sampling uncertainty is usually secondary in observational studies with
large sample sizes, but the uncertainty due to unmeasured confounding is often
the first-order problem that does not diminish with increased sample sizes.
VanderWeele and Ding (2017) argued that the E-value is a better measure of
the evidence for causal effects in observational studies.
17.3
A classic example
I revisit a classic example below.
Example 17.1 Hammond and Horn (1958) used the U.S. population to study
the cigarette smoking and lung cancer relationship. Ignoring covariates, their
data can be represented by a two-by-two table below:
Lung cancer
No lung cancer
Smoker
397
78557
Non-smoker
51
108778
Based on the data, they obtained an estimate of the risk ratio 10.73 with a
95% confidence interval [8.02, 14.36] (see Section A.3.2 for the formulas). To
explain away the point estimate, the E-value is
10.73 +
p
10.73 × (10.73 −1) = 20.95;
