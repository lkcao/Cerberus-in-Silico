# VI Causal Mechanisms with Post-Treatment Variables > Principal Stratification > Other methods

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 386-387. Cite as [Ding/173_other_methods.md p.N].

<!-- p.386 -->
360
26 Principal Stratification
> table(Z, M)
M
Z
0
1
0 299
0
1 228 372
> psw.boot(Z, M, Y, X)
tau10
tau00
est
0.1694979
-0.09904909
se
0.1042405
0.15612983
The point estimator ˆτ(1, 0) does not differ much from the one based on the
IV analysis. The point estimator ˆτ(0, 0) is close to zero with a large standard
error. In this example, exclusion restriction seems a reasonable assumption.
26.5.3
Extensions
Follmann (2000), Hill et al. (2002), Jo and Stuart (2009), Jo et al. (2011)
and Stuart and Jo (2015) started the literature of using the principal score to
identify causal effects within principal strata. Ding and Lu (2017) provided a
theoretical foundation for this strategy. They proved Theorem 26.2 as well as
a more general version under monotonicity; see Problem 26.2.
26.6
Other methods
To estimate principal stratification average causal effects without the exclu-
sion restriction assumption, Zhang et al. (2009) proposed to use the Normal
mixture models. However, the inference based on the Normal mixture models
can be quite fragile. A strategy is to use additional information to improve
the inference under some restrictions (Ding et al., 2011; Mealli and Pacini,
2013; Mattei et al., 2013; Jiang et al., 2016).
Conceptually, the principal stratification framework works for general M.
A multi-valued M generates many latent principal strata, and a continuous
M generates infinitely many latent principal strata. In those cases, identifying
the probability of the principal strata is non-trivial in the first place let alone
identifying the principal stratification average causal effects. Jiang and Ding
(2021) reviewed some useful strategies.

<!-- p.387 -->
26.7 Homework problems
361
26.7
Homework problems
26.1
Complete the proof of Theorem 26.2
Prove the result for τ(0, 0) in Theorem 26.2.
26.2
Principal score method under monotonicity
This problem extends Theorem 26.2, with Assumption 26.3 replaced by As-
sumption 26.2 and Assumption 26.4 replaced by Assumption 26.5 below.
Assumption 26.5 (principal ignorability) We have
E{Y (1) | M(1) = 1, M(0) = 0, X} = E{Y (1) | M(1) = 1, M(0) = 1, X}
and
E{Y (0) | M(1) = 1, M(0) = 0, X} = E{Y (0) | M(1) = 0, M(0) = 0, X}.
Theorem 26.3 Under Assumptions 26.1, 26.2 and 26.5,
1.the conditional and marginal principal scores can be identified
by
π(0,0)(X)
=
pr(M = 0 | Z = 1, X),
π(1,1)(X)
=
pr(M = 1 | Z = 0, X),
π(1,0)(X)
=
pr(M = 1 | Z = 1, X) −pr(M = 1 | Z = 0, X).
and
π(0,0)
=
pr(M = 0 | Z = 1),
π(1,1)
=
pr(M = 1 | Z = 0),
π(1,0)
=
pr(M = 1 | Z = 1) −pr(M = 1 | Z = 0)
respectively;
2.the principal stratification average causal effects can be identified
by
τ(1, 0)
=
E

w1,(1,0)(X)Y | Z = 1, M = 1
	
−E

w0,(1,0)(X)Y | Z = 0, M = 0
	
,
τ(0, 0)
=
E(Y | Z = 1, M = 0) −E

w0,(0,0)(X)Y | Z = 0, M = 0
	
,
τ(1, 1)
=
E

w1,(1,1)(X)Y | Z = 1, M = 1
	
−E(Y | Z = 0, M = 1)
