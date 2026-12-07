# VI Causal Mechanisms with Post-Treatment Variables > Time-Varying Treatment and Confounding

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 413-413. Cite as [Ding/187_time_varying_treatment_and_confounding.md p.N].

<!-- p.413 -->
29
Time-Varying Treatment and Confounding
Studies with time-varying treatments are common in biomedical and social
sciences. James Robins championed the research in biostatistics. A classic ex-
ample is that HIV patients may take azidothymidine, an antiretroviral medi-
cation, on and off over time (Robins et al., 2000; Hern´an et al., 2000). Similar
problems also exist in other fields. In education, a classic example is that
students may receive different types of instructions over time (Hong and Rau-
denbush, 2008). In political science, a classic example is that candidates con-
tinuously recalibrate their campaign strategy based on time-varying polls and
opponent actions (Blackwell, 2013).
Causal inference with time-varying treatments is not a simple extension of
causal inference with a treatment at a single time point. The main challenge
is time-varying confounding. Even if we assume all time-varying confounders
are observed, we still face statistical challenges in adjusting for those con-
founders. On the one hand, we should stratify on these confounders to adjust
for confounding; on the other hand, stratifying on post-treatment variables
will cause bias. Due to these two conflicting goals, causal inference with time-
varying treatments and confounding requires more sophisticated statistical
methods. It is the main topic of this chapter.
To minimize the notational burden, I will use the setting with treatments at
two time points to convey the most important ideas. Extensions to treatments
at multiple time points can be conceptually straightforward although technical
complexities will arise in finite samples. I will discuss the complexities and
relegate general results to Problems 29.7–29.10.
29.1
Basic setup and sequential ignorability
Start with treatments at two time points. The temporal order (not the causal
diagram) of the variables with two time points is below:
X0 →Z1 →X1 →Z2 →Y
where
• X0 denotes the baseline pre-treatment covariates;
387
