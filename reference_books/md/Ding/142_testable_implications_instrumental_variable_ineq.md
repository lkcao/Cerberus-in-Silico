# V Instrumental variables > Disentangle Mixture Distributions and Instrumental Variable Inequalities > Testable implications: Instrumental Variable Inequalities

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 330-330. Cite as [Ding/142_testable_implications_instrumental_variable_ineq.md p.N].

<!-- p.330 -->
30422 Disentangle Mixture Distributions and Instrumental Variable Inequalities
22.2
Testable implications: Instrumental Variable In-
equalities
Is there any additional value of the detour to derive the formula of τc through
Theorem 22.1? The answer is yes. For binary outcome, the following inequal-
ities must be true:
0 ≤µ1c ≤1,
0 ≤µ0c ≤1,
which implies four inequalities
E(DY | Z = 1) −E(DY | Z = 0)
≥
0,
E(DY | Z = 1) −E(DY | Z = 0)
≤
E(D | Z = 1) −E(D | Z = 0),
E{(1 −D)Y | Z = 0} −E{(1 −D)Y | Z = 1}
≥
0,
E{(1 −D)Y | Z = 0} −E{(1 −D)Y | Z = 1}
≤
E(D | Z = 1) −E(D | Z = 0).
Rearranging terms, we obtain the following unified inequalities.
Theorem 22.2 (Instrumental Variable Inequalities) With a binary out-
come Y , Assumptions 21.1–21.3 imply
E(Q | Z = 1) −E(Q | Z = 0) ≥0,
(22.1)
where Q = DY, D(1 −Y ), (D −1)Y and D + Y −DY .
Under the IV assumptions 21.1–21.3, the difference in means for Q =
DY, D(1 −Y ), (D −1)Y and D + Y −DY must all be non-negative. Impor-
tantly, these implications only involve the distribution of the observed vari-
ables. Rejection of the IV inequalities leads to rejection of the IV assumptions.
Balke and Pearl (1997) derived more general IV inequalities with and with-
out assuming monotonicity. The proving strategy above is due to Jiang and
Ding (2020) for a slightly more complex setting. Theorem 22.2 states the
testable implications only for a binary outcome. Problem 22.4 gives an equiv-
alent form, and Problem 22.5 gives the result for a general outcome.
22.3
Examples
For a binary outcome, we can estimate all the parameters by the method of
moments below.
IVbinary = function(n111 , n110 , n101 , n100 ,
n011 , n010 , n001 , n000 ){
