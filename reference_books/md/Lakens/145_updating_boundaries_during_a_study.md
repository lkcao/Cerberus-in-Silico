# Sequential Analysis > Updating boundaries during a study

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 304-307. Cite as [Lakens/145_updating_boundaries_during_a_study.md p.N].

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

<!-- p.305 -->
10.5. Updating boundaries during a study
beta = 0.1)
design$stageLevels * 2
[1] 0.02264162 0.02173822 0.02167941
Now imagine that due to logistical issues, we do not manage to analyze the data until we
have collected data from 76 observations (38 in each condition) instead of the planned 66
observations. Such logistical issues are common in practice and one of the main reasons
alpha spending functions for group sequential designs were developed. Our first look at the
data does not occur at the planned time of collecting 33.3% of the total sample, but at 76/198
= 38.4% of the planned sample. We can recalculate the alpha level we should use for each look
at the data, based on the current look, and planned future looks. Instead of using the alpha
levels 0.0226, 0.0217, and 0.0217 at the three respective looks (as calculated above, and note
how in the Pocock-like alpha spending function the alpha levels are almost, but not exactly,
the same at each look, unlike the Pocock correction where they are identical at each look).
We can adjust the information rates by explicitly specifying them using informationRates
in the code below. The first look now occurs at 76/198 of the planned sample. The second
look is still planned to occur at 2/3 of the sample, and the final look at the planned maximum
sample size.
design <- getDesignGroupSequential(
typeOfDesign = "asP",
informationRates = c(76/198, 2/3, 1),
alpha = 0.05,
sided = 2)
design$stageLevels * 2
[1] 0.02532710 0.02043978 0.02164755
The updated alpha levels are 0.0253 for the current look, 0.0204 for the second look, and
0.0216 for the final look. The alpha level we will use for the first look is therefore not 0.0226
(as originally planned) but the slightly higher 0.0253. The second look will now use a slightly
lower alpha of 0.0204 instead of 0.0217. The differences are small, but the fact that there is
a formal method to control the alpha level that provides the flexibility to look at different
times than originally planned is extremely useful.
It is also possible to correct the alpha level if the final look at the data changes, for example
because you are not able to collect the intended sample size, or because due to unforeseen
circumstances you collect more data than planned. This is nowadays increasingly common
as people preregister their studies, or publish using Registered Reports. Sometimes they
end up with slightly more data than planned, which raises the question is they should
analyze the planned sample size, or all the data. Analyzing all the collected data prevents
wasting responses from participants, and uses all the information available, but it increases
the flexibility in the data analysis (as researchers can now choose to analyze either the data
295

<!-- p.306 -->
Chapter 10. Sequential Analysis
from the planned sample, or all the data they have collected). Alpha spending functions
solve this conundrum by allowing researchers to analyze all the data, while updating the
alpha level that is used to control the overall alpha level.
If more data is collected than was planned, we can no longer use the alpha spending function
that was chosen (i.e., the Pocock spending function), and instead have to provide a user-
defined alpha spending function by updating the timing and alpha spending function to
reflect the data collection as it actually occurred up to the final look. Assuming the second
look in our earlier example occurred as originally planned at 2/3 of the data we planned
to collect, but the last look occurred at 206 participants instead of 198, we can compute
an updated alpha level for the last look. Given the current total sample size, we need to
recompute the alpha levels for the earlier looks, which now occurred at 76/206 = 0.369,
132/206 = 0.641, and for the last look at 206/206 = 1.
The first and second look occurred with the adjusted alpha levels we computed after the
first adjustment (alpha levels of 0.0253 and 0.0204). We have already spent part of our total
alpha at the first two looks. We can look at the “Cumulative alpha spent’ in the results from
the design we specified above, and see how much of our Type I error rate we spent so far:
design$alphaSpent
[1] 0.02532710 0.03816913 0.05000000
We see that we have spent 0.0253 after look 1, and 0.0382 after look 2. We also know we
want to spend the remainder of our Type I error rate at the last look, for a total of 0.05.
Our actual alpha spending function is no longer captured by the Pocock spending func-
tion after collecting more data than planned, so instead we specify a user defined spend-
ing function. We can perform these calculations using the code below by specifying the
userAlphaSpending information, after choosing the asUser design:
design <- getDesignGroupSequential(
typeOfDesign = "asUser",
informationRates = c(76/206, 132/206, 1),
alpha = 0.05,
sided = 2,
userAlphaSpending = c(0.0253, 0.0382, 0.05)
)
design$stageLevels * 2
[1] 0.02530000 0.02050921 0.02096654
The alpha levels for looks in the past do not correspond with the alpha levels we used, but
the final alpha level (0.0208) gives the alpha level we should use for our final analysis based
on a sample size that is larger than what we planned to collect. The difference with the
alpha level we would have used if we collected the planned sample size is really small (0.0216
296

<!-- p.307 -->
10.6. Sample Size for Sequential Designs
vs. 0.0208), in part because we did not miss the planned sample size by a lot. Such small
differences in alpha levels will not really be noticeable in practice, but it is very useful that
there is a formally correct solution to deal with collecting more data than planned, while
controlling the Type 1 error rate. If you use sequential designs, you can use these corrections
whenever you overshoot the sample size you planned to collect in a preregistration.
10.6 Sample Size for Sequential Designs
At the final look, sequential designs require somewhat more participants than a fixed design,
depending on how much the alpha level at this look is lowered due to the correction for
multiple comparisons. That said, due to early stopping, sequential designs will on average
require less participants. Let’s first examine how many participants we would need in a fixed
design, where we only analyze our data once. We have an alpha level of 0.05, and a Type
2 (beta) error of 0.1 - in other words, the desired power is 90%. We will perform one test,
and assuming a normal distribution our critical Z-score would be 1.96, for an alpha level of
5%.
design <- getDesignGroupSequential(
kMax = 1,
sided = 2,
alpha = 0.05,
beta = 0.1
)
power_res <- getSampleSizeMeans(
design = design,
groups = 2,
alternative = 0.5,
stDev = 1,
allocationRatioPlanned = 1,
normalApproximation = FALSE)
print(power_res)
Design plan parameters and output for means
Design parameters
• Critical values: 1.960
• Two-sided power: FALSE
• Significance level: 0.0500
• Type II error rate: 0.1000
• Test: two-sided
297
