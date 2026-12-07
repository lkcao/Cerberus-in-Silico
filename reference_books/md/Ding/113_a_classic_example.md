# IV Difficulties and challenges of observational studies > E-Value: Evidence for Causation in Observational Studies with Unmeasured Confounding > A classic example

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 262-263. Cite as [Ding/113_a_classic_example.md p.N].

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
