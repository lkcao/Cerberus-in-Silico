# V Instrumental variables > Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity > Discussion

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 361-363. Cite as [Ding/158_discussion.md p.N].

<!-- p.361 -->
24.4 Discussion
335
## sensitivity
analysis
seq.h
= seq (0.1, 1, 0.01)
frd_sa = lapply(seq.h, function(h){
italy_sub = subset(italy , abs(rv0)<=h)
italy_sub$Dhat = lm(D ~ Z + left + right ,
data = italy_sub)$fitted.values
tslsreg = lm(outcome ~ Dhat + left + right ,
data = italy_sub)
res = with(italy_sub ,
{
outcome -
cbind (1, D, left , right)%*%coef(tslsreg)
})
tslsreg$residuals = as.vector(res)
c(coef(tslsreg )[2],
sqrt(hccm(tslsreg , type = "hc2")[2, 2]),
length(res))
})
frd_sa = do.call(rbind , frd_sa)
Figure 24.3 shows the results and suggests that the university grant did
not affect the dropout rate significantly.
The results based on the package rdrobust reach the same conclusion.
> library("rdrobust")
> frd_italy = with(italy ,
+
{
+
rdrobust(y = outcome ,
+
x = rv0 ,
+
c = 0,
+
fuzzy = D)
+
})
> res = cbind(frd_italy$coef , frd_italy$se)
> round(res , 3)
Coeff Std. Err.
Conventional
-0.149
0.101
Bias -Corrected
-0.155
0.101
Robust
-0.155
0.121
24.4
Discussion
Both Chapter 20 and this chapter formulate regression discontinuity based on
the continuity of the conditional expectations of the potential outcomes given
the running variables. This perspective is mathematically simpler but it only

<!-- p.362 -->
33624 Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity
−0.25
0.00
0.25
0.25
0.50
0.75
1.00
bandwidth h
estimate
2500
5000
7500
10000
0.25
0.50
0.75
1.00
bandwidth h
sample size
FIGURE 24.3: Re-analyzing Li et al. (2015)’s data, with point estimates and
standard errors from TSLS.

<!-- p.363 -->
24.5 Homework Problems
337
identifies the local effects precisely at the cutoff point of the running variable.
Hahn et al. (2001) started this line of literature.
An alternative, not so dominant perspective is based on local randomiza-
tion (Cattaneo et al., 2015; Li et al., 2015). If we view the running variable as
a noisy measure of some underlying truth and the cutoff point is somewhat
arbitrarily chosen, the units near the cutoff point do not differ systematically.
This suggests that in a small neighborhood of the cutoff point, the units receive
the treatment and the control in a random fashion just as in a randomized
experiment. Similar to the issue of choosing h in the first perspective, it is
crucial to decide how local should the randomized experiment be under the
regression discontinuity. It is not easy to quantify the intuition mathemat-
ically, and again conducting sensitivity analysis with a range of h seems a
reasonable approach in the second perspective as well.
See Sekhon and Titiunik (2017) for a more conceptual discussion of regres-
sion discontinuity.
24.5
Homework Problems
24.1
Proof of Theorem 24.1
Prove Theorem 24.1.
24.2
Data analysis
Section 24.3.1 reports the estimate of the effect on occupation_index_andrsn.
Four other outcome variables are transport_index_andrsn, firms_index_andrsn,
consumption_index_andrsn, and agriculture_index_andrsn, with meanings de-
fined in the original paper. Estimate the effects on these outcomes.
24.3
Reflection on the analysis of Li et al. (2015)’s data
In Li et al. (2015), a key variable determining the treatment status is the
binary application status A, which has potential outcomes A(1) and A(0)
corresponding to the treatment Z = 1 and control Z = 0. By definition,
D(1) = A(1),
D(0) = 0,
so the compliers {D(1), D(0)} = (1, 0) is equivalent to A(1) = 1. So
τc(x0) = E{Y (1) −Y (0) | A(1) = 1, X = x0}.
Section 24.3.2 used the whole data set to estimate τc(x0).
An alternative analysis is to use the units with A = 1 only. Then the treat-
ment status is determined by X. However, this analysis can be problematic
