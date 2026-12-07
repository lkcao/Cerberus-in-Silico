# II Randomized experiments > Bridging Finite and Super Population Causal Inference

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 155-156. Cite as [Ding/063_bridging_finite_and_super_population_causal_infe.md p.N].

<!-- p.155 -->
9
Bridging Finite and Super Population
Causal Inference
We have focused on the finite population perspective in randomized exper-
iments. It treats all the potential outcomes as fixed numbers. Even if the
potential outcomes are random variables, we can condition on them under the
finite population perspective. The advantages of this perspective are
1.
it focuses on the design of the experiments;
2.
it requires minimal assumptions on the data-generating process of
the outcomes.
However, it is often criticized for having only internal validity but not neces-
sarily external validity, with informal definitions below.
Definition 9.1 (internal validity) The statistical analysis is valid for the
study samples at hand.
Definition 9.2 (external validity) The statistical analysis is valid for a
broader population beyond the study samples.
Obviously, all experimenters want not only the internal validity but also
the external validity of their experiments. Since all statistical properties are
conditional on the potential outcomes for the units we have, the results are
only about the observed units under the finite population perspective. Then a
natural question arises: do the finite population results generalize to a bigger
population?
This is a fair critique of the finite population framework conditional on
the potential outcomes. However, this can be a philosophical question. What
we observed is a finite population, so any experimental design and analysis
directly give us information about this finite population. Randomization only
ensures internal validity given the potential outcomes of these units. The ex-
ternal validity of the results depends on the sampling process of the units.
If the finite population is a representative sample of a larger population we
are interested in, then of course the experimental results also have external
validity. Otherwise, the results based on randomization inference may not
generalize. To rigorously discuss this issue, we need to have a framework with
two levels of randomness, one due to the sampling process of the units and
129

<!-- p.156 -->
130
9 Bridging finite and super population causal inference
the other due to the random assignment of the treatment. See Miratrix et al.
(2018) and Abadie et al. (2020) for formal discussions of this idea.1
For some statisticians, this is just a technical problem. We can change
the statistical framework, assuming that the units are sampled from a su-
perpopulation. Then all the statements are about the population of interest.
This is a convenient framework, although it does not really solve the problem
mentioned above. Below, I will introduce this framework for two purposes:
1.
it gives a different perspective on randomized experiments;
2.
it serves as a bridge between Parts II and III of this book.
The latter purpose is more important since the superpopulation framework
allows us to derive more fruitful results for observational studies in which the
treatment is not randomly assigned.
9.1
CRE
Assume
{Zi, Yi(1), Yi(0), Xi}n
i=1
IID
∼{Z, Y (1), Y (0), X}
from a superpopulation. So we can drop the subscript i for quantities of this
population. With a little abuse of notation, we define the population average
causal effect as
τ = E{Y (1) −Y (0)} = E{Y (1)} −E{Y (0)}.
Under the superpopulation framework, we can formulate the CRE as below.
Definition 9.3 (CRE under the superpopulation framework) We have
Z
{Y (1), Y (0), X}.
Under Definition 9.3, the average causal effect can be written as
τ
=
E{Y (1) | Z = 1} −E{Y (0) | Z = 0}
=
E(Y | Z = 1) −E(Y | Z = 0),
(9.1)
which equals the difference in expectations of the outcomes. The first line in
(9.1) is the key step that leverages the value of randomization. Since τ can
be expressed as a function of the distributions of the observables, it is non-
parametrically identifiable2. The formula (9.1) immediately suggests a moment
1Pearl and Bareinboim (2014) discussed the transportability problem from the perspec-
tive of causal diagrams.
2In causal inference, we say that a parameter is nonparametrically identifiable if it can
be determined by the distribution of the observed variables without imposing further para-
metric assumptions. See Definition 10.1 later for a more formal discussion.
