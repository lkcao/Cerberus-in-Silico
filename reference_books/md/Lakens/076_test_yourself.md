# Effect Sizes > Test Yourself

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 171-176. Cite as [Lakens/076_test_yourself.md p.N].

<!-- p.171 -->
6.10. The Minimal Statistically Detectable Effect
Figure 6.10: The critical correlation of a test based on a total sample size of 30 and alpha =
0.05 calculated in G*Power.
It is important to realize that due to random variation each study has a probability to yield
effects larger than the critical effect size, even if the true effect size is small (or even when the
true effect size is 0, in which case each significant effect is a Type I error). At the same time,
researchers often do not want to perform an experiment where effects they are interested in
can not even become statistically significant, which is why it can be useful to compute the
minimal statistically significant effect as part of a sample size justification.
161

<!-- p.172 -->
Chapter 6. Effect Sizes
6.11 Test Yourself
Q1: One of the largest effect sizes in the meta-meta analysis by Richard and colleagues from
2003 is that people are likely to perform an action if they feel positively about the action
and believe it is common. Such an effect is (with all due respect to all of the researchers
who contributed to this meta-analysis) somewhat trivial. Even so, the correlation was r
= .66, which equals a Cohen’s d of 1.76. What, according to the online app at https:
//rpsychologist.com/cohend/, is the probability of superiority for an effect of this size?
• (A) 70.5%
•
(B) 88.1%
• (C) 89.3%
• (D) 92.1%
Q2: Cohen’s d is to ______ as eta-squared is to ________
• (A) r; epsilon-squared
•
(B) Hedges’ g; omega-squared
• (C) Cohen’s 𝑑𝑠; generalized eta-squared
Q3: A correlation of r = 1.2 is:
• (A) Impossible
•
(B) Implausibly large for an effect size in the social sciences
• (C) In line with the median effect size in psychology
Q4: Let’s assume the difference between two means we observe is 1, and the pooled standard
deviation is also 1. If we simulate a large number of studies with those values, what, on
average, happens to the t-value and Cohen’s d, as a function of the sample size in these
simulations?
• (A) Given the mean difference and standard deviation, as the sample size becomes
bigger, the t-value become larger, and Cohen’s d becomes larger.
162

<!-- p.173 -->
6.11. Test Yourself
•
(B) Given the mean difference and standard deviation, as the sample size becomes
bigger, the t-value gets closer to the true value, and Cohen’s d becomes larger.
• (C) Given the mean difference and standard deviation, as the sample size becomes
bigger, the t-value become larger, and Cohen’s d gets closer to the true value.
• (D) Given the mean difference and standard deviation, as the sample size becomes
bigger, the t-value gets closer to the true value, and Cohen’s d gets closer to the
true value.
Q5: Go to http://rpsychologist.com/d3/correlation/ to look at a good visualization of
the proportion of variance that is explained by group membership, and the relationship
between r and 𝑟2. Look at the scatterplot and the shared variance for an effect size of r = .21
(Richard et al., 2003). Given that r = 0.21 was their estimate of the median effect size in
psychological research (not corrected for bias), how much variance in the data do variables
in psychology on average explain?
• (A) 2%
•
(B) 21%
• (C) 4%
• (D) 44%
Q6: By default, the sample size for the online correlation visualization linked to above is 50.
Click on the cogwheel to access the settings, change the sample size to 500, and click the
button ‘New Sample’. What happens?
• (A) The proportion of explained variance is 5 times as large.
•
(B) The proportion of explained variance is 5 times as small.
• (C) The proportion of explained variance is 52 times as large.
• (D) The proportion of explained variance stays the same.
Q7: In an old paper you find a statistical result reported as t(36) = 2.14, p < 0.05 for
an independent t-test without a reported effect size. Using the online MOTE app https:
//doomlab.shinyapps.io/mote/ (choose “Independent t -t” from the Mean Differences
dropdown menu) or the MOTE R function d.ind.t.t, what is the Cohen’s d effect size
163

