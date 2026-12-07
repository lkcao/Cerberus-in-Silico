# IV Difficulties and challenges of observational studies > E-Value: Evidence for Causation in Observational Studies with Unmeasured Confounding > Cornfield-type sensitivity analysis

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 257-261. Cite as [Ding/111_cornfield_type_sensitivity_analysis.md p.N].

<!-- p.257 -->
17
E-Value: Evidence for Causation in
Observational Studies with Unmeasured
Confounding
All the methods discussed in Part III rely crucially on the ignorability assump-
tion. They require controlling for all confounding between the treatment and
outcome. However, we cannot use the data to validate the ignorability assump-
tion. Observational studies are often criticized due to the possibility of unmea-
sured confounding. The famous Yule–Simpson Paradox reviewed in Chapter
1 demonstrates that an unmeasured binary confounder can completely over-
turn an observed association between the treatment and outcome. However,
to overturn a larger observed association, this unmeasured confounder must
have a stronger association with the treatment and the outcome. In other
words, not all observational studies are created equal. Some provide stronger
evidence for causation than others.
The following three chapters will discuss various sensitivity analysis tech-
niques that can quantify the evidence of causation based on observational
studies in the presence of unmeasured confounding. This chapter starts with
the E-value, introduced by VanderWeele and Ding (2017) based on the theory
in Ding and VanderWeele (2016). It is more useful for observational studies
using logistic regressions to estimate the conditional risk ratio of a treatment
on a binary outcome. Chapter 18 discusses sensitivity analysis for the average
causal effect based on outcome regression, IPW, and doubly robust estima-
tion. Chapter 19 discusses Rosenbaum’s framework for sensitivity analysis for
matched observational studies.
17.1
Cornfield-type sensitivity analysis
Although we do not assume ignorability given X:
Z / {Y (1), Y (0)} | X,
we still assume latent ignorability given X and an unmeasured confounder U:
Z
{Y (1), Y (0)} | (X, U).
231

<!-- p.258 -->
232
17 E-Value
The technique in this chapter works the best for a binary outcome Y although
it can be extended to other non-negative outcomes (Ding and VanderWeele,
2016). Focus on binary Y now. The true conditional causal effect on the risk
ratio scale is defined as
rrtrue
ZY |x = pr{Y (1) = 1 | X = x}
pr{Y (0) = 1 | X = x},
and the observed conditional risk ratio equals
rrobs
ZY |x = pr(Y = 1 | Z = 1, X = x)
pr(Y = 1 | Z = 0, X = x).
In general, with an unmeasured confounder U, they are different:
rrtrue
ZY |x ̸= rrobs
ZY |x
because
rrtrue
ZY |x =
R
pr(Y = 1 | Z = 1, X = x, U = u)f(u | X = x)du
R
pr(Y = 1 | Z = 0, X = x, U = u)f(u | X = x)du
and
rrobs
ZY |x =
R
pr(Y = 1 | Z = 1, X = x, U = u)f(u | Z = 1, X = x)du
R
pr(Y = 1 | Z = 0, X = x, U = u)f(u | Z = 0, X = x)du
are averaged over different distributions of U.
Historically, Doll and Hill (1950) found that the risk ratio of cigarette
smoking on lung cancer was 9 even after adjusting for many observed covari-
ates X1. Fisher (1957) criticized their result to be noncausal because it is
possible that a hidden gene simultaneously causes cigarette smoking and lung
cancer although the true causal effect of cigarette smoking on lung cancer
is absent. This is the common cause hypothesis, also discussed by Reichen-
bach (1957). Cornfield et al. (1959) took a more constructive perspective and
asked: how strong this unmeasured confounder must be to explain away the
observed association between cigarette smoking and lung cancer? Below we
will use Ding and VanderWeele (2016)’s general formulation of the problem.
Consider the following causal diagram:
U


Z
Y
which conditions on X. So Z
Y | (X, U). Conditioning on X and U, we
1Their original analysis was based on a case-control study and estimated the odds ratio
of cigarette smoking on lung cancer. But the risk ratio is close to the odds ratio since lung
cancer is a rare outcome; see Proposition 1.1.

