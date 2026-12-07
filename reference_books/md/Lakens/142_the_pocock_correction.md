# Sequential Analysis > The Pocock correction

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 298-301. Cite as [Lakens/142_the_pocock_correction.md p.N].

<!-- p.298 -->
Chapter 10. Sequential Analysis
With more than one interim analysis, additional critical values have to be determined follow-
ing the same rationale. If you combine multiple looks at the data with multiple comparisons,
you would correct the alpha level twice, once for multiple comparisons, and then for multi-
ple looks. Because the alpha level is corrected, it does not matter which statistical test you
perform at each look, all that matters is that the p-value is compared to the corrected alpha
level. The corrections discussed below are valid for any design where the data is normally
distributed, and where each group of observations is independent of the previous group.
10.2 The Pocock correction
The first decision researchers need to make is how they want to correct the Type I error rate
across looks. Four common approaches are the Pocock correction, the O’Brien-Fleming
correction, the Haybittle & Peto correction, and the Wang and Tsiatis approach. Users are
also free to specify their own preferred way to spend the alpha level across looks.
The Pocock correction is the simplest way to correct the alpha level for multiple looks.
Conceptually, it is very similar to the Bonferroni correction. The Pocock correction has
been created such that the alpha level is identical for each look at the data, resulting in
constant critical values (expressed as z values) 𝑢𝑘= 𝑐to reject the null hypothesis, 𝐻0, at look
𝑘. The following code uses the package rpact to design a study for a sequential analysis:
library(rpact)
design <- getDesignGroupSequential(
kMax = 2,
typeOfDesign = "P",
sided = 2,
alpha = 0.05,
beta = 0.1
)
print(summary(design))
Design parameters and output of group sequential design
User defined parameters
• Type of design: Pocock
• Maximum number of stages: 2
• Stages: 1, 2
• Information rates: 0.500, 1.000
• Significance level: 0.0500
• Type II error rate: 0.1000
• Test: two-sided
Derived from user defined parameters
288

<!-- p.299 -->
10.2. The Pocock correction
• Futility bounds (non-binding): -Inf
Default parameters
• Two-sided power: FALSE
• Binding futility: FALSE
• Tolerance: 0.00000001
Output
• Cumulative alpha spending: 0.02939, 0.05000
• Critical values: 2.178, 2.178
• Stage levels (one-sided): 0.01469, 0.01469
Sequential analysis with a maximum of 2 looks (group sequential design)
Pocock design, two-sided overall significance level 5%, power 90%, undefined endpoint,
inflation factor 1.1001, ASN H1 0.7759, ASN H01 1.0094, ASN H0 1.0839.
Stage
1
2
Planned information rate
50%
100%
Cumulative alpha spent
0.0294
0.0500
Stage levels (two-sided)
0.0294
0.0294
Efficacy boundary (z-value scale)
2.178
2.178
Cumulative power
0.5893
0.9000
The output tells us we have designed a study with 2 looks (one interim, one final) using the
Pocock spending function. The last line returns one-sided alpha levels. The rpact package
focuses on Confirmatory Adaptive Clinical Trial Design and Analysis. In clinical trials,
researchers mostly test directional predictions, and thus, the default setting is to perform a
one-sided test. In clinical trials it is common to use a 0.025 significance level for one-sided
tests, but in many other fields, 0.05 is a more common default. We can get the two-sided
alpha levels by multiplying the one-sided alpha levels by two:
design$stageLevels * 2
[1] 0.02938579 0.02938579
289

<!-- p.300 -->
Chapter 10. Sequential Analysis
We can check the output against the Wikipedia page for the Pocock correction where we
indeed see that with 2 looks at the data the alpha level for each look is 0.0294. The Pocock
correction is slightly more efficient than using a Bonferroni correction (in which case the
alpha levels would be 0.025), because of the dependency in the data (at the second look, the
data analyzed at the first look is again part of the analysis).
rpact makes it easy to plot the boundaries (based on the critical values) for each look. Looks
are plotted as a function of the ‘Information Rate’, which is the percentage of the total data
that has been collected at a look. In Figure 10.2 there are two equally spaced looks, so when
50% of the data has been collected (Information Rate 0.5) and when 100% of the data has
been collected (Information Rate 1). We see the critical values (solid black lines) are larger
than the 1.96 we would use for a fixed design with a 5% alpha level, namely Z = 2.178 (black
dashed line). Whenever we observe a test statistic that is more extreme than these critical
values at the first or second look, we can reject the null hypothesis.
qnorm(1 −0.025) = 1.96
qnorm(1 −0.025) = 1.96
−2
−1
0
1
2
0.5
1.0
Information Rate
Critical Value
Boundaries
Figure 10.2: Plot of critical boundaries at each look for a 2 look design with a Pocock cor-
rection.
The analysis can also be performed in the rpact shiny app which also allows users to create
all plots through simple menu options, and download a complete report of the analyses
(e.g., for a preregistration document).
290

<!-- p.301 -->
10.3. Comparing Spending Functions
Figure 10.3: Screenshot of rpact Shiny app.
10.3 Comparing Spending Functions
We can visualize the corrections for different types of designs for each of 3 looks (2 interim
looks and one final look) in the same plot (see Figure 10.4). The plot below shows the
Pocock, O’Brien-Fleming, Haybittle-Peto, and Wang-Tsiatis correction with Δ = 0.25. We
see that researchers can choose different approaches to spend their alpha level across looks.
Researchers can choose to spend their alpha conservatively (keeping most of the alpha for
the last look), or more liberally (spending more alpha at the earlier looks, which increases
the probability of stopping early for many true effect sizes).
291
