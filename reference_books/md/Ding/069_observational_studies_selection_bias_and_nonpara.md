# III Observational studies > Observational Studies, Selection Bias, and Nonparametric Identification of Causal Effects

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 165-165. Cite as [Ding/069_observational_studies_selection_bias_and_nonpara.md p.N].

<!-- p.165 -->
10
Observational Studies, Selection Bias, and
Nonparametric Identification of Causal
Effects
Cochran (1965) summarized two common characteristics of observational
studies:
1.
the objective is to elucidate cause-and-effect relationships;
2.
it is not feasible to use controlled experimentation.
The first characteristic is identical to that of randomized experiments dis-
cussed in Part II of this book, but the second differs fundamentally from
randomized experiments.
Dorn (1953) suggested that the planner of an observational study should
always ask the following question:
How would the study be conducted if it were possible to do it by controlled
experimentation?
It is always helpful to follow Dorn (1953)’s suggestion because the potential
outcomes framework has an intrinsic link to an experiment, either a real exper-
iment or a thought experiment. Part III of this book will discuss causal infer-
ence with observational studies. It will clarify the fundamental differences be-
tween observational studies and randomized experiments. Nevertheless, many
ideas of causal inference with observational studies are deeply connected to
those with randomized experiments.
10.1
Motivating Examples
Example 10.1 (job training program) LaLonde (1986) was interested in
the causal effect of a job training program on earnings. He compared the results
based on a randomized experiment to the results based on observational stud-
ies. We have used the experimental data before, which is the lalonde dataset
in the Matching package. We have also used an observational counterpart
cps1re74.csv in Chapter 1.2.1 and Problem 1.4. LaLonde (1986) found that
139
