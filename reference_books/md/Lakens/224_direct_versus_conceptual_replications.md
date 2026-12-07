# Replication Studies > Direct versus conceptual replications

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 507-509. Cite as [Lakens/224_direct_versus_conceptual_replications.md p.N].

<!-- p.507 -->
17.2. Direct versus conceptual replications
follow-up question is then “Where are we to draw the line? Where does this ‘high improba-
bility’ begin?” Popper argues that even if any low probability event can occur, they are not
reproducible at will. Any single study can reveal any possible effect, but a prediction should
be considered falsified if we fail to see “the predictable and reproducible occurrence of sys-
tematic deviations”. This is why replication is considered a ‘cardinal rule’ in methodological
falsificationism: When observations are probabilistic, only the replicable occurrence of low
probability events can be taken as the falsification of a prediction. A single p < 0.05 is not
considered sufficient; only if close replication studies repeatedly observe a low probability
event does Popper allow us to ‘practically falsify’ probabilistic predictions.
17.2 Direct versus conceptual replications
As Schmidt (2009) writes “There is no such thing as an exact replication.” However, it
is possible to 1) repeat an experiment where a researcher stays as closely as possible to the
originalstudy, 2)repeatanexperimentwherethereitislikelythereissomevariationinfactors
that are deemed irrelevant, and 3) knowingly vary aspects of a study design. Popper agrees:
“We can never repeat an experiment precisely — all we can do is to keep certain conditions
constant, within certain limits.” One of the first extensive treatments of replication comes
from Sidman (1960). He distinguishes direct replications from systematic replications
(which I refer to here as conceptual replications). Sidman writes:
Where direct replication helps to establish generality of a phenomenon
among the members of a species, systematic replication can accomplish
this and, at the same time, extend its generality over a wide range of
different situations.
If the same result is observed when systematically varying auxiliary assumptions we build
confidence in the general nature of the finding, and therefore, in the finding itself. The
more robust an effect is to factors that are deemed irrelevant, the less likely it is that the effect
is caused by a confound introduced by one of these factors. If a prediction is confirmed
across time, locations, in different samples of participants, by different experimenters, and
with different measures of the same variable, then the likelihood of confounds underlying
all these interrelated effects decreases. If conceptual replications are successful, they yield
more information than a direct replication, because a conceptual replication generalizes the
finding beyond the original context. However, this benefit is only present if the conceptual
replication is successful. Sidman warns:
But this procedure is a gamble. If systematic replication fails, the original
experiment will still have to be redone, else there is no way of determining
497

<!-- p.508 -->
Chapter 17. Replication Studies
whether the failure to replicate stemmed from the introduction of new
variables in the second experiment, or whether the control of relevant
factors was inadequate in the first one.
Sometimes there is no need to choose between a direct replication and a conceptual repli-
cation, as both can be performed. Researchers can perform replication and extension
studies where an original study is replicated, but additional conditions are added that test a
novel hypotheses. Sidman (1960) refers to this as the baseline technique where an original
effect is always part of the experimental design, and variations are tested against the base-
line effect. Replication and extension studies are one of the best ways to build cumulative
knowledge and develop strong scientific theories (Bonett, 2012).
It is often difficult to reach agreement on whether a replication study is a direct replication
or a conceptual replication, because researchers can disagree about whether changes are
theoretically relevant or not. Some authors have chosen to resolve this difficulty by defining
a replication study as “a study for which any outcome would be considered diagnostic
evidence about a claim from prior research” (Nosek & Errington, 2020). However, this
definition is too broadto be useful in practice. It has limited use when theoreticalpredictions
are vague (which regrettably holds for most research lines in psychology), and it does not
sufficiently acknowledge that it is important to specify falsifiable auxiliary hypotheses. The
specification of falsifiable auxiliary hypothesis in replication studies lies at the core of the
Systematic Replications Framework (Tunç & Tunç, 2023). The idea is that researchers
should specify the auxiliary hypotheses that are assumed to be relevant. In principle the
number of auxiliary hypotheses is infinite, but as Uygun-Tunç and Tunç (2023) write: “it
is usually assumed that the exact color of the lab walls, the elevation of the lab above the
sea level, the exact design of the chairs used by the subjects, the humidity of the room that
the study takes place or many other minute details do not significantly influence the study
outcomes.” These factors are relegated to the ceteris paribus clause, meaning that any
differences on these factors are not considered relevant, and for all purposes studies can be
treated as ‘all equal’ - even if the color of the walls differs between an original and a replication
study. No replication study is exactly the same as the original study (Schmidt, 2009), and
some differences in auxiliary hypotheses are meaningfully different. The challenge is to
identify which auxiliary hypotheses explain failures to replicate an original study.
A direct replication study that yields no statistically significant effect can have three inter-
pretations (Schmidt, 2009; Tunç & Tunç, 2023). First, it is possible that the replication
study yielded a Type 2 error. Second, it is possible that the original study was a Type 1 error.
Third, some of the auxiliary assumptions that have been relegated to the ceteris paribus
clause actually matter more than researchers might have thought. To resolve disagreements
between the results of original and replication studies researchers should perform a set
of studies that systematically varies those auxiliary hypotheses that are most crucial for a
theoretical viewpoint. Resolving inconsistencies in science is an effortful process that can
be facilitated by engaging in an adversarial collaboration, where two teams join forces
498

<!-- p.509 -->
17.3. Analyzing Replication Studies.
to resolve inconsistencies (Mellers et al., 2001). Opposing teams can point out the most
crucial auxiliary hypotheses to test, and severely test different theories.
17.3 Analyzing Replication Studies.
Thereare multiplewaysto statisticallyanalyzea replicationstudy(S. F. Anderson &Maxwell,
2016). The most straightforward statistical approach is also the least common: Testing
whether the effect sizes in the original and replication studies are statistically different from
each other. Two effect sizes from an independent t-test can be tested against each other
using:
𝑍Diff =
𝛿1 −𝛿2
√𝑉𝛿1 + 𝑉𝛿2
where the difference between the two Cohen’s d effect sizes is divided by the standard error
of the difference score, based on the square root of the combined variances of the effect sizes
(Borenstein, 2009, formula 19.6 and 19.7). This formula provides a hint why researchers
rarely test for differences between effect sizes. The standard error of the difference score is
based on the variance in the original and replication study. If the original study has a small
sample size, the variance will be large, and a test of the difference between effect sizes can
have very low power.
Let’s take a look at an original non-preregistered study which observed an effect size of d =
0.6 in an independent t-test with 30 participants in each group. A preregistered replication
study is performed which observed an effect size of 0 with 100 participants in each group.
Testing the two effect sizes against each other can be achieved in three ways that are in
principle identical (although the exact implementation, such as computing Cohen’s d or
Hedges’ g, might yield slightly different p-values). The first is to compute the corresponding
p-value for the Z-test in the formula above. The other two ways are implemented in the
metafor package and consist of a heterogeneity analysis and a moderator analysis. These
two approaches are mathematically identical. In the heterogeneity analysis we test if the
variability in effect sizes (even though there are only two) is greater than expected based only
on random variation.
d1 <- escalc(n1i = 30,
n2i = 30,
di = 0.6,
measure = "SMD")
d2 <- escalc(n1i = 100,
n2i = 100,
di = 0.0,
measure = "SMD")
metadata <- data.frame(yi = c(d1$yi, d2$yi),
499
