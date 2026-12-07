# I Introduction > Potential Outcomes

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 41-41. Cite as [Ding/012_potential_outcomes.md p.N].

<!-- p.41 -->
2
Potential Outcomes
2.1
Experimentalists’ view of causal inference
Rubin (1975) and Holland (1986) made up the aphorism:
“no causation without manipulation.”
Not everybody agrees with this point of view. However, it is quite helpful to
clarify ambiguity in thinking about causal relationships. This book follows
this view and defines causal effects using the potential outcomes framework
(Neyman, 1923; Rubin, 1974). In this framework, an experiment, or at least
a thought experiment, has a treatment, and we are interested in its effect on
an outcome or multiple outcomes. Sometimes, the treatment is also called an
intervention or a manipulation.
Example 2.1 If we are interested in the effect of taking aspirin or not on the
relief of headaches, the intervention is taking aspirin or not.
Example 2.2 If we are interested in the effect of participating in a job train-
ing program or not on employment and wage, the intervention is participating
in the job training program or not.
Example 2.3 If we are interested in the effect of studying in a small class-
room or a large classroom on standardized test scores, the intervention is
studying in a small classroom or not.
Example 2.4 Gerber et al. (2008) were interested in the effect of different
get-out-to-vote messages on the voting behavior. The intervention is the dif-
ferent get-out-to-vote messages.
Example 2.5 Pearl (2018) claimed that we could infer the effect of obesity on
life span. A popular measure of obesity is the body mass index (BMI), defined
as the body mass divided by the square of the body height in units of kg/m2.
So the intervention can be different levels of BMI.
However, there are different levels of ambiguity in the interventions above.
The meanings of interventions in Examples 2.1–2.4 are relatively clear, but the
meaning of intervention on BMI in Example 2.5 is less clear. In particular, we
15
