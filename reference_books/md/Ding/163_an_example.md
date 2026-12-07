# V Instrumental variables > Application of the Instrumental Variable Method: Mendelian Randomization > An example

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 370-372. Cite as [Ding/163_an_example.md p.N].

<!-- p.370 -->
34425 Application of the Instrumental Variable Method: Mendelian Randomization
25.3
An example
First, the following function can implement Fisher weighting.
fisher.weight = function(est , se)
{
n = sum(est/se^2)
d = sum(1/se^2)
res = c(n/d, sqrt (1/d))
names(res) = c("est", "se")
res
}
I use the bmi.sbp data in the mr.raps package (Zhao et al., 2020) to illus-
trate the Fisher weighting based on different variance estimates. The results
based on ˆβfisher0 and ˆβfisher1 are similar.
> bmisbp = read.csv("mr_bmisbp.csv")
> bmisbp$iv
= with(bmisbp , beta.outcome/beta.exposure)
> bmisbp$se.iv
= with(bmisbp , se.outcome/beta.exposure)
> bmisbp$se.iv1
= with(bmisbp ,
+
sqrt(se.outcome ^2 + iv^2*se.exposure ^2)/beta.exposure)
> fisher.weight(bmisbp$iv , bmisbp$se.iv)
est
se
0.31727680
0.05388827
> fisher.weight(bmisbp$iv , bmisbp$se.iv1)
est
se
0.31576007
0.05893783
The Egger regressions with or without the intercept also give very similar
results. But the standard errors are quite different from those based on Fisher
weighting.
> mr.egger = lm(beta.outcome ~ 0 + beta.exposure ,
+
data = bmisbp ,
+
weights = 1/se.outcome ^2)
> summary(mr.egger)$coef
Estimate
Std. Error
t value
Pr(>|t|)
beta.exposure
0.3172768
0.1105994
2.868704
0.004681659
>
> mr.egger.w = lm(beta.outcome ~ beta.exposure ,
+
data = bmisbp ,
+
weights = 1/se.outcome ^2)
> summary(mr.egger.w)$coef
Estimate
Std. Error
t value
Pr(>|t|)
(Intercept)
0.0001133328
0.002079418
0.05450217
0.956603931
beta.exposure
0.3172989306
0.110948506
2.85987564
0.004811017
Figure 25.2 shows the raw data as well as the fitted Egger regression line
with the intercept.

<!-- p.371 -->
25.4 An example
345
−0.1
0.0
0.1
0.2
−0.05
0.00
0.05
γ^
Γ^
FIGURE 25.2: Scatter plot proportional to the inverse of the variance, with
the Egger regression line

<!-- p.372 -->
34625 Application of the Instrumental Variable Method: Mendelian Randomization
25.4
Critiques of the analysis based on MR
MR is an application of the idea of IV. It relies on strong assumptions. I
provide three sets of critiques from the conceptual, biological, and technical
perspectives.
Conceptually, the treatments in most studies based on MR are not well
defined from the potential outcomes perspective. For instance, the treatments
are often defined as the cholesterol level or the BMI. They are composite
variables and can correspond to complex, non-unique definitions of the hypo-
thetical experiments. The SUTVA often does not hold for these treatments.
Recall the discussion in Chapter 2.
Biologically, the fundamental assumptions for the IV analysis may not
hold. Mendel’s second law ensures that the inheritances of different traits are
independent. However, it does not ensure that the candidate IVs are inde-
pendent of the hidden confounders between the treatment and the outcome.
It is possible that these IVs have direct effects on the confounders. It is also
possible that some unmeasured genes affect both the IVs and the confounders.
Mendel’s second law does not ensure the exclusion restriction assumption ei-
ther. It is possible that the IVs have other causal pathways to the outcome,
beyond the pathway through the treatment of interest.
Technically, the statistical assumptions for MR are quite strong. Clearly,
the linear IV model is a strong modeling assumption. The independence of
the ˆγj’s and the ˆΓj’s is also quite strong. Other issues in the data-collecting
process can further complicate the interpretation of the IV assumptions. For
instance, the treatments and outcomes are often measured with errors, and
the genome-wide associate studies are often based on the case-control design
with the samples conditional on the outcomes (see Chapter B.6.3).
VanderWeele et al. (2014) is an excellent review paper that discusses the
methodological challenges in MR.
25.5
Homework Problems
25.1
Data analysis
Analyze the bmi.bmi data in the R package mr.raps. See the package and Zhao
et al. (2020, Section 7.2) for more details.
25.2
Recommended reading
Davey Smith and Ebrahim (2003) reviewed the potentials and limitations of
MR.
