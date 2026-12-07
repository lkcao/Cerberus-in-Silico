# I Introduction > Potential Outcomes > Experimentalists' view of causal inference

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 41-42. Cite as [Ding/013_experimentalists_view_of_causal_inference.md p.N].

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

<!-- p.42 -->
16
2 Potential Outcomes
can imagine different versions of BMI reduction: healthier diet, more physical
exercise, bariatric surgery, etc. These different versions of the intervention
can have quite different effects on the outcome. In this book, we will view the
intervention in Example 2.5 as ill-defined without further clarifications.
Another ill-defined intervention is race. Racial discrimination is an impor-
tant issue in the labor market, but it is not easy to imagine an experiment to
change the race of any experimental unit. Bertrand and Mullainathan (2004)
give an interesting experiment that partially answers the question.
Example 2.6 Recall Example 1.1. Bertrand and Mullainathan (2004) ran-
domly change the names on the resumes, and compare the callback rates of
resumes with African-American- or White-sounding names. For each resume,
the intervention is the binary indicator of a Black-sounding or White-sounding
name, and the outcome is the binary indicator of callback. I analyzed the fol-
lowing two-by-two table in Section 1.2.2:
callback
no callback
Black
157
2278
White
235
2200
From the above, we can compare the probabilities of being called back among
Black-sounding and White-sounding names:
157
2278 + 157 −
235
2200 + 235 = 6.45% −9.65% = −3.20% < 0
with p-value from the Fisher exact test being much smaller than 0.001.
In Bertrand and Mullainathan (2004)’s experiment, the treatment is the
perceived race which can be manipulated by experimenters. They design an
experiment to answer a well-defined causal question. However, critics may
raise the concern that the causal effect of the perceived race may differ from
the causal effect of the actual race.
2.2
Formal notation of potential outcomes
Consider a study with n experimental units indexed by i = 1, . . . , n. As a
starting point, we focus on a treatment with two levels: 1 for the treatment
and 0 for the control. For each unit i, the outcome of interest Y has two
versions:
Yi(1) and Yi(0),
which are potential outcomes under the hypothetical interventions 1 and 0.
Neyman (1923) first used this notation. It seems intuitive but has some hidden
assumptions. Rubin (1980) made the following clarifications on the hidden
assumptions.
