# V Instrumental variables > An Econometric Perspective of the Instrumental Variable > Homework

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 352-355. Cite as [Ding/153_homework.md p.N].

<!-- p.352 -->
326
23 An Econometric Perspective of the Instrumental Variable
+
Tstat = coefZ/seZ
+
(1 - pnorm(abs(Tstat )))*2
+ })
Figure 23.3 shows the p-values for a sequence of tests for the coefficient of D
based on following R code:
> plot(PvalueAR ~ BetaAR , type = "l",
+
xlab = "coefficient of D",
+
ylab = "p-value",
+
main = "Fieller -Anderson -Rubin
interval
based on Card ’s data")
> point.est = BetaAR[which.max(PvalueAR )]
> abline(h = 0.05, lty = 2, col = "grey")
> abline(v = point.est , lty = 2, col = "grey")
> ARCI = range(BetaAR[PvalueAR
>= 0.05])
> abline(v = ARCI [1], lty = 2, col = "grey")
> abline(v = ARCI [2], lty = 2, col = "grey")
We report the point estimate as the value of b with the largest p-value as well
as the confidence interval as the region of b with p-values larger than 0.05.
> FARres = c(point.est , ARCI)
> names(FARres) = c("FAR est", "lower CI", "upper CI")
> round(FARres , 3)
FAR est lower CI upper CI
0.132
0.028
0.282
Comparing the TSLS and FAR methods, the lower confidence limits are very
close but the upper confidence limits are slightly different due to the possibly
heavy right tail of the distribution of the TSLS estimator. Overall, the TSLS
and FAR methods give similar results in this example because the IV is not
weak.
23.8
Homework
23.1
More algebra for TSLS in Section 23.5
1.
Show that the ˆΓ in (23.8) equals
ˆΓ =
 n
X
i=1
ZiZT
i
!−1
n
X
i=1
ZiDT
i .
2.
Show ˆβtsls defined in (23.5) reduces to ˆβiv defined in (23.4) if Z and
D have the same dimension and
n−1
n
X
i=1
ZiZT
i ,
n−1
n
X
i=1
ZiDT
i

<!-- p.353 -->
23.8 Homework
327
−0.1
0.0
0.1
0.2
0.3
0.4
0.0
0.2
0.4
0.6
0.8
1.0
Fieller−Anderson−Rubin interval based on Card's data
coefficient of D
p−value
FIGURE 23.3: Re-analysis of Card (1993)’s data by inverting tests
are both invertible.
23.2
Equivalence between TSLS and ILS
Prove Theorem 23.1.
Remark: Use the FWL theorem in Chapter B.
23.3
Control function in the linear instrumental variable model
Definition 23.5 below parallels Definition 23.3 above.
Definition 23.5 (control function) Define the control function estimator
ˆβcf as follows.
1. Run OLS of D on Z, and obtain the residuals ˇDi (i = 1, . . . , n).
If Di is a vector, then we need to run component-wise OLS to obtain
ˇDi. Put the residual vectors in a matrix ˇD with rows ˇDT
i ;
2. Run OLS of Y on D and ˇD, and obtain the coefficient of D,
ˆβcf.
Show that ˆβcf = ˆβtsls.
Remark: To prove the result, you can use the results in Problems B.4 and
B.5. In Definition 23.5, ˇD from Step 1 is called the control function for Step 2.
Hausman (1978) pointed out this result. Wooldridge (2015) provided a more
general discussion of the control function methods in more complex models.

<!-- p.354 -->
328
23 An Econometric Perspective of the Instrumental Variable
23.4
Data analysis: Efron and Feldman (1991)
Efron and Feldman (1991) was one of the early studies dealing with noncom-
pliance under the potential outcomes framework. The original randomized
experiment, the Lipid Research Clinics Coronary Primary Prevention Trial
(LRC-CPPT), was designed to evaluate the effect of the drug cholestyramine
on cholesterol levels. In the dataset EF.csv, the first column contains the bi-
nary indicators for treatment and control, the second column contains the
proportions of the nominal cholestyramine dose actually taken, and the last
three columns are cholesterol levels. Note that the individuals did not know
whether they were assigned to cholestyramine or to the placebo, but differ-
ences in adverse side effects could induce differences in compliance behavior
by treatment status. All individuals were assigned the same nominal dose of
the drug or placebo, for the same time period. Column 3, C3, was taken before
communication about the benefits of a low-cholesterol diet, Column 4, C4, was
taken after this suggestion, but before the random assignment to cholestyra-
mine or placebo, and Column 5, C5, an average of post-randomization choles-
terol readings, averaged over two-month readings for a period of time averag-
ing 7.3 years for all the individuals in the study. Efron and Feldman (1991)
used the change in cholesterol level as the final outcome of interest, defined as
C5−0.25C3−0.75C4. Their original paper contains more detailed descriptions.
The data structure here is more complicated than the noncompliance prob-
lem discussed in Chapters 21 and 22. Jin and Rubin (2008) re-analyzed the
data based on the idea in Chapter 26 later. You can analyze the data based
on your understanding of the problem, but you need to justify your choice of
the method. There is no gold-standard solution for this problem.
23.5
Recommended reading
Imbens (2014) gave an econometrician’s perspective of IV.

<!-- p.355 -->
24
Application of the Instrumental Variable
Method: Fuzzy Regression Discontinuity
The regression discontinuity method introduced in Chapter 20 and the IV
method introduced in Chapters 21–23 are two important examples of natural
experiments. The study designs are not as ideal as randomized experiments
in Part II, but they have features similar to randomized experiments. That’s
why they are called natural experiments.
Compounding the regression discontinuity method with the IV method
yields the fuzzy regression discontinuity method, another important natural
experiment. I will start with examples and then provide a mathematical for-
mulation.
24.1
Motivating examples
Chapter 20 introduces the regression discontinuity method. The following
three examples are slightly different because the treatments received are not
deterministic functions of the running variables. Rather, the running vari-
ables discontinuously change the probabilities of the treatments received at
the cutoff points.
Example 24.1 In 2000, the Government of India launched the Prime Min-
ister’s Village Road Program, and by 2015, this program had funded the con-
struction of all-weather roads to nearly 200,000 villages. Based on village-level
data, Asher and Novosad (2020) use the regression discontinuity method to
estimate the effect of new feeder roads on various economic variables. The
national program guidelines prioritized larger villages according to arbitrary
thresholds based on the 2001 Population Census. The treatment variable equals
1 if the village received a new road before the year in which the outcomes
were measured. The difference between the population size of a village and the
threshold did not determine the treatment variable but affected its probability
discontinuously at the cutoff point 0.
Example 24.2 Li et al. (2015) used the data on the first-year students en-
rolled in 2004 to 2006 from two Italian universities to evaluate the causal effect
329
