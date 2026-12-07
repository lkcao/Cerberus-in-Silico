# Error control > Optional stopping

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 61-64. Cite as [Lakens/023_optional_stopping.md p.N].

<!-- p.61 -->
2.4. Optional stopping
Figure 2.4: Plot of publications using CRTT (blue) and unique quantifications of the
measure (red). Figure from FlexibleMeasures.com by Malte Elson.
2.4 Optional stopping
Figure 2.5: Screenshot a scientific paper explicitly admitting to using optional stopping.
One practice that inflates the Type 1 error rate is known as optional stopping. In optional
stopping a researcher repeatedly analyzes the data, continues the data collection when the
test result is not statistically significant, but stops when a significant effect is observed. The
quote from a published article in Figure 2.5 is an example where researchers transparently
report they used optional stopping, but more commonly people do not disclose the use of
optional stopping in their methods sections. In recent years, many researchers have learned
that optional stopping is problematic. This has led some to the general idea that you should
never collect data, look at whether the results are significant, and stop data collection when
the result is significant, or if not, continue data collection. That is not the correct conclusion,
and is an example of becoming too inflexible. The correct approach — to collect data in
batches, called sequential analysis — has been extensively developed by statisticians, and
is used in many medical trials. We discuss sequential analyses in Chapter 10. The main
lesson is that certain research practices can increase the flexibility and efficiency of studies
you perform, when done right, but the same practices can inflate the Type 1 error rate when
done wrong. Let’s therefore try to get a better understanding of when and how we risk
inflating our Type 1 error rate with optional stopping, and how to do this correctly using
sequential analysis.
Using the interactive app below, you can simulate an ongoing data collection. After 10
participants in each condition, a p-value is calculated by performing an independent t-test,
51

<!-- p.62 -->
Chapter 2. Error control
and this t-test is then repeated after every additional participant that is collected. Then, all
these p-values are plotted as a function of the increasing sample size. Click the ‘simulate’
button and explore which patterns you can expect if you would continuously analyze the
data as it comes in, even if there is no true effect.
An interactive version of this simulation is available in the online edition of this textbook.
For example, in Figure 2.6 you see the p-value plotted on the y-axis (from 0 to 1) and the
sample size plotted on the x-axis (from 0 to 200). For this simulation, the true effect size
was d = 0, meaning there is no true effect. We can thus only observe true negatives or false
positives. As the sample size increases, the p-value slowly moves up and down (remember
from the Chapter 1 on p-values that when there is no true effect, p-values are uniformly
distributed). In Figure 2.6 the p-value drops below the grey line (indicating an alpha level
0.05) after collecting 83 participants in each condition, only to drift back upwards to larger
p-values. From this figure, it becomes clear that the more often we look at the data, and the
larger the total sample size, the higher the probability that one of the analyses will yield a p
< 𝛼. If resources are infinite, the Type 1 error rate will be 1, and a researcher can always find
a significant result through optional stopping.
Figure 2.6: Simulated p-values for each additional observation when the null is true.
When there is a true effect, we see that p-values also vary, but they will eventually drop below
the alpha level. We just do not know exactly when this will happen due to sampling error.
When we perform an a-priori power analysis, we can compute the probability that looking at
a specific sample size will yield a significant p-value. In Figure 2.7 we see the same simulation,
but now when there is a true but small effect of d = 0.3. With 200 observations per condition,
52

<!-- p.63 -->
2.4. Optional stopping
a sensitivity power analysis reveals that we have 85% power. If we were to analyze the data at
an interim analysis (e.g., after 150 observations) we would often already find a statistically
significant effect (as we would have 74% power). This illustrates a benefit of sequential
analyses, where we control error rates, but can stop early at an interim analysis. Sequential
analyses are especially useful in large or expensive studies where there is uncertainty about
the true effect size.
Figure 2.7: Simulated p-values for each additional observation when d = 0.3.
Let’s more formally examine the inflation of the Type 1 error rate through optional stopping
in a simulation study. The interactive app below runs this simulation directly in your
browser. For each simulated study — all conducted under H₀ with no true effect — data
are collected up to N observations per group and a two-sample t-test is performed at each of
the k interim looks. The histogram shows the distribution of reported p-values (the first
significant result, or the final look’s p-value if none were significant), and the red dotted line
marks where bars would fall if p-values were uniformly distributed.
An interactive optional stopping simulation is available in the online version of this book.
In the app, you can set the most important parameters: the maximum sample size per
condition (N), the number of looks (k), the alpha level, and the number of simulations. At
most you can look after every participant (e.g., with 100 participants you can look up to 98
times, because a t-test requires more than 2 observations per group). Since you can only
make a Type 1 error when there is no true effect, the effect size is set to 0 in all simulations.
When you perform only a single test, the Type 1 error rate is the probability of finding a
p-value lower than your alpha level, when there is no effect. In an optional stopping scenario
53

<!-- p.64 -->
Chapter 2. Error control
where you look at the data twice, the Type 1 error rate is the probability of finding a p-value
lower than your alpha level at the first look, plus the probability of not finding a p-value
lower than your alpha level at the first look, but finding a p-value lower than your alpha
level at the second look. This is a conditional probability, which makes error control a little
bit more complex than when multiple looks are completely independent.
So how much does optional stopping inflate the Type 1 error rate? And which p-values can
we expect under optional stopping?
Start by running the simulation with the default values (N = 100, 5 looks, α = 0.05, 50,000
simulations). The per-look Type I error rates are shown below the histogram.
We see 100 bars, one for each percentile (so one for all p-values between 0.00 and 0.01, one
for p-values between 0.01 and 0.02, etc.). There is a horizontal line that indicates where all
p-values would fall, if they were uniformly distributed (as they should be when there is no
true effect, as explained in Chapter 1 on p-values).
The distribution of p-values is peculiar. We see that compared to a uniform distributions,
a bunch of results just above the alpha threshold of 0.05 are missing, and they seem to
have been pulled just below 0.05, where there is a much higher frequency of outcomes
compared to when data is not analyzed multiple times as it comes in. Notice how relatively
high p-values (e.g., p = 0.04) are more common than lower p-values (e.g., 0.01). We will see
in Chapter 12 on bias detection that statistical techniques such as p-curve analysis can pick
up on this pattern.
When using an alpha level of 5% with 5 looks at the data, the overall Type 1 error rate has
inflated to 14%. If we lower the alpha level at each interim analysis, the overall Type 1 error
rate can be controlled. The shape of the p-value distribution will still look peculiar, but
the total number of significant test results will be controlled at the desired alpha level. The
well-known Bonferroni correction (i.e., controlling the Type 1 error rate by setting the
alpha level to 𝛼divided by the number of looks), but the Pocock correction is slightly more
efficient. For more information on how to perform interim analyses while controlling error
rates, see Chapter 10 on sequential analysis.
2.5 Justifying Error Rates
If we reject 𝐻0 , we may reject it when it is true; if we accept 𝐻0 , we may
be accepting it when it is false, that is to say, when really some alternative
𝐻𝑡is true. These two sources of error can rarely be eliminated completely;
in some cases it will be more important to avoid the first, in others the
second. We are reminded of the old problem considered by Laplace of
54
