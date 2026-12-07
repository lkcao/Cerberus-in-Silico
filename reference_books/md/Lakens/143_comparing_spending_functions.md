# Sequential Analysis > Comparing Spending Functions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 301-303. Cite as [Lakens/143_comparing_spending_functions.md p.N].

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

<!-- p.302 -->
Chapter 10. Sequential Analysis
qnorm(1 −0.025) = 1.96
qnorm(1 −0.025) = 1.96
−2
0
2
0.333
0.667
1.000
0.333
0.667
1.000
0.333
0.667
1.000
0.333
0.667
1.000
Information Rate
Critical Value
Type of design
HP
OF
P
WT
Boundaries
Figure 10.4: Four different spending functions for 3 looks: O’Brien-Fleming (OF), Pocock
(P), Haybittle-Peto (HP), Wang-Tsiatis (WT).
We can see that the O’Brien and Fleming correction is much more conservative at the first
look but is close to the uncorrected critical value of 1.96 at the last look (the black dashed
line - for two-sided tests all critical values are mirrored in the negative direction): 3.471,
2.454, and 2.004. The Pocock correction has the same critical value at each look (2.289,
2.289, and 2.289). The Haybittle and Peto correction has the same critical value at each look
but the last (3, 3, and 1.975). With the Wang and Tsiatis correction, critical values decrease
with each look (2.741, 2.305, and 2.083).
Being conservative during early looks is sensible if you mainly want to monitor the results
for unexpected developments. A Pocock correction is more useful when there is substantial
uncertainty both in whether an effect is present and how large the effect size is, as it gives
a higher probability of stopping the experiment early if the effects are large. Because the
statistical power of a test depends on the alpha level, lowering the alpha level at the final look
means that the statistical power is lower compared to a fixed design, and that to achieve a
desired power, the sample size of a study needs to be increased to maintain the same statistical
power at the last look. This increase in sample size can be compensated by stopping data
collectionearly, inwhichcaseasequentialdesignismoreefficientthanafixeddesign. Because
the alpha at the last look for O’Brien-Fleming or Haybittle-Peto designs are very similar to
the statistical power for a fixed design with only one look, the required sample size is also
very similar. The Pocock correction requires a larger increase in the maximum sample size
to achieve the desired power compared to a fixed design.
292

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
