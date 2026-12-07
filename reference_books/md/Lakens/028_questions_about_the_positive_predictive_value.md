# Error control > Test Yourself > Questions about the positive predictive value

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 71-73. Cite as [Lakens/028_questions_about_the_positive_predictive_value.md p.N].

<!-- p.71 -->
2.8. Test Yourself
0.05, observed effect sizes smaller than d = 0.4 will not be statistically significant. The critical
effect size is independent of the true effect size (you can change d = 0.5 to any other value).
If there is a true effect, these outcomes will be Type 2 errors, illustrated by the blue shaded
area. The remainder of the curve reflects true positives, when there is a true effect, and the
observed effect sizes are statistically significant. The power of the test is the proportion of
the distribution on the right that is larger than the critical value.
An interactive Cohen’s d distribution calculator is available in the online version of this book.
The issue of Type 2 error control will be discussed in more detail in Chapter 8 on sample size
justification. Even though the topic of Type 2 error control is only briefly discussed here, it
is at least as important as Type 1 error control. An informative study should have a high
probability of observing an effect if there is an effect. Indeed, the default recommendation
to aim for 80% power leaves a surprisingly large (20%) probability of a Type 2 error. If a
researcher only cares about not making a decision error, but the researcher does not care
about whether this decision error is a false positive or a false negative, an argument could be
made that Type 1 and Type 2 errors are weighed equally. Therefore, desiging a study with
balanced error rates (e.g., a 5% Type 1 error rate and 95% power) would make sense.
2.8 Test Yourself
2.8.1 Questions about the positive predictive value
Q1: In the example at the start of this chapter, we saw that we can control the Type 1 error
rate at 5% by using an alpha of 0.05. Still, when there is a 50% probability that 𝐻0 is true,
the proportion of false positives for all experiments performed turns out to be much lower,
namely 2.5%, or 0.025. Why?
• (A) The proportion of false positives for all experiments we have performed is a
variable with a distribution around the true error rate – sometimes it’s higher,
sometimes it’s lower, due to random variation.
•
(B) The proportion of false positives for all experiments we have performed is only
5% when 𝐻0 is true for all 200 studies.
• (C) The proportion of false positives for all experiments we have performed is
only 5% when you have 50% power – if power increases above 50%, the pro-
portion of false positives for all experiments we have performed becomes smaller.
• (D) The proportion of false positives for all experiments we have performed is only
5% when you have 100% power, and it becomes smaller if power is lower than
100%.
61

<!-- p.72 -->
Chapter 2. Error control
Q2: What will make the biggest difference in improving the probability that you will find a
true positive? Check your answer by shifting the sliders in the interactive calculator in the
chapter above.
• (A) Increase the % of a-priori true hypotheses
•
(B) Decrease the % of a-priori true hypotheses
• (C) Increase the alpha level
• (D) Decrease the alpha level
•
(E) Increase the power
•
(F) Decrease the power
Increasing the power requires bigger sample sizes, or studying larger effects. Increasing the %
of a-priori true hypotheses can be done by making better predictions – for example building
on reliable findings, and relying on strong theories. These are useful recommendations if
you want to increase the probability of performing studies where you find a statistically
significant result.
Q3: Set the “% of a priori true hypotheses” slider to 50%. Leave the ‘𝛼level’ slider at 5%.
Leave the ‘% of p-hacked studies’ slider at 0. The title of Ioannidis’ paper is ‘Why most
published research findings are false’. One reason might be that studies often have low
power. At which value for power is the PPV 50%? In other words, at which level of power
is a significant result just as likely to be true, as that it is false?
• (A) 80%
•
(B) 50%
• (C) 20%
• (D) 5%
It seems that low power alone is not the best explanation for why most published findings
might be false, as it is unlikely that power is low enough in the scientific literature. Ioannidis
(2005) discusses some scenarios under which it becomes likely that most published research
findings are false. Some of these assume that ‘p-hacked studies’, or studies that show a
significant result due to bias, enter the literature. There are good reasons to believe this
happens, as we discussed in this chapter. In the ‘presets by Ioannidis’ dropdown menu, you
62

<!-- p.73 -->
2.8. Test Yourself
can select some of these situations. Explore all of them, and pay close attention to the ones
where the PPV is smaller than 50%.
Q4: In general, when are most published findings false? Interpret ‘low’ and ‘high’ in the
answer options below in relation to the values in the first example in this chapter of 50%
probability 𝐻1 is true, 5% alpha, 80% power, and 0% bias.
• (A) When the probability of examining a true hypothesis is low, combined with
either low power or substantial bias (e.g., p-hacking).
•
(B) When the probability of examining a true hypothesis is high, combined with
either low power or substantial bias (e.g., p-hacking).
• (C) When the alpha level is high, combined with either low power or substantial
bias (e.g., p-hacking).
• (D) When power is low and p-hacking is high (regardless of the % of true hypotheses
one examines).
Q5: Set the “% of a priori true hypotheses” slider to 0%. Set the “% of p-hacked studies” slider
to 0%. Set the “𝛼level” slider to 5%. Play around with the power slider. Which statement is
true? Without p-hacking, when the alpha level is 5%, and when 0% of the hypotheses are
true,
• (A) the proportion of false positives for all experiments we have performed is 100%.
•
(B) the PPV depends on the power of the studies.
• (C) regardless of the power, the PPV equals the proportion of false positives for all
experiments we have performed.
• (D) regardless of the power, the proportion of false positives for all experiments we
haveperformedis5%, andthePPVis0%(allsignificantresultsarefalsepositives).
2.8.2 Questions about optional stopping
For Questions 1 to 4, use the script below:
n <- 200 # total number of datapoints (per condition) after initial 10
d <- 0.0 # effect size d
p <- numeric(n) # store p-values
63
