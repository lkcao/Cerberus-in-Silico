# IV Difficulties and challenges of observational studies > E-Value: Evidence for Causation in Observational Studies with Unmeasured Confounding

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 257-257. Cite as [Ding/110_e_value_evidence_for_causation_in_observational.md p.N].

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
