# Effect Sizes > Standardised Mean Differences

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 150-155. Cite as [Lakens/069_standardised_mean_differences.md p.N].

<!-- p.150 -->
Chapter 6. Effect Sizes
course of the day. If mental depletion actually has such a huge real-life impact, society would
basically fall into complete chaos just before lunch break every day. Or at the very least, our
society would have organized itself around this incredibly strong effect of mental depletion.
Just like manufacturers take size differences between men and women into account when
producing items such as golf clubs or watches, we would stop teaching in the time before
lunch, doctors would not schedule surgery, and driving before lunch would be illegal. If
a psychological effect is this big, we don’t need to discover it and publish it in a scientific
journal - you would already know it exists.
We can look at a meta-meta-analysis (a paper that meta-analyzes a large number of meta-
analyses in the literature) by Richard, Bond, & Stokes-Zoota (2003) to see which effect
sizes in law psychology are close to a Cohen’s d of 2. They report two meta-analyzed effects
that are slightly smaller. The first is the effect that a jury’s final verdict is likely to be the
verdict a majority initially favored, which 13 studies show has an effect size of r = .63, or d
= 1.62. The second is that when a jury is initially split on a verdict, its final verdict is likely
to be lenient, which 13 studies show to have an effect size of r = .63 as well. In their entire
database, some effect sizes that come close to d = 2 are the finding that personality traits are
stable over time (r = .66, d = 1.76), people who deviate from a group are rejected from that
group (r = .6, d = 1.5), or that leaders have charisma (r = .62, d = 1.58). You might notice
the almost tautological nature of these effects. And that is, supposedly, the effect size that
the passing of time (and subsequently eating lunch) has on parole hearing sentencings.
We see how examining the size of an effect can lead us to identify findings that cannot be
caused by their proposed mechanisms. The effect reported in the hungry judges study must
therefore be due to a confound. Indeed, such confounds have been identified, as it turns
out the ordering of the cases is not random, and it is likely the cases that deserve parole are
handled first, and the cases that do not deserve parole are handled later (Chatziathanasiou,
2022; Weinshall-Margel & Shapard, 2011). An additional use of effect sizes is to identify
effect sizes that are too large to be plausible. Hilgard (2021) proposes to build in ‘maximum
positive controls’, experimental conditions that show the largest possible effect in order to
quantify the upper limit on plausible effect size measures.
6.4 Standardised Mean Differences
Conceptually, the d family effect sizes are based on a comparison between the difference
between the observations, divided by the standard deviation of these observations. This
means that a Cohen’s d = 1 means the standardized difference between two groups equals
one standard deviation. The size of the effect in the Facebook study above was quantified
with Cohen’s d. Cohen’s d (the d is always italicized) is used to describe the standardized
mean difference of an effect. This value can be used to compare effects across studies, even
when the dependent variables are measured with different scales, for example when one
study uses 7-point scales to measure the dependent variable, while the other study uses
a 9-point scale. We can even compare effect sizes across completely different measures of
140

<!-- p.151 -->
6.4. Standardised Mean Differences
the same construct, for example when one study uses a self-report measure, and another
study uses a physiological measure. Although we can compare effect sizes across different
measurements, this does not mean they are comparable, as we will discuss in more detail in
the section on heterogeneity in the chapter on meta-analysis.
Cohen’s d ranges from minus infinity to infinity (although in practice, the mean difference
in the positive or negative direction that can be observed will never be infinite), with the
value of 0 indicating that there is no effect. Cohen (1988) uses subscripts to distinguish
different versions of d, a practice I will follow because it prevents confusion (without any
specification, the term ‘Cohen’s d’ denotes the entire family of effect sizes). Cohen refers
to the standardized mean difference between two groups of independent observations
for the sample as 𝑑𝑠. Before we get into the statistical details, let’s first visualize what a
Cohen’s d of 0.001 (as was found in the Facebook study) means. We will use a visualization
from http://rpsychologist.com/d3/cohend/, a website made by Kristoffer Magnusson, that
allows you to visualize the differences between two measurements (such as the increase
in negative words used by the Facebook user when the number of positive words on the
timeline was reduced). The visualization actually shows two distributions, one dark blue
and one light blue, but they overlap so much that the tiny difference in distributions is not
visible (click the settings button to change the slider settings, and set the step size to 0.001
to reproduce the figure below in the online app).
Figure 6.2: A visualization of 2 groups (although the difference is hardly visible) representing
d = 0.001.
The four numbers below the distribution express the effect size in different ways to facilitate
the interpretation. For example, the probability of superiority expresses the probability
141

