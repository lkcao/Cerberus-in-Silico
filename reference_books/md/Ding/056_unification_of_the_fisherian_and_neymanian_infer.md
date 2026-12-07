# II Randomized experiments > Unification of the Fisherian and Neymanian Inferences in Randomized Experiments

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 145-145. Cite as [Ding/056_unification_of_the_fisherian_and_neymanian_infer.md p.N].

<!-- p.145 -->
8
Unification of the Fisherian and Neymanian
Inferences in Randomized Experiments
Chapters 3–7 cover both the Fisherian and Neymanian inferences for different
types of experiments. The Fisherian perspective focuses on the finite-sample
exact p-values for testing the strong null hypothesis of no causal effects for
any units whatsoever, whereas the Neymanian perspective focuses on unbiased
estimation with a conservative large-sample confidence interval for the average
causal effect. Both of them are justified by the physical randomization which
is ensured by the design of the experiments. Because of this, they are both
called randomization-based inference or design-based inference. Because they
concern a finite population of units in the experiments, they are also called
finite-population inference. They are related but also have distinct features.
In 1935, Neyman presented his seminal paper on randomization-based in-
ference to the Royal Statistical Society. His paper (Neyman, 1935) was at-
tacked by Fisher in the discussion session. Sabbaghi and Rubin (2014) re-
viewed this famous Neyman–Fisher controversy and presented some new re-
sults for this old problem. Instead of going to the philosophical issues, this
chapter tries to provide a unified discussion.
8.1
Testing strong and weak null hypotheses in the CRE
Let us revisit the treatment-control CRE. The Fisherian perspective focuses
on testing the strong null hypothesis
H0f : Yi(1) = Yi(0) for all units i = 1, . . . , n.
The FRT delivers a finite-sample exact pfrt defined in (3.2).
By duality of the confidence interval and hypothesis testing, the Neyma-
nian perspective gives a test for the weak null hypothesis
H0n : τ = 0 ⇐⇒H0n : ¯Y (1) = ¯Y (0)
based on
t =
ˆτ
p
ˆV
.
119
