# V Instrumental variables > An Experimental Perspective of the Instrumental Variable > Homework problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 322-327. Cite as [Ding/139_homework_problems.md p.N].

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

<!-- p.323 -->
21.7 Homework problems
297
They proved Theorem 21.3 below.
Theorem 21.3 Under Assumption 21.5, we have
E(Y | Z = 1) −E(Y | Z = 0)
E(D | Z = 1) −E(D | Z = 0) =
J
X
j=1
wjE{Y (j)−Y (j−1) | D(1) ≥j > D(0)}
where
wj =
pr{D(1) ≥j > D(0)}
PJ
j′=1 pr{D(1) ≥j′ > D(0)}
.
Prove Theorem 21.3.
Remark: When J = 1, Theorem 21.3 reduces to Theorem 21.2. With a
general J, it states that the standard IV formula identifies a weighted average
of some latent subgroup effects. The weights are proportional to the probabil-
ity of the latent groups defined by D(1) ≥j > D(0), and the latent subgroup
effect E{Y (j) −Y (j −1) | D(1) ≥j > D(0)} compares the adjacent levels of
the treatment received. However, this weighted average may not be easy to
interpret because the latent groups overlap.
The proof can be tedious. A trick is to write the treatment received and
outcome under treatment assignment z as
D(z) =
J
X
j=0
j1{D(z) = j},
Y (D(z)) =
J
X
j=0
Y (j)1{D(z) = j}
to obtain
D(1) −D(0) =
J
X
j=0
j[1{D(1) = j} −1{D(0) = j}]
and
Y (D(1)) −Y (D(0)) =
J
X
j=0
Y (j)[1{D(1) = j} −1{D(0) = j}].
Then use the following Abel’s lemma, also called summation by parts:
J
X
j=0
fj(gj+1 −gj) = fJgJ+1 −f0g0 −
J
X
j=1
gj(fj −fj−1)
for appropriately specified sequences (fj) and (gj).
21.7
Data analysis: a flu shot encouragement design (McDonald et al., 1992)
The dataset in fludata.txt is from a randomized encouragement design of
McDonald et al. (1992), which was also re-analyzed by Hirano et al. (2000).
It contains the following variables:

<!-- p.324 -->
298
21 An Experimental Perspective of the Instrumental Variable
assign
binary encouragement to receive the flu shot
receive
binary indicator for receiving the flu shot
outcome
binary outcome for flu-related hospitalization
age
age of the patient
sex
sex of the patient
race
race of the patient
copd
chronic obstructive pulmonary disease
dm
diabetes
heartd
heart disease
renal
renal disease
liverd
liver disease
Analyze the data with and without adjusting for the covariates.
21.8
IV estimation conditional on covariates
Implement the estimators and corresponding variance estimators mentioned
in Chapter 21.3.2 in R.
Remark: The problem is useful for Problem 21.9.
21.9
Data analysis: the Karolinska data
Revisit Problem 12.5. Rubin (2008) used the Karolinska data as an example
for the IV method. In karolinska.txt, whether a patient was diagnosed
at a large volume hospital can be viewed as an IV for whether a patient
was treated at a large volume hospital. This is plausible conditional on other
observed covariates. See Rubin (2008)’s analysis for more details.
Re-analyze the data assuming that the IV is randomly assigned conditional
on observed covariates.
21.10
Data analysis: a job training program
The file jobtraining.rtf contains the description of the data files X.csv and
Y.csv.
The dataset X.csv contains the pretreatment covariates. You can view the
sampling weight variable wgt as a covariate too. Many previous analyses made
this simplification although this is always a controversial issue in statistical
analysis of survey data. Conduct analyses with and without covariates.
The dataset Y.csv contains the sampling weight, treatment assigned,
treatment received, and many post-treatment variables. Therefore, this
dataset contains many outcomes depending on your questions of interest. The
data also have many complications. First, some outcomes are missing. Second,
unemployed individuals do not have wages. Third, the outcomes are repeat-
edly observed over time. When you analyze the data, please give details about
your choice of the questions of interest and estimators.
Remark: Schochet et al. (2008) analyzed the original data. Frumento et al.
(2012) provided a more sophisticated analysis based on the framework in
Chapter 26 later.

<!-- p.325 -->
21.7 Homework problems
299
21.11
Recommended reading
Angrist et al. (1996) bridged the econometric IV perspective and statistical
causal inference based on potential outcomes and demonstrated its usefulness
with an application.
Some other early references on IV are Permutt and Hebel (1989), Sommer
and Zeger (1991), Baker and Lindeman (1994), and Cuzick et al. (1997).

<!-- p.326 -->

<!-- p.327 -->
22
Disentangle Mixture Distributions and
Instrumental Variable Inequalities
The IV model in Chapter 21 imposes Assumptions 21.1–21.3:
1.
Z
{D(1), D(0), Y (1), Y (0)};
2.
pr(U = d) = 0;
3.
Y (1) = Y (0) for U = a or n.
Table 22.1 summarizes the observed groups and the corresponding latent
groups under the monotonicity assumption.
TABLE 22.1: Observed groups and latent groups under Assumption 21.2
Z
D
D(1)
latent groups
Z = 1
D = 1
D(1) = 1
U = c or a
Z = 1
D = 0
D(1) = 0
U = n
Z = 0
D = 1
D(0) = 1
U = a
Z = 0
D = 0
D(0) = 0
U = c or n
Interestingly, Assumptions 21.1–21.3 together have some testable implica-
tions. Balke and Pearl (1997) called them the instrumental variable inequal-
ities. This chapter will give an intuitive derivation of a special case of these
inequalities. The proof is a direct consequence of identifying the means of the
potential outcomes for all latent groups defined by U.
22.1
Disentangle Mixture Distributions
We summarize the main results in Theorem 22.1 below. Define
πu = pr(U = u)
(u = a, n, c)
as the proportion of type U = u, and
µzu = E{Y (z) | U = u}
(z = 0, 1; u = a, n, c).
301