<!-- p.152 -->
Chapter 6. Effect Sizes
that a randomly picked observation from one group will have a larger score than a randomly
picked observation from the other group. Because the effect is so small, this probability
is 50.03% - which means that people in the experimental write almost the same number
of positive or negative words as people in the control condition. The number needed to
treat index illustrates that in the Facebook study a person needs to type 3,570 words before
we will observe one additional negative word, compared to the control condition. This is
based on the default setting of the app, where the CER (control event rate, or the number
of observations in the control condition that experience an event) is set to 20%. If we set the
CER to 2% (rounded from the observed rate of negative words of 1.6%) the number needed
to treat becomes 20632. I don’t know how often you type this many words on Facebook,
but I think we can agree that this effect is not noticeable on an individual level.
To understand how Cohen’s d for two independent groups is calculated, let’s first look at
the formula for the t-statistic:
𝑡=
𝑀1−𝑀2
𝑆𝐷𝑝𝑜𝑜𝑙𝑒𝑑× √
1
𝑛1 +
1
𝑛2
Here 𝑀1−𝑀2 is the difference between the means, and SDpooled is the pooled standard
deviation (Lakens, 2013), and n1 and n2 are the sample sizes of the two groups that are
being compared. The t-value is used to determine whether the difference between two
groups in a t-test is statistically significant (as explained in the chapter on p-values. The
formula for Cohen’s d is very similar:
𝑑𝑠= 𝑀1−𝑀2
𝑆𝐷𝑝𝑜𝑜𝑙𝑒𝑑
As you can see, the sample size in each group (𝑛1 and 𝑛2) is part of the formula for a t-value,
but it is not part of the formula for Cohen’s d (the pooled standard deviation is computed by
weighing the standard deviation in each group by the sample size, but it cancels out if groups
are of equal size). This distinction is useful to know, because it tells us that the t-value (and
consequently, the p-value) is a function of the sample size, but Cohen’s d is independent
of the sample size. If there is a true effect (i.e., a non-zero effect size in the population) the
t-value for a null hypothesis test against an effect of zero will on average become larger (and
the p-value will become smaller) as the sample size increases. The effect size, however, will
not increase or decrease, but will become more accurate, as the standard error decreases as
the sample size increases. This is also the reason why p-values cannot be used to make a
statement about whether an effect is practically significant, and effect size estimates are
often such an important complement to p-values when making statistical inferences.
You can calculate Cohen’s d for independent groups from the independent samples t-value
(which can often be convenient when the results section of the paper you are reading does
not report effect sizes):
142

<!-- p.153 -->
6.4. Standardised Mean Differences
𝑑𝑠= 𝑡⨯√
1
𝑛1
+ 1
𝑛2
A d of 0.001 is an extremely tiny effect, so let’s explore an effect size that is a bit more represen-
tative of what you would read in the literature. In the meta-meta-analysis mentioned earlier,
the median effect size in published studies included in meta-analyses in the psychological
literature is d = 0.43 (Richard et al., 2003). To get a feeling for this effect size, let’s use the
online app and set the effect size to d = 0.43.
Figure 6.3: A visualization of 2 groups representing d = 0.43.
One example of a meta-analytic effect size in the meta-meta-analysis that is exactly 𝑑𝑠= 0.43
is the finding that people in a group work less hard to achieve a goal than people who work
individually, a phenomenon called social loafing. This is an effect that is large enough that
we notice it in daily life. Yet, if we look at the overlap in the two distributions, we see that
the amount of effort that people put in overlaps considerably between the two conditions
(in the case of social loafing, working individually versus working in a group). We see in
Figure 6.3 that the probability of superiority, or the probability that if we randomly
draw one person from the group condition and one person from the individual condition,
the person working in a group puts in less effort, is only 61.9%. This interpretation of
differences between groups is also called the common language effect size (McGraw &
Wong, 1992).
143

<!-- p.154 -->
Chapter 6. Effect Sizes
Figure 6.4: A vizualization of 2 groups representing d = 2.
Based on this data, the difference between the height of 21-year old men and women in
The Netherlands is approximately 13 centimeters (in an unstandardized effect size), or a
standardized effect size of 𝑑𝑠= 2. If I pick a random man and a random woman walking
down the street in my hometown of Rotterdam, how likely is it that the man will be taller
than the woman? We see this is quite likely, with a probability of superiority of 92.1%. But
even with such a huge effect, there is still considerable overlap in the two distributions. If
we conclude that the height of people in one group is greater than the height of people in
another group, this does not mean that everyone in one group is taller than everyone in the
other group.
Sometimes when you try to explain scientific findings at a birthday party, a skeptical aunt
or uncle might remark ‘well I don’t believe that is true because I never experience this’.
With probabilistic observations, there is a distribution of observed effects. In the example
about social loafing, on average people put in less effort to achieve a goal when working
in a group than working by themselves. For any individual in the population, the effect
might be larger, smaller, absent, or even in the opposite direction. If your skeptical aunt or
uncle never experiences a particular phenomenon, this does not contradict the claim that
the effect exists on average in the population. Indeed, it is even expected that there will be
no effect for some people in the population, at least some of the time. Although there might
be some exceptions (e.g., almost every individual will experience the Stroop effect), many
effects are smaller, or have sufficient variation, such that the effect is not present for every
single individual in the population.
Conceptually, calculating Cohen’s d for within-subjects comparisons is based on the same
idea as for independent groups, where the differences between two observations are divided
144

<!-- p.155 -->
6.5. Interpreting effect sizes
by the standard deviation within the groups of observations. However, in the case of
correlated samples the most common standardizer is the standard deviation of the difference
scores. Testing whether two correlated means are significantly different from each other with
a paired samples t-test is the same as testing whether the difference scores of the correlated
means is significantly different from 0 in a one-sample t-test. Similarly, calculating the
effect size for the difference between two correlated means is similar to the effect size that is
calculated for a one sample t-test. The standardized mean difference effect size for within-
subjects designs is referred to as Cohen’s 𝑑𝑧, where the z alludes to the fact that the unit of
analysis is no longer x or y, but their difference, z, and can be calculated with:
𝑑𝑧=
𝑀𝑑𝑖𝑓
√
∑(𝑋𝑑𝑖𝑓−𝑀𝑑𝑖𝑓)2
𝑁−1
The effect size estimate Cohen’s 𝑑𝑧can also be calculated directly from the t-value and the
number of participants using the formula:
𝑑𝑧=
𝑡
√𝑛
Given the direct relationship between the t-value of a paired-samples t-test and Cohen’s 𝑑𝑧,
it is not surprising that software that performs power analyses for within-subjects designs
(e.g., G*Power) relies on Cohen’s 𝑑𝑧as input.
Maxwell & Delaney (2004) remark: ‘a major goal of developing effect size measures is
to provide a standard metric that meta-analysts and others can interpret across studies
that vary in their dependent variables as well as types of designs.’ Because Cohen’s 𝑑𝑧
takes the correlation between the dependent measures into account, it cannot be directly
compared with Cohen’s 𝑑𝑠. Some researchers prefer to use the average standard deviation of
both groups of observations as a standardizer (which ignores the correlation between the
observations), because this allows for a more direct comparison with Cohen’s 𝑑𝑠. This effect
size is referred to as Cohen’s 𝑑𝑎𝑣(Cumming, 2013), and is simply:
𝑑𝑎𝑣=
𝑀𝑑𝑖𝑓
𝑆𝐷1+𝑆𝐷2
2
6.5 Interpreting effect sizes
A commonly used interpretation of Cohen’s d is to refer to effect sizes as small (d = 0.2),
medium (d = 0.5), and large (d = 0.8) based on benchmarks suggested by Cohen (1988).
However, these values are arbitrary and should not be used. In practice, you will only see
them used in a form of circular reasoning: The effect is small, because it is d = 0.2, and d =
0.2 is small. We see that using the benchmarks adds nothing, beyond covering up the fact
145
