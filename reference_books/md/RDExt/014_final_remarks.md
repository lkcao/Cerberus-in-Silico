# Final Remarks

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 99-101. Cite as [RDExt/014_final_remarks.md p.N].

<!-- p.99 -->
6
FINAL REMARKS
6
Final Remarks
This monograph continues the practical discussion of RD analysis that we started in Foundations.
In that first volume, we focused on the canonical RD setup where the running variable has a single
dimension and is continuously distributed, there is only one cutoff, compliance with the treatment
assignment is perfect, and all effects are defined at the cutoff and estimated via local polynomi-
als based on extrapolation and continuity assumptions. This volume explored the implications of
relaxing these assumptions.
Section 2 presented the local randomization framework as an alternative way of analyzing and
interpreting RD designs. Instead of focusing on the cutoff at which the assignment switches from
control to treatment, this approach defines a window around the cutoff and deploys assumptions
akin to those in a randomized controlled experiment to define and analyze treatment effects. Be-
cause these assumptions are stronger than the standard RD continuity assumptions, we presented
this alternative approach as a complement to the continuity-based methods in Foundations. Still,
local randomization methods are an important part of the RD toolkit because it is common to
justify the RD assumptions by invoking a similarity between the RD treatment assignment and
the way the treatment is assigned in a randomized experiment. This similarity was invoked by
Thistlethwaite and Campbell (1960) to justify the RD design in their foundational paper. We hope
that our discussion of the advantages and limitations of the local randomization approach is useful
in clarifying the analogy between RD designs and randomized experiments that is so often invoked
in practice.
Section 3 focused on Fuzzy RD designs and discussed best practices for analysis when compliance
with treatment is imperfect. This is relevant to many real-world applications of the RD design. For
example, in social programs and other policies that are assigned via RD rules, individuals are
encouraged to receive a treatment when their score is above a cutoff rather than coerced to take
a treatment. We introduced and discussed several treatment effects in the context of Fuzzy RD
designs, and explained how continuity-based and local randomization methods can be effectively
deployed in such a context. We also highlighted the role of validation and falsification methods.
Section 4 discussed the features and limitations of continuity-based and local randomization
methods when the running variable is discrete and thus different observations have the same value
of the score. Continuity-based methods are not applicable to the analysis of RD designs with discrete
running variables without further assumptions allowing extrapolation, while local randomization
methods are often more appropriate. Our discussion illustrated how local randomization concepts
and methods can be effectively deployed to estimate useful treatment effects in this case, focusing
on both standard parameters as well as new parameters arising from the discreteness of the score.
Finally, Section 5 studied Multidimensional RD designs, covering Multi-Cutoff, Multi-Score,
and Geographic RD designs. These are RD designs where there is more than one cutoff or the score
has more than one dimension, or both. Although most of the concepts and assumptions remain
97

<!-- p.100 -->
6
FINAL REMARKS
unchanged, the introduction of multiple dimensions leads to many different parameters of potential
interest. Our discussion outlined how to define, analyze, and interpret such parameters. We also of-
fered several empirical illustrations highlighting some of the particularities of each multidimensional
RD design.
It is our hope that the combination of Foundations and Extensions provides a useful practical
guide for empirical researchers, and contributes to the transparency and replicability of RD analyses
across all disciplines.
98

<!-- p.101 -->
BIBLIOGRAPHY
Bibliography
Abadie, A., and M. D. Cattaneo (2018): “Econometric Methods for Program Evaluation,”
Annual Review of Economics, 10, 465–503.
Andrews, I., J. H. Stock, and L. Sun (2019): “Weak instruments in instrumental variables
regression: Theory and practice,” Annual Review of Economics, 11, 727–753.
Arai, Y., Y. Hsu, T. Kitagawa, I. Mourifi´e, and Y. Wan (2022): “Testing Identifying As-
sumptions in Fuzzy Regression Discontinuity Designs,” Quantitative Economics, 13(1), 1–28.
Banerjee, S. (2005): “On geodetic distance computations in spatial modeling,” Biometrics, 61(2),
617–625.
Barreca, A. I., J. M. Lindo, and G. R. Waddell (2016): “Heaping-Induced Bias in Regression-
Discontinuity Designs,” Economic Inquiry, 54(1), 268–293.
Calonico, S., M. D. Cattaneo, and M. H. Farrell (2018): “On the Effect of Bias Estima-
tion on Coverage Accuracy in Nonparametric Inference,” Journal of the American Statistical
Association, 113(522), 767–779.
(2020): “Optimal Bandwidth Choice for Robust Bias Corrected Inference in Regression
Discontinuity Designs,” Econometrics Journal, 23(2), 192–210.
(2022): “Coverage Error Optimal Confidence Intervals for Local Polynomial Regression,”
Bernoulli, 28(4), 2998–3022.
Calonico, S., M. D. Cattaneo, M. H. Farrell, and R. Titiunik (2017): “rdrobust: Software
for Regression Discontinuity Designs,” Stata Journal, 17(2), 372–404.
(2019): “Regression Discontinuity Designs using Covariates,” Review of Economics and
Statistics, 101(3), 442–451.
Calonico, S., M. D. Cattaneo, and R. Titiunik (2014a): “Robust Data-Driven Inference in
the Regression-Discontinuity Design,” Stata Journal, 14(4), 909–946.
(2014b): “Robust Nonparametric Confidence Intervals for Regression-Discontinuity De-
signs,” Econometrica, 82(6), 2295–2326.
(2015a): “Optimal Data-Driven Regression Discontinuity Plots,” Journal of the American
Statistical Association, 110(512), 1753–1769.
(2015b): “rdrobust: An R Package for Robust Nonparametric Inference in Regression-
Discontinuity Designs,” R Journal, 7(1), 38–51.
99