<!-- p.259 -->
17.1 Cornfield-type sensitivity analysis
233
observe no association between Z and Y ; but conditioning on only X, we
observe an association between Z and Y . Although we can allow U to be
general as Ding and VanderWeele (2016), we assume that U is binary to
simplify the presentation.
Define two sensitivity parameters:
rrZU|x = pr(U = 1 | Z = 1, X = x)
pr(U = 1 | Z = 0, X = x)
measures the treatment-confounder association, and
rrUY |x = pr(Y = 1 | U = 1, X = x)
pr(Y = 1 | U = 0, X = x),
measures the confounder-outcome association, conditional on covariates X =
x. We can show the main result below.
Theorem 17.1 Under Z
Y | (X, U), assume
rrobs
ZY |x > 1,
rrZU|x > 1,
rrUY |x > 1.
(17.1)
We have
rrobs
ZY |x ≤
rrZU|xrrUY |x
rrZU|x + rrUY |x −1.
In Theorem 17.1, we assume (17.1) without loss of generality. If rrobs
ZY |x <
1, we can relabel the treatment and control levels to ensure rrobs
ZY |x > 1.
If rrZU|x < 1, we can redefine the unmeasured confounder U as 1 −U to
ensure rrZU|x > 1. If rrobs
ZY |x > 1 and rrZU|x > 1, then rrUY |x > 1 holds
automatically. I relegate this subtle technical detail to Problem 17.2.
Theorem 17.1 shows the upper bound of the observed risk ratio of the
treatment on the outcome if the conditional independence Z
Y | (X, U)
holds. Under this conditional independence assumption, the association be-
tween the treatment and the outcome is purely due to the association be-
tween the treatment and the confounder rrZU|x, and the association be-
tween the confounder and the outcome, rrUY |x. The upper bound equals
rrZU|x × rrUY |x/(rrZU|x + rrUY |x −1). A similar inequality appeared in
Lee (2011). It is also related to Cochran’s formula or the omitted-variable bias
formula for linear models, which was reviewed in Problem 16.2.
Reversely, to generate a certain value of the observed risk ratio rrobs
ZY |x,
the two confounding measures rrZU|x and rrUY |x cannot be arbitrary. Their
function rrZU|x × rrUY |x/(rrZU|x + rrUY |x −1) must be at least at large
as rrobs
ZY |x.
I will give the proof of Theorem 17.1 below.
Proof of Theorem 17.1: Define
f1,x = pr(U = 1 | Z = 1, X = x),
f0,x = pr(U = 1 | Z = 0, X = x).

<!-- p.260 -->
234
17 E-Value
We can decompose rrobs
ZY |x as
rrobs
ZY |x
=
pr(Y = 1 | Z = 1, X = x)
pr(Y = 1 | Z = 0, X = x)
=

pr(U = 1 | Z = 1, X = x)pr(Y = 1 | Z = 1, U = 1, X = x)
+ pr(U = 0 | Z = 1, X = x)pr(Y = 1 | Z = 1, U = 0, X = x)


pr(U = 1 | Z = 0, X = x)pr(Y = 1 | Z = 0, U = 1, X = x)
+ pr(U = 0 | Z = 0, X = x)pr(Y = 1 | Z = 0, U = 0, X = x)

=

pr(U = 1 | Z = 1, X = x)pr(Y = 1 | U = 1, X = x)
+ pr(U = 0 | Z = 1, X = x)pr(Y = 1 | U = 0, X = x)


pr(U = 1 | Z = 0, X = x)pr(Y = 1 | U = 1, X = x)
+ pr(U = 0 | Z = 0, X = x)pr(Y = 1 | U = 0, X = x)

=
f1,xrrUY |x + 1 −f1,x
f0,xrrUY |x + 1 −f0,x
=
(rrUY |x −1)f1,x + 1
rrUY |x−1
rrZU|x f1,x + 1
.
We can verify that rrobs
ZY |x is increasing in f1,x using the result in Problem
17.1. So letting f1,x = 1, we have
rrobs
ZY |x ≤(rrUY |x −1) + 1
rrUY |x−1
rrZU|x
+ 1
=
rrZU|xrrUY |x
rrZU|x + rrUY |x −1.
□
In the proof of Theorem 17.1, we have obtain an identity
rrobs
ZY |x = (rrUY |x −1)f1,x + 1
rrUY |x−1
rrZU|x f1,x + 1
.
(17.2)
But this identity involves three parameters
{f1,x, rrZU|x, rrUY |x};
see Problem 17.4 for a related formula. In contrast, the upper bound in The-
orem 17.1 involves only two parameters
{rrZU|x, rrUY |x}
which measure the strength of the confounder. Mathematically, the identity
17.2 is stronger than the inequality in Theorem 17.1. However, 17.2 involves
more sensitivity parameters compared with Theorem 17.1. Therefore, we face
a trade-off of accuracy and convenience in sensitivity analysis.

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
