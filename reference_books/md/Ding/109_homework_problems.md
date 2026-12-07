# IV Difficulties and challenges of observational studies > Difficulties of Unconfoundedness in Observational Studies for Causal Effects > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 254-257. Cite as [Ding/109_homework_problems.md p.N].

<!-- p.254 -->
22816 Difficulties of Unconfoundedness in Observational Studies for Causal Effects
3.
XZ is an instrumental variable that affects the outcome only
through the treatment. In the diagram above, including it in the
analysis does not bias the estimate but increases the variability of
the estimate. However, with unmeasured confounding, including it
in the analysis amplifies the bias as shown in Section 16.3.1.
4.
XY affects the outcome only but not the treatment. Without con-
ditioning on it, the unconfoundedness assumption still holds. Since
they are predictive of the outcome, including them in analysis often
improves precision.
5.
XI is affected by the treatment and outcome. It is a post-treatment
variable, not a pretreatment covariate. We should not include it if
the goal is to infer the effect of the treatment on the outcome. We
will discuss issues with post-treatment variables in causal inference
in Part VI of this book.
If we believe the above causal diagram, we should adjust for at least X to
remove bias and more ideally, further adjust for XY to reduce variance.
16.4
Homework Problems
16.1
More details for the formula of Z-bias
Verify (16.1).
16.2
Cochran’s formula or the omitted variable bias formula
Sir David Cox calls the following result Cochran’s formula (Cochran, 1938;
Cox, 2007) and econometricians call it the omitted variable bias formula (An-
grist and Pischke, 2008). A special case appeared in Fisher (1925). It is also
a counterpart of the Frisch–Waugh–Lovell theorem in Chapter B.3.
The formula has two versions. All vectors below are column vectors.
1. (Population version) Assume (yi, x1i, x2i)n
i=1 are IID, where yi is a
scalar, xi1 has dimension K, and xi2 has dimension L.
We have the following OLS decompositions of random variables
yi
=
βT
1xi1 + βT
2x2i + εi,
(16.2)
yi
=
γTxi1 + ei,
(16.3)
xi2
=
δTxi1 + vi.
(16.4)
Equation (16.2) is called the long regression, and Equation (16.3) is
called the short regression. In Equation (16.4), δ is a matrix because

<!-- p.255 -->
16.4 Homework Problems
229
it is a regression of a vector on a vector. You can view (16.4) as
regression of each component of xi2 on xi1.
Show that γ = β1 + δβ2.
2. (Sample version) We have an n × 1 vector Y , an n × K matrix X1,
and an n × L matrix X2. We do not assume any randomness. All
results below are purely linear algebra.
We can obtain the following OLS fits:
Y
=
X1 ˆβ1 + X2 ˆβ2 + ˆε,
Y
=
X1ˆγ + ˆe,
X2
=
X1ˆδ + ˆv,
where ˆε, ˆe, ˆv are the residuals. Again, the last OLS fit means the
OLS fit of each column of X2 on X1, and therefore the residual ˆv is
an n × L matrix.
Show that ˆγ = ˆβ1 + ˆδ ˆβ2.
Remark: The product terms δβ2 and ˆδ ˆβ2 are often referred to as the
omitted-variable bias at the population level and sample level, respectively.
16.3
Recommended reading
Imbens (2020) reviews and compares the roles of potential outcomes and
causal diagrams for causal inference.

<!-- p.256 -->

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
