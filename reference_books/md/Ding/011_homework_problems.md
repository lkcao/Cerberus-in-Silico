# I Introduction > Correlation, Association, and the Yule–Simpson Paradox > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 39-41. Cite as [Ding/011_homework_problems.md p.N].

<!-- p.39 -->
1.5 Homework Problems
13
+
+
return(list(p.diff = p1 - p2 ,
+
pv = testp$p.value ))
+ }
With this function, we find a large, significant difference between the admission
rates of male and female students:
> risk.difference(UCBAdmissions .sum)
$p.diff
[1]
0.1416454
$pv
[1]
1.055797e-21
Stratifying on the departments, we find smaller and insignificant differences
between the admission rates of male and female students. In department A,
the difference is significant but negative.
> P.diff = rep(0, 6)
> PV
= rep(0, 6)
> for(dd in 1:6)
+ {
+
department = risk.difference( UCBAdmissions [, , dd])
+
P.diff[dd] = department$p.diff
+
PV[dd]
= department$pv
+ }
>
> round(P.diff , 2)
[1]
-0.20
-0.05
0.03
-0.02
0.04
-0.01
> round(PV , 2)
[1] 0.00 0.77 0.43 0.64 0.37 0.64
1.5
Homework Problems
1.1
Independence in two-by-two tables
Prove (1) and (2) in Proposition 1.1.
1.2
More examples of the Yule–Simpson Paradox
Give a numeric example of a two-by-two-by-two table in which the Yule–
Simpson Paradox arises.
Find a real-life example in which the Yule–Simpson Paradox arises.

<!-- p.40 -->
14
1 Correlation, Association, and the Yule–Simpson Paradox
1.3
Correlation and partial correlation
Consider a three-dimensional Normal random vector:


X
Y
Z

∼N




0
0
0

,


1
ρXY
ρXZ
ρXY
1
ρY Z
ρXZ
ρY Z
1



.
The correlation coefficient between Y and Z is ρY Z. There are many equivalent
definitions of the partial correlation coefficient. For a multivariate Normal
vector, let ρY Z|X denote the partial correlation coefficient between Y and Z
given X, which is defined as their correlation coefficient in the conditional
distribution (Y, Z) | X. Show that
ρY Z|X =
ρY Z −ρY XρZX
p
1 −ρ2
Y X
p
1 −ρ2
ZX
.
Give a numerical example with ρY Z > 0 and ρY Z|X < 0.
Remark: This is the Yule–Simpson Paradox for a Normal random vector.
You can use the results in Chapter A.1.2 to prove the formula for the partial
correlation coefficient.
1.4
Specification searches
Section 1.2.1 re-analyzes the data used by Hainmueller (2012). We used the
outcome named re78 and the treatment named treat in the analysis. More-
over, the data also contain 10 covariates and therefore 210 = 1024 possible
subsets of covariates in the linear regression. Run 1024 linear regressions with
all possible subsets of covariates, and report the regression coefficients of the
treatment. How many coefficients of the treatment are positively significant,
how many are negatively significant, and how many are not significant? You
can also report other interesting findings from these regressions.
1.5
More on racial discrimination
Section 1.2.2 re-analyzes the data collected by Bertrand and Mullainathan
(2004). Conduct analyses separately for males and females. What do you find
from these subgroup analyses?
1.6
Recommended reading
Bickel et al. (1975) is the original paper for the paradox reported in Section
1.4. Pearl and Mackenzie (2018) recently revisited the study from the causal
inference perspective.

<!-- p.41 -->
2
Potential Outcomes
2.1
Experimentalists’ view of causal inference
Rubin (1975) and Holland (1986) made up the aphorism:
“no causation without manipulation.”
Not everybody agrees with this point of view. However, it is quite helpful to
clarify ambiguity in thinking about causal relationships. This book follows
this view and defines causal effects using the potential outcomes framework
(Neyman, 1923; Rubin, 1974). In this framework, an experiment, or at least
a thought experiment, has a treatment, and we are interested in its effect on
an outcome or multiple outcomes. Sometimes, the treatment is also called an
intervention or a manipulation.
Example 2.1 If we are interested in the effect of taking aspirin or not on the
relief of headaches, the intervention is taking aspirin or not.
Example 2.2 If we are interested in the effect of participating in a job train-
ing program or not on employment and wage, the intervention is participating
in the job training program or not.
Example 2.3 If we are interested in the effect of studying in a small class-
room or a large classroom on standardized test scores, the intervention is
studying in a small classroom or not.
Example 2.4 Gerber et al. (2008) were interested in the effect of different
get-out-to-vote messages on the voting behavior. The intervention is the dif-
ferent get-out-to-vote messages.
Example 2.5 Pearl (2018) claimed that we could infer the effect of obesity on
life span. A popular measure of obesity is the body mass index (BMI), defined
as the body mass divided by the square of the body height in units of kg/m2.
So the intervention can be different levels of BMI.
However, there are different levels of ambiguity in the interventions above.
The meanings of interventions in Examples 2.1–2.4 are relatively clear, but the
meaning of intervention on BMI in Example 2.5 is less clear. In particular, we
15
