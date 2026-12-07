# Sequential Analysis > Alpha spending functions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 303-304. Cite as [Lakens/144_alpha_spending_functions.md p.N].

<!-- p.303 -->
10.4. Alpha spending functions
Corrected alpha levels can be computed to many digits, but this quickly reaches a level of
precision that is meaningless in real life. The observed Type I error rate for all tests you will
do in your lifetime is not noticeably different if you set the alpha level at 0.0194, 0.019, or
0.02 (see the concept of ‘significant digits’. Even as we calculate and use alpha thresholds up
to many digits in sequential tests, the messiness of most research makes these alpha levels
have false precision. Keep this in mind when interpreting your data.
10.4 Alpha spending functions
The approaches to specify the shape of decision boundaries across looks discussed so far
have an important limitation (Proschan et al., 2006). They require a pre-specified number
of looks (e.g., 4), and the sample size for the interim looks need to be pre-specified as well
(e.g., after 25%, 50%, 75%, and 100% of observations). It is logistically not always feasible
to stop the data collection exactly at 25% of the planned total sample size. An important
contribution to the sequential testing literature was made by Lan and DeMets (1983) who
introduced the alpha spending approach to correct the alpha level. In this approach the
cumulative Type I error rate spent across the looks is pre-specified through a function (the
alpha spending function) to control the overall significance level 𝛼at the end of the study.
The main benefit of these alpha spending functions is that error rates at interim analyses can
be controlled, while neither the number nor the timing of the looks needs to be specified in
advance. This makes alpha spending approaches much more flexible than earlier approaches
to controlling the Type 1 error in group sequential designs. When using an alpha spending
function it is important that the decision to perform an interim analysis is not based on
collected data, as this can still increase the Type I error rate. As long as this assumption is
met, it is possible to update the alpha levels at each look during a study.
293

<!-- p.304 -->
Chapter 10. Sequential Analysis
qnorm(1 −0.025) = 1.96
qnorm(1 −0.025) = 1.96
2
3
4
5
0.2
0.4
0.6
0.8
1.0
0.2
0.4
0.6
0.8
1.0
0.2
0.4
0.6
0.8
1.0
0.2
0.4
0.6
0.8
1.0
Information Rate
Critical Value
Type of design
asOF
asP
OF
P
Boundaries
Figure 10.5: Comparison of Pocock (P) and O’Brien-Fleming correction (OF), Pocock-like
(asP) and O’Brien-Fleming like (asOF) alpha spending functions, for 5 looks.
10.5 Updating boundaries during a study
Although alpha spending functions control the Type I error rate even when there are devia-
tions from the pre-planned number of looks, or their timing, this does require recalculating
the boundaries used in the statistical test based on the amount of information that has been
observed. Let us assume a researcher designs a study with three equally spaced looks at the
data (two interim looks, one final look), using a Pocock-type alpha spending function, where
results will be analyzed in a two-sided t-test with an overall desired Type I error rate of 0.05,
and a desired power of 0.9 for a Cohen’s d of 0.5. An a-priori power analysis (which we will
explain in the next section) shows that we achieve the desired power in our sequential design
if we plan to look after 65.4, 130.9, and 196.3 observations in each condition. Since we
cannot collect partial participants, we should round these numbers up, and because we have
2 independent groups, we will collect 66 observations for look 1 (33 in each condition), 132
at the second look (66 in each condition) and 198 at the third look (99 in each condition).
The code below computes the alpha levels at each look (or stage) for a two-sided test:
design <- getDesignGroupSequential(kMax = 3,
typeOfDesign = "asP",
sided = 2,
alpha = 0.05,
294
