# VI Causal Mechanisms with Post-Treatment Variables > Time-Varying Treatment and Confounding > Basic setup and sequential ignorability

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 413-415. Cite as [Ding/188_basic_setup_and_sequential_ignorability.md p.N].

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

<!-- p.414 -->
388
29 Time-Varying Treatment and Confounding
Z1
/
&
$
X1
'
/ Z2
/ Y
FIGURE 29.1: Assumption 29.1 holds without unmeasured confounding U
between X1 and Y . The causal diagram conditions on the pre-treatment co-
variates X0.
• Z1 denotes the treatment at time point 1;
• X1 denotes the time-varying covariates between the treatments at time
points 1 and 2;
• Z2 denotes the treatment at time point 2;
• Y denotes the outcome.
With binary treatments (Z1, Z2), each unit has four potential outcomes
Y (z1, z2) for z1, z2 = 0, 1.
The observed outcome equals
Y = Y (Z1, Z2) =
X
z1=0,1
X
z2=0,1
1(Z1 = z1)1(Z2 = z2)Y (z1, z2).
I will focus on the canonical setting with sequential ignorability, that is, the
treatments are sequentially randomized given the observed history.
Assumption 29.1 (sequential ignorability) (1) Z1 is randomized given
X0:
Z1
Y (z1, z2) | X0 for z1, z2 = 0, 1.
(2) Z2 is randomized given (Z1, X1, X0):
Z2
Y (z1, z2) | (Z1, X1, X0) for z1, z2 = 0, 1.
Figure 29.1 is a simple causal diagram corresponding to Assumption 29.1,
which does not contain any unmeasured confounding.
Figure 29.2 is a more complex causal diagram corresponding to Assump-
tion 29.1. Sequential ignorability rules out only the confounding between the
treatment (Z1, Z2) and the outcome Y , but allows for unmeasured confound-
ing between the time-varying covariate X1 and the outcome Y . The possible
existence of U causes many subtle issues even under sequential ignorability.

<!-- p.415 -->
29.2 g-formula and outcome modeling
389
Z1
/
&
$
X1
'
/ Z2
/ Y
U
a
>
FIGURE 29.2: Assumption 29.1 holds with unmeasured confounding between
X1 and Y . The causal diagram conditions on the pre-treatment covariates X0.
29.2
g-formula and outcome modeling
Recall the outcome-based identification formula with a treatment at a single
time point:
E{Y (z)} = E{E(Y | Z = z, X)}.
With discrete X, it reduces to
E{Y (z)} =
X
x
E(Y | Z = z, X = x)pr(X = x);
with continuous X, it reduces to
E{Y (z)} =
Z
E(Y | Z = z, X = x)f(x)dx.
The following result extends it to the setting with treatments at two time
points.
Theorem 29.1 Under Assumption 29.1,
E{Y (z1, z2)} = E
h
E{E(Y | z2, z1, X1, X0) | z1, X0}
i
.
(29.1)
In Theorem 29.1, I simplify the notation ‘Z2 = z2” to “z2”. To void com-
plex formulas in this chapter, I will use the lowercase letter to represent the
event that the random variable takes the corresponding value. With discrete
X0 and X1, the identification formula (29.1) reduces to
E{Y (z1, z2)} =
X
x0
X
x1
E(Y | z2, z1, x1, x0)pr(x1 | z1, x0)pr(x0);
(29.2)
with continuous X0 and X1, the identification formula (29.1) reduces to
E{Y (z1, z2)} =
Z Z
E(Y | z2, z1, x1, x0)f(x1 | z1, x0)f(x0)dx1dx0.
(29.3)
