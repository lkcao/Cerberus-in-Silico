# Sequential Analysis > Test Yourself > Open Questions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 329-331. Cite as [Lakens/150_open_questions.md p.N].

<!-- p.329 -->
10.9. Test Yourself
qnorm(1 −0.05) = 1.6449
qnorm(1 −0.05) = 1.6449
−1
0
1
2
3
60.9
121.8
182.8
60.9
121.8
182.8
Sample Size
Futility Bound (Non−Binding) and Critical Value
Critical value
Futility bound (non−binding)
Boundaries
Figure 10.10: Example of O’Brien-Fleming-type boundaries for 3 looks to stop when reject-
ing 𝐻0 (red line) or to stop for futility (blue line) with a 5% Type 1 and Type 2
error.
• (A) You can reject 𝐻0 and stop data collection.
•
(B) You can reject 𝐻1 and stop data collection.
• (C) You reject both 𝐻0 and 𝐻1 and stop data collection.
• (D) You fail to reject both 𝐻0 and 𝐻1 and continue data collection.
10.9.1 Open Questions
1. What is the difference between sequential analysis and optional stopping?
2. What is a possible benefit of using a sequential design over a fixed design?
3. What does it mean to stop data collection for futility?
4. What is the difference in the philosophy of how the alpha is spent across looks between
the Pocock and O’Brien-Fleming approaches?
5. What is the benefit of the fact that the alpha level at the final look when using an
O’Brien-Fleming correction is close to the uncorrected alpha level?
319

<!-- p.330 -->
Chapter 10. Sequential Analysis
6. What is the difference between the Pocock and O’Brien-Fleming correction, and the
corresponding Pocock and O’Brien-Fleming alpha spending functions developed by
Lan and DeMets?
7. How can it be that even though the maximum sample size for a sequential design is
slightly larger than the sample size for a fixed design, sequential designs can still be
more efficient?
8. When does incorporating a stopping rule for futility increase the efficiency of a se-
quential design?
9. On average, what is the effect of stopping early in a sequential design on the effect size
estimate? What is an argument to not correct the effect size estimate when reporting
it?
320

<!-- p.331 -->
11
Meta-analysis
Every single study is just a data-point in a future meta-analysis. If you draw small samples
from a population, the mean and standard deviation in the sample can differ considerably
from the mean and standard deviation in the population. There is great variability in small
samples. Parameter estimates from small samples are very imprecise, and therefore the 95%
confidence intervals around effect sizes are very wide. Indeed, this led Cohen (1994) to
write “I suspect that the main reason confidence intervals are not reported is that they are
so embarrassingly large!” If we want a more precise estimate of our parameter of interest,
such as the mean difference or correlation in the population, we need either run extremely
large single studies, or alternatively, combine data from several studies by performing a meta-
analysis. The most common approach to combine studies is to perform a meta-analysis of
effect size estimates.
You can perform a meta-analysis for a set of studies in a single article you plan to publish
(often called an internal meta-analysis), or you can search the literature for multiple studies
reported in as many different articles as possible, and perform a meta-analysis on all studies
others have published. An excellent introduction to meta-analyses is provided in the book by
Borenstein (2009). There is commercial software you can use to perform meta-analyses, but
I highly recommend against using such software. Almost all commercial software packages
lack transparency, and do not allow you to share your analysis code and data with other
researchers. In this chapter, we will be using R to perform a meta-analysis of effect sizes,
using the metafor package by Viechtbauer (2010). An important benefit of using metafor
is that your meta-analysis can be made completely reproducible. If you plan to perform a
narrative review, it is relatively little additional effort to also code the effect sizes and sample
size, and perform an effect size meta-analysis, and to code the statistical tests and p-values, to
perform a p-curve or z-curve analysis (which will be discussed in the next chapter on bias
detection).
321