<!-- p.174 -->
Chapter 6. Effect Sizes
for this effect, given 38 participants (e.g., 19 in each group, leading to N – 2 = 36 degrees of
freedom) and an alpha level of 0.05?
• (A) d = 0.38
•
(B) d = 0.41
• (C) d = 0.71
• (D) d = 0.75
Q8: In an old paper you find a statistical result from a 2x3 between-subjects ANOVA re-
ported as F(2, 122) = 4.13, p < 0.05, without a reported effect size. Using the online MOTE
app https://doomlab.shinyapps.io/mote/ (choose Eta – F from the Variance Overlap drop-
down menu) or the MOTE R function eta.F, what is the effect size expressed as partial
eta-squared?
• (A) 𝜂2
𝑝= 0.06
•
(B) 𝜂2
𝑝= 1.00
• (C) 𝜂2
𝑝= 0.032
• (D) 𝜂2
𝑝= 0.049
Q9: You realize that computing omega-squared corrects for some of the bias in eta-squared.
For the old paper with F(2, 122) = 4.13, p < 0.05, and using the online MOTE app https:
//doomlab.shinyapps.io/mote/ (choose Omega – F from the Variance Overlap dropdown
menu) or the MOTE R function omega.F, what is the effect size in partial omega-squared?
HINT: The total sample size is the 𝑑𝑓𝑒𝑟𝑟𝑜𝑟+ 𝑘, where k is the number of groups (which is 6
for the 2x3 ANOVA).
• (A) 𝜂2
𝑝= 0.05
•
(B) 𝜂2
𝑝= 0.75
• (C) 𝜂2
𝑝= 0.032
• (D) 𝜂2
𝑝= 0.024
Q10: Several times in this chapter the effect size Cohen’s d was converted to r, or vice versa.
We can use the effectsize R package (that can also be used to compute effect sizes when you
164

<!-- p.175 -->
6.11. Test Yourself
analyze your data in R) to convert the median r = 0.21 observed in Richard and colleagues’
meta-meta-analysis to d: effectsize::r_to_d(0.21) which (assuming equal sample sizes
per condition) yields d = 0.43 (the conversion assumes equal sample sizes in each group).
Which Cohen’s d corresponds to a r = 0.1?
• (A) d = 0.05
•
(B) d = 0.10
• (C) d = 0.20
• (D) d = 0.30
Q11: It can be useful to convert effect sizes to r when performing a meta-analysis where not
all effect sizes that are included are based on mean differences. Using the d_to_r() function
in the effectsize package, what does a d = 0.8 correspond to (again assuming equal sample
sizes per condition)?
• (A) r = 0.30
•
(B) r = 0.37
• (C) r = 0.50
• (D) r = 0.57
Q12: From questions 10 and 11 you might have noticed something peculiar. The bench-
marks typically used for ‘small’, ‘medium’, and ‘large’ effects for Cohen’s d are d = 0.2, d =
0.5, and d = 0.8, and for a correlation are r = 0.1, r = 0.3, and r = 0.5. Using the d_to_r()
function in the effectsize package, check to see whether the benchmark for a ‘large’ effect
size correspond between d and r.
As McGrath & Meyer (2006) write: “Many users of Cohen’s (1988) benchmarks seem
unaware that those for the correlation coefficient and d are not strictly equivalent, because
Cohen’s generally cited benchmarks for the correlation were intended for the infrequently
used biserial correlation rather than for the point biserial.”
Download the paper by McGrath and Meyer, 2006 (you can find links to the pdf here), and
on page 390, right column, read which solution the authors prefer.
• (A) Think carefully about the limitations of using benchmarks.
•
(B) Just stop using these silly benchmarks.
165

<!-- p.176 -->
Chapter 6. Effect Sizes
• (C) The benchmarks for d would need to be changed to 0.20, 0.67, and 1.15
• (D) The benchmarks for correlations r would need to be changed to .10, .24, and .37
6.11.1 Open Questions
1. What is the difference between standardized and unstandardized effect sizes?
2. Give a definition of an ‘effect size’.
3. What are some of the main uses of effect sizes?
4. How can effect sizes improve statistical inferences, beyond looking at the p-value?
5. What is the effect size r, and which values can it take?
6. What is the effect size d, and which values can it take?
7. What are the unbiased effect sizes that correspond to d and eta-squared called?
8. Give an example when small effects are meaningless, and when they are not.
9. Researchers often use Cohen’s (1988) benchmarks to interpret effect sizes. Why is
this not best practice?
10. What is the difference between ordinal and disordinal interaction effects? And if the
means across different conditions are either 0 or 1 on a scale, which type of interaction
will have a larger effect size?
166
