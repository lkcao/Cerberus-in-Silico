# V Instrumental variables > An Experimental Perspective of the Instrumental Variable > Encouragement Design and Noncompliance

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 307-308. Cite as [Ding/133_encouragement_design_and_noncompliance.md p.N].

<!-- p.307 -->
21
An Experimental Perspective of the
Instrumental Variable
The instrumental variable method has been a powerful tool in econometrics.
It identifies causal effects in studies without unconfoundedness between the
treatment and the outcome. It relies on an additional variable, called the
instrumental variable (IV), that satisfies certain conditions. These conditions
may not be easy to digest when you learn them for the first time. In some sense,
the IV method is like magic. This chapter presents a not-so-magic perspective
based on the encouragement design. This again echos Dorn (1953)’s suggestion
that the planner of an observational study should always ask himself the
following question:1
How would the study be conducted if it were possible to do it by controlled
experimentation?
The experimental analog of the IV method is noncompliance in the encour-
agement design (Zelen, 1979; Powers and Swinton, 1984; Holland, 1986).
21.1
Encouragement Design and Noncompliance
Consider an experiment with units indexed by i = 1, . . . , n. Let Zi be the
treatment assigned, with 1 for the treatment and 0 for the control. Let Di be
the treatment received, with 1 for the treatment and 0 for the control. When
Zi ̸= Di for some unit i, the noncompliance problem arises. Noncompliance is
a very common problem, especially in encouragement designs involving human
beings as experimental units. In those cases, the experimenters cannot force
the units to take the treatment but rather only encourage them to do so. Let
Yi be the outcome of interest.
Consider complete randomization of Z and ignore covariates X for now.
We have the potential values for the treatment received {Di(1), Di(0)}
and the potential values for the outcome {Yi(1), Yi(0)}, all with respect to
the treatment assignment levels 1 and 0. Their observed values are Di =
ZiDi(1) + (1 −Zi)Di(0) and Yi = ZiYi(1) + (1 −Zi)Yi(0), respectively.
1This quote also appeared in Chapter 10 before.
281

<!-- p.308 -->
282
21 An Experimental Perspective of the Instrumental Variable
For notational simplicity, we assume {Zi, Di(1), Di(0), Yi(1), Yi(0)}n
i=1
IID
∼
{Z, D(1), D(0), Y (1), Y (0)} and sometimes drop the subscript i when it should
not cause confusions.
We start with the CRE.
Assumption 21.1 (randomization) Z
{D(1), D(0), Y (1), Y (0)}.
Randomization allows for the identification of the average causal effects
on D and Y :
τD = E{D(1) −D(0)} = E(D | Z = 1) −E(D | Z = 0)
and
τY = E{Y (1) −Y (0)} = E(Y | Z = 1) −E(Y | Z = 0).
We can use simple difference-in-means estimators ˆτD and ˆτY to estimate τD
and τY , respectively.
Reporting the estimate ˆτY with the associated standard error is called
the intention-to-treat (ITT) analysis. It estimates the effect of the treatment
assignment on the outcome, and the CRE in Assumption 21.1 justifies this
analysis. However, it may not answer the scientific question, that is, the causal
effect of the treatment received on the outcome.
21.2
Latent Compliance Status and Effects
21.2.1
Nonparametric identification
Following Imbens and Angrist (1994) and Angrist et al. (1996), we stratify
the population based on the joint potential values of Ui = {Di(1), Di(0)}.
Because D is binary, we have four possible combinations:
Ui =







a,
if Di(1) = 1 and Di(0) = 1;
c,
if Di(1) = 1 and Di(0) = 0;
d,
if Di(1) = 0 and Di(0) = 1;
n,
if Di(1) = 0 and Di(0) = 0,
where “a” is for “always taker,” “c” is for “complier,” “d” is for “defier,”
and “n” is for “never taker.” Because we cannot observe Di(1) and Di(0)
simultaneously, Ui is a latent variable for the compliance behavior of unit i.
Based on U, we can use the law of total probability to decompose the
average causal effect on Y into four terms:
τY
=
E{Y (1) −Y (0) | U = a}pr(U = a)
+E{Y (1) −Y (0) | U = c}pr(U = c)
+E{Y (1) −Y (0) | U = d}pr(U = d)
+E{Y (1) −Y (0) | U = n}pr(U = n).
(21.1)
