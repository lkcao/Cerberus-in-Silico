# V Instrumental variables > An Experimental Perspective of the Instrumental Variable > Interpreting the CACE

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 320-322. Cite as [Ding/138_interpreting_the_cace.md p.N].

<!-- p.320 -->
294
21 An Experimental Perspective of the Instrumental Variable
Figure 21.3 plots the p-values for a sequence of tests.
−0.2
−0.1
0.0
0.1
0.2
0.3
0.4
0.0
0.2
0.4
0.6
0.8
1.0
without covariates
τc
p−value
−0.2
−0.1
0.0
0.1
0.2
0.3
0.4
0.0
0.2
0.4
0.6
0.8
1.0
with covariates
τc
p−value
FIGURE 21.3: Confidence interval of τc by inverting tests: upper panel without
covariate adjustment, and lower panel with covariate adjustment
21.6
Interpreting the CACE
The notation for potential outcomes {D(1), D(0), Y (1), Y (0)} is with respect
to the hypothetical intervention of the treatment assigned Z. So τc is the
average causal effect of the treatment assigned on the outcome for compliers.
Fortunately, D = Z for compliers, so we can also interpret τc as the average

<!-- p.321 -->
21.6 Interpreting the CACE
295
causal effect of the treatment received on the outcome for compliers. This
partially answers the scientific question.
Some papers use different notation. For instance, Angrist et al. (1996) use
Yi(z, d) for the potential outcome of unit i under a two-by-two factorial ex-
periment6 with the treatment assigned z and treatment received d. Angrist
(2022, Section 3.1) comments on the intellectual history of this choice of no-
tation. With the notation, the exclusion restriction assumption then has the
following form.
Assumption 21.4 (exclusion restriction) Yi(z, d) = Yi(d) for all i, that
is, the potential outcome is only a function of d.
Based on the causal diagram below, Assumption 21.4 rules out the direct
arrow from Z to Y . In such a case, Z is an IV for D.
U
~

Z
/ D
/ Y
Under Assumption 21.4, the augmented notation Yi(z, d) reduces to Yi(d),
which justifies the name of “exclusion restriction.” Therefore, Yi(1, d) =
Yi(0, d) for d = 0, 1, which, coupled with Assumption 21.2, implies that
Yi(z = 1) −Yi(z = 0)
=
Yi(1, Di(1)) −Yi(0, Di(0))
=



0,
if Ui = a,
0,
if Ui = n,
Yi(d = 1) −Yi(d = 0),
if Ui = c.
In the above, I emphasize the potential outcomes are with respect to z, d,
or both, to avoid confusion. The previous decomposition of τY holds and we
have the following result from Imbens and Angrist (1994) and Angrist et al.
(1996).
Recall the average causal effect on D, τD = E{D(1) −D(0)}, define the
average causal effect on Y as τY = E{Y (D(1)) −Y (D(0))}, and define the
complier average causal effect as
τc = E{Y (d = 1) −Y (d = 0) | U = c}.
Theorem 21.2 Under Assumptions 21.2–21.4, we have
Y (D(1)) −Y (D(0)) = {D(1) −D(0)} × {Y (d = 1) −Y (d = 0)}
and τc = τY /τD.
6The name “factorial experiment” is from the experimental design literature (Dasgupta
et al., 2015). The experimenter randomizes multiple factors to each unit. The treatment in
the factorial experiment has multiple levels.

<!-- p.322 -->
296
21 An Experimental Perspective of the Instrumental Variable
The proof is almost identical to the proof of Theorem 21.1 with modifica-
tions of the notation. I leave it as Problem 21.3. From the notation Yi(d), it is
more convenient to interpret τc as the average causal effect of the treatment
received on the outcome for compliers.
21.7
Homework problems
21.1
Variance of the Wald estimator
Show that var(ˆτc) = ∞.
21.2
Asymptotic variance of the Wald estimator and its estimation
Consider the large-sample regime with n →∞. First show that √n(ˆτc −τc) →
N(0, V ) in distribution and find V . Then show that ˆV ˆ
A/V →1 in probability.
21.3
Proof of the main theorem of Imbens and Angrist (1994) and Angrist
et al. (1996)
Prove Theorem 21.2.
21.4
More on the FAR confidence set
The confidence set in Example 21.1 can be a close interval, two disconnected
intervals, an empty set, or the whole real line. Find the precise condition for
each case.
21.5
More simulation for the FAR confidence set
Figure 21.2 shows the FAR confidence sets without using covariates. Conduct
parallel simulation for the FAR confidence sets adjusting for covariates in
CRE.
21.6
Binary IV and ordinal treatment received
Angrist and Imbens (1995) discussed a more general setting with a binary
IV Z, an ordinal treatment received D ∈{0, 1, . . . , J}, and an outcome Y .
The ordinal treatment received has potential outcomes D(1) and D(0) with
respect to the binary IV, and the outcome has potential outcomes Y (z, d) with
respect to both the binary IV and the ordinal treatment received. Extend the
discussion in Section 21.6 and the corresponding IV assumptions as below.
Assumption 21.5 We have (1) randomization that Z
{D(z), Y (z, d) : z =
0, 1; d = 0, 1, . . . , J}; (2) monotonicity that D(1) ≥D(0); and (3) exclusion
restriction that Y (z, d) = Y (d) for all z = 0, 1 and d = 0, 1, . . . , J.
