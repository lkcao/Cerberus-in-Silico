# III Observational studies > The Central Role of the Propensity Score in Observational Studies for Causal Effects > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 190-195. Cite as [Ding/079_homework_problems.md p.N].

<!-- p.190 -->
164
11 Propensity Score
11.3.2
Covariate balance check
The proof of Theorem 11.3 is simple. But Theorem 11.3 has useful implications
for the statistical analysis. Before getting access to the outcome data, we can
check whether the propensity score model is specified well enough to ensure
the covariate balance in the data. Rubin (2007) viewed this as the design stage
of the observational study, and Rubin (2008) argued that this can result in
more objective causal inference because the design stage does not involve the
values of the outcomes.1
In the propensity score stratification, we have the discretized estimated
propensity score ˆe′(X) and approximately
Z
X | ˆe′(X) = ek
(k = 1, . . . , K).
Therefore, we can check whether the covariate distributions are the same
across the treatment and control groups within each stratum of the discretized
estimated propensity score.
In propensity score weighting, we can view h(X) as a pseudo outcome and
estimate the average causal effect on h(X). Because the true average causal
effect on h(X) is 0, the estimate should not be significantly different from 0.
A canonical choice of h(X) is X.
Let us revisit Example 10.3 again. Based on propensity score stratifica-
tion with K = 5, all the covariates are well-balanced across the treatment
and control groups. Similar results hold for the Hajek estimator. The only
exception is Food_Stamp, the 7th covariate in Figure 11.2. Figure 11.2 shows
the balance-checking results.
11.4
Homework Problems
11.1
Another version of Theorem 11.1
Prove that
Z
{Y (1), Y (0), X} | e(X, Y (1), Y (0)).
(11.4)
Remark: This result holds without assuming strong ignorability. It implies
that
Z
{Y (1), Y (0)} | {X, e(X, Y (1), Y (0)}.
Rosenbaum (2020) and Rosenbaum and Rubin (2023) pointed out the result
in (11.4) and called e(X, Y (1), Y (0)) the principal unobserved covariate.
1While this is a useful recommendation in practice, it is not entirely clear how to quantify
the objectiveness.

<!-- p.191 -->
11.4 Homework Problems
165
−0.15
−0.10
−0.05
0.00
0.05
0.10
1
2
3
4
5
6
7
8
9
10
11
balance check based on stratification with K=5
−0.10
−0.05
0.00
0.05
1
2
3
4
5
6
7
8
9
10
11
balance check based on weighting
FIGURE 11.2: Balance check: point estimates and 95% confidence intervals
of the average causal effect on covariates

<!-- p.192 -->
166
11 Propensity Score
TABLE 11.1: Table 1 of Rosenbaum and Rubin (1983a)
stratum by ˆe(X)
treatment
number of patients
proportion improved
1
Surgical
26
0.54
Medical
277
0.35
2
Surgical
68
0.70
Medical
235
0.40
3
Surgical
98
0.70
Medical
205
0.35
4
Surgical
164
0.71
Medical
139
0.30
5
Surgical
234
0.70
Medical
69
0.39
11.2
Another version of Theorem 11.1
Theorem 11.1 states a result under strong ignorability. An analogous result
also holds under ignorability. That is, if ignorability holds conditional on co-
variates X, then it also holds conditional on the scalar propensity score e(X).
Theorem 11.4 If Z
Y (z) | X for z = 0, 1, then Z
Y (z) | e(X) for z =
0, 1.
Prove Theorem 11.4.
11.3
More results on the IPW estimators
This is related to the discussion of the HT estimator in Section 11.2.2. First,
prove Proposition 11.1. Second, prove
E
(
1
n
n
X
i=1
Zi
e(Xi)
)
= 1,
E
(
1
n
n
X
i=1
(1 −Zi)
1 −e(Xi)
)
= 1.
Third, prove that if we add a constant c to every observed outcome Yi, the
Hajek estimator ˆτ hajek remains the same.
11.4
Re-analysis of Rosenbaum and Rubin (1983a)
Table 11.1 is from Rosenbaum and Rubin (1983a), which concerned the causal
effect of the coronary artery bypass surgery compared with the medical ther-
apy on the functional improvement 6 months after cardiac catheterization.
They first estimated the propensity score based on 74 observed covariates and
then formed 5 strata based on the discretized estimated propensity score. Be-
cause the treatment is binary and the outcome is also binary, they represented
the data in a table. Based on Table 11.1 , estimate the average causal effect,
and report the 95% confidence interval of the average causal effect.
Remark: If you are interested, you can read the whole paper of Rosenbaum

<!-- p.193 -->
11.4 Homework Problems
167
and Rubin (1983a) after reading Part IV of the book. It is a canonical paper
on sensitivity analysis in causal inference.
11.5
Balancing score and propensity score: more theoretical results
Rosenbaum and Rubin (1983b) also introduced the notion of balancing score.
Definition 11.2 (balancing score) b(X) is a balancing score if
Z
X | b(X).
In Definition 11.2, b(X) can be a scalar or a vector. An obvious balancing
score is b(X) = X, but it is not a useful one without any simplification of
the original covariates. By Theorem 11.3, the propensity score is a special
balancing score. More interestingly, Rosenbaum and Rubin (1983b) showed
that the propensity score is the coarsest balancing score, as in Theorem 11.5
below which includes Theorem 11.3 as a special case.
Theorem 11.5 b(X) is a balancing score if and only if b(X) is finer than
e(X) in the sense that e(X) = f(b(X)) for some function f(·).
Theorem 11.5 is relevant in subgroup analysis. In particular, we may be
interested in not only the average causal effect τ but also the subgroup effects.
For instance, we may want to estimate the average causal effects among boys
and girls, respectively. Without loss of generality, assume the first component
of X is the indicator for girls, and we are interested in estimating
τ(x1) = E{Y (1) −Y (0) | X1 = x1},
(x1 = 1, 0).
Theorem 11.5 implies that under ignorability, we also have
Z
{Y (1), Y (0)} | e(X), X1
(11.5)
because b(X) = {e(X), X1} is finer than e(X) and thus a balancing score.
The conditional independence in (11.5) ensures ignorability holds given the
propensity score, within each level of X1. Therefore, we can perform the same
analysis based on the propensity score, within each level of X1, yielding esti-
mates for two subgroup effects.
With the above motivation in mind, now prove Theorem 11.5.
11.6
Some basics of subgroup effects
This problem is related to Problem 11.5, but you can work on it independently.
Consider a standard observational study with covariates X = (X1, X2),
where X1 denotes a binary subgroup indicator (e.g., statistics major or not
statistics major) and X2 contains the rest of the covariates. The parameter of
interest is the subgroup causal effect
τ(x1) = E{Y (1) −Y (0) | X1 = x1},
(x1 = 1, 0).

<!-- p.194 -->
168
11 Propensity Score
Show that
τ(x1) = E
1(X1 = x1)ZY
e(X)
−1(X1 = x1)(1 −Z)Y
1 −e(X)
 .
pr(X1 = x1)
and give the corresponding HT and Hajek estimators for τ(x1).
11.7
Recommended reading
The title of this chapter is the same as the title of the classic paper by Rosen-
baum and Rubin (1983b). Most results in this chapter are directly drawn from
their original paper.
Rubin (2007) and Rubin (2008) highlighted the importance of the design
stage of observational studies for more objective causal inference

<!-- p.195 -->
12
The Doubly Robust or the Augmented
Inverse Propensity Score Weighting
Estimator for the Average Causal Effect
Under ignorability Z
{Y (1), Y (0)} | X and overlap 0 < e(X) < 1, Chapter
11 has shown two identification formulas of the average causal effect τ =
E{Y (1) −Y (0)}. First, the outcome regression formula is
τ = E{µ1(X)} −E{µ0(X)}
(12.1)
where
µ1(X)
=
E{Y (1) | X} = E(Y | Z = 1, X),
µ0(X)
=
E{Y (0) | X} = E(Y | Z = 0, X)
are the two conditional mean functions of the outcome given covariates under
the treatment and control, respectively. Second, the IPW formula is
τ = E
 ZY
e(X)

−E
(1 −Z)Y
1 −e(X)

(12.2)
where
e(X) = pr(Z = 1 | X)
is the propensity score introduced in Chapter 11.
The outcome regression estimator requires fitting a model for the outcome
given the treatment and covariates. It is consistent if the outcome model
is correctly specified. The IPW estimator requires fitting a model for the
treatment given the covariates. It is consistent if the propensity score model
is correctly specified.
Mathematically, we have many combinations of (12.1) and (12.2) that lead
to different identification formulas of the average causal effect. Below I will dis-
cuss a particular combination that has appealing theoretical properties. This
combination motivates an estimator that is consistent if either the propensity
score or the outcome model is correctly specified. It is called the doubly robust
estimator, championed by James Robins (Scharfstein et al., 1999; Bang and
Robins, 2005).
169
