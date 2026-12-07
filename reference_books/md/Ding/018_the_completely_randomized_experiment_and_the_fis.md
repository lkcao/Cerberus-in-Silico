# II Randomized experiments > The Completely Randomized Experiment and the Fisher Randomization Test

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 51-51. Cite as [Ding/018_the_completely_randomized_experiment_and_the_fis.md p.N].

<!-- p.51 -->
3
The Completely Randomized Experiment
and the Fisher Randomization Test
The potential outcomes framework has intrinsic connections with randomized
experiments. Understanding causal inference in various randomized experi-
ments is fundamental and helpful for understanding causal inference in more
complicated non-experimental studies.
Part II of this book focuses on randomized experiments. This chapter
focuses on the simplest experiment, the completely randomized experiment
(CRE).
3.1
CRE
Consider an experiment with n units, with n1 receiving the treatment and n0
receiving the control. We can define the CRE based on its treatment assign-
ment mechanism1.
Definition 3.1 (CRE) Fix n1 and n0 with n = n1 + n0. A CRE has the
treatment assignment mechanism:
pr(Z = z) = 1
. n
n1

,
where z = (z1, . . . , zn) satisfies Pn
i=1 zi = n1 and Pn
i=1(1 −zi) = n0.
In Definition 3.1, we assume that the potential outcome vector under treat-
ment Y (1) = (Y1(1), . . . , Yn(1)) and the potential outcome vector under con-
trol Y (0) = (Y1(0), . . . , Yn(0)) are both fixed. Even if we view them as random,
we can condition on them and the treatment assignment mechanism becomes
pr{Z = z | Y (1), Y (0)} = 1
. n
n1

1Readers may think that a CRE has Zi’s as independent and identically distributed
(IID) Bernoulli random variables with probability π, in which n1 is a Binomial(n, π) random
variable. This is called the Bernoulli randomized experiment (BRE), which reduces to the
CRE if we condition on (n1, n0). I will give more details for the BRE in Problem 4.7 in
Chapter 4.
25
