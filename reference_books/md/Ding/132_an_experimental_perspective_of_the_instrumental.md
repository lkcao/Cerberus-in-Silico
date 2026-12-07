# V Instrumental variables > An Experimental Perspective of the Instrumental Variable

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 307-307. Cite as [Ding/132_an_experimental_perspective_of_the_instrumental.md p.N].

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
