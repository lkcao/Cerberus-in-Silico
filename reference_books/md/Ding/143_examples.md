# V Instrumental variables > Disentangle Mixture Distributions and Instrumental Variable Inequalities > Examples

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 330-334. Cite as [Ding/143_examples.md p.N].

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

<!-- p.331 -->
22.3 Examples
305
n_tr = n111 + n110 + n101 + n100
n_co = n011 + n010 + n001 + n000
n
= n_tr + n_co
## proportions of the latent
strata
pi_n = (n101 + n100)/n_tr
pi_a = (n011 + n010)/n_co
pi_c = 1 - pi_n - pi_a
## four
observed
means of the
outcomes (Z=z,D=d)
mean_y_11 = n111/(n111 + n110)
mean_y_10 = n101/(n101 + n100)
mean_y_01 = n011/(n011 + n010)
mean_y_00 = n001/(n001 + n000)
## means of the
outcomes of two strata
mu_n1 = mean_y_10
mu_a0 = mean_y_01
## ER implies
the
following
two means
mu_n0 = mu_n1
mu_a1 = mu_a0
## stratum (Z=1,D=1) is a mixture of c and a
mu_c1 = ((pi_c + pi_a)*mean_y_11 - pi_a*mu_a1)/pi_c
## stratum (Z=0,D=0) is a mixture of c and n
mu_c0 = ((pi_c + pi_n)*mean_y_00 - pi_n*mu_n0)/pi_c
## identifiable
quantities
from the
observed
data
list(pi_c = pi_c,
pi_n = pi_n,
pi_a = pi_a,
mu_c1= mu_c1 ,
mu_c0= mu_c0 ,
mu_n1= mu_n1 ,
mu_n0= mu_n0 ,
mu_a1= mu_a1 ,
mu_a0= mu_a0 ,
tau_c= mu_c1 - mu_c0)
}
We then re-visit two canonical examples with binary data.
Example 22.1 Investigators et al. (2014) assess the effectiveness of the
emergency endovascular versus the open surgical repair strategies for patients
with a clinical diagnosis of ruptured aortic aneurism. Patients are randomized
to either the emergency endovascular or the open repair strategy. The primary
outcome is the survival status after 30 days. Let Z be the treatment assigned,
with Z = 1 for the endovascular strategy and Z = 0 for the open repair. Let
D be the treatment received. Let Y be the survival status, with Y = 1 for dead,

<!-- p.332 -->
30622 Disentangle Mixture Distributions and Instrumental Variable Inequalities
and Y = 0 for alive. Table 22.2a summarizes the observed data. Using the
IVbinary function above, we can obtain the following estimates:
> investigators_analysis = IVbinary(n111 = 107,
+
n110 = 42,
+
n101 = 68,
+
n100 = 42,
+
n011 = 24,
+
n010 = 8,
+
n001 = 131,
+
n000 = 79)
>
> investigators_analysis
$pi_c
[1]
0.4430582
$pi_n
[1]
0.4247104
$pi_a
[1]
0.1322314
$mu_c1
[1]
0.7086064
$mu_c0
[1]
0.6292042
$mu_n1
[1]
0.6181818
$mu_n0
[1]
0.6181818
$mu_a1
[1] 0.75
$mu_a0
[1] 0.75
$tau_c
[1]
0.07940223
There is no evidence of violating the IV assumptions.
Example 22.2 In Hirano et al. (2000), physicians are randomly selected to
receive a letter encouraging them to inoculate patients at risk for flu. The
treatment is the actual flu shot, and the outcome is an indicator of flu-related
hospital visits. However, some patients do not comply with their assignments.
Let Zi be the indicator of encouragement to receive the flu shot, with Z = 1 if

<!-- p.333 -->
22.4 Examples
307
the physician receives the encouragement letter, and Z = 0 otherwise. Let D
be the treatment received. Let Y be the outcome, with Y = 0 if for a flu-related
hospitalization during the winter, and Y = 1 otherwise. See Problem 21.7 for
more details of the data. Table 22.2b summarizes the observed data. Using the
IVbinary function above, we can obtain the following estimates:
> flu_analysis = IVbinary(n111 = 31,
+
n110 = 422,
+
n101 = 84,
+
n100 = 935,
+
n011 = 30,
+
n010 = 233,
+
n001 = 99,
+
n000 = 1027)
> flu_analysis
$pi_c
[1]
0.1183997
$pi_n
[1]
0.6922554
$pi_a
[1]
0.1893449
$mu_c1
[1]
-0.004548064
$mu_c0
[1]
0.1200094
$mu_n1
[1]
0.08243376
$mu_n0
[1]
0.08243376
$mu_a1
[1]
0.1140684
$mu_a0
[1]
0.1140684
$tau_c
[1]
-0.1245575
Since ˆµ1c < 0, there is evidence of violating the IV assumptions.

<!-- p.334 -->
30822 Disentangle Mixture Distributions and Instrumental Variable Inequalities
TABLE 22.2: Binary data and IV inequalities
(a) Investigators et al. (2014)’s study
Z = 1
Z = 0
D = 1
D = 0
D = 1
D = 0
Y = 1
107
68
24
131
Y = 0
42
42
8
79
(b) Hirano et al. (2000)’s study
Z = 1
Z = 0
D = 1
D = 0
D = 1
D = 0
Y = 1
31
85
30
99
Y = 0
424
944
237
1041
22.4
Homework problems
22.1
More detailed data analysis
Examples 22.1 and 22.2 ignored the uncertainty in the estimates. Calculate
the confidence intervals for the true parameters.
22.2
Risk ratio for compliers
With a binary outcome, we can define the risk ratio for compliers as
rrc = pr{Y (1) = 1 | U = c}
pr{Y (0) = 1 | U = c}.
Show that under Assumptions 21.1–21.3, we can identify it by
rrc =
E(DY | Z = 1) −E(DY | Z = 0)
E{(D −1)Y | Z = 1} −E{(D −1)Y | Z = 0}.
Remark: Using Theorem 22.1, we can identify any comparisons between
E{Y (1) | U = c} and E{Y (0) | U = c}.
22.3
Disentangle the mixtures: distributional results
This problem extends Theorem 22.1. Define
fzu(y) = pr{Y (z) = y | U = u},
(z = 0, 1; u = a, n, c)
as the density of Y (z) for latent stratum U = u, and define
gzd(y) = pr(Y = y | Z = z, D = d)
