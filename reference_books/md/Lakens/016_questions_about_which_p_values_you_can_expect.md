# Using p-values to test a hypothesis > Test Yourself > Questions about which p-values you can expect

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 38-44. Cite as [Lakens/016_questions_about_which_p_values_you_can_expect.md p.N].

<!-- p.38 -->
Chapter 1. Using p-values to test a hypothesis
the main factors is the true mean difference. If we were Omniscient Jones, and we knew
the true mean difference (e.g., a difference between the two groups of 0.5 scale points),
we would know the statistical power of our test. The statistical power is the probability
that we will find a significant result, if the alternative model is true (i.e., if there is a true
effect). For example, reading the text in the left bar in the app, we see that with N = 50 per
group, an alpha level of 0.05, and a true mean difference of 0.5, the probability of finding
a significant result (or the statistical power) is 69.69%. If we were to observe a significant
effect in this scenario (e.g., p = 0.03) it is not true that there is a 97% probability that an exact
replication of the study (with the same sample size) would again yield a significant effect.
The probability that a study yields a significant effect when the alternative hypothesis is true
is determined by the statistical power — not by the p-value in a previous study.
What we can generally take away from this last misconception is the fact that the probability
of replication depends on the presence versus the absence of a true effect. In other words, as
stated above, if a true effect exists then the level of statistical power informs us about how
frequently we should observe a significant result (i.e., 80% power means we should observe
significant result 80% of the time). On the other hand, if the null hypothesis is true (e.g., the
effect is 0) then significant results will be observed only with a frequency approaching the
chosen alpha level in the long run (i.e., a 5% Type 1 error rate if an alpha of 0.05 is chosen).
Therefore, if the original study correctly observed an effect, the probability of a significant
result in a replication study is determined by the statistical power, and if the original study
correctly observed no significant effect, the probability of a significant effect in a replication
study is determined by the alpha level. In practice, many other factors determine whether an
effect will replicate. The only way to know if an effect will replicate, is to replicate it. If you
want to explore how difficult it is to predict whether findings in the literature will replicate
you can perform this test by 80.000 Hours.
1.8 Test Yourself
1.8.1 Questions about which p-values you can expect
Answer each question. Then click the ‘Show Answers’ button at the bottom of this set of
questions to check which questions you answered correctly.
Copy the code below to R and run the code. You can click the ‘clipboard’ icon on the top
right of the code section to copy all the code to your clipboard, so you can easily paste it into
R.
nsims <- 100000 # number of simulations
m <- 106 # mean sample
n <- 26 # set sample size
28

<!-- p.39 -->
1.8. Test Yourself
sd <- 15 # SD of the simulated data
p <- numeric(nsims) # set up empty vector
bars <- 20
for (i in 1:nsims) { # for each simulated experiment
x <- rnorm(n = n, mean = m, sd = sd)
z <- t.test(x, mu = 100) # perform the t-test
p[i] <- z$p.value # get the p-value
}
power <- round((sum(p < 0.05) / nsims), 2) # power
# Plot figure
hist(p,
breaks = bars, xlab = "p-values", ylab = "number of p-values\n",
axes = FALSE, main = paste("p-value distribution with",
round(power * 100, digits = 1), "% Power"),
col = "grey", xlim = c(0, 1), ylim = c(0, nsims))
axis(side = 1, at = seq(0, 1, 0.1), labels = seq(0, 1, 0.1))
axis(side = 2, at = seq(0, nsims, nsims / 4),
labels = seq(0, nsims, nsims / 4), las = 2)
abline(h = nsims / bars, col = "red", lty = 3)
p−value distribution with 50 % Power
p−values
p
0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
1
0
25000
50000
75000
1e+05
On the x-axis we see p-values from 0 to 1 in 20 bars, and on the y-axis we see how frequently
these p-values were observed. There is a horizontal red dotted line that indicates an alpha of
29

<!-- p.40 -->
Chapter 1. Using p-values to test a hypothesis
5% (located at a frequency of 100000*0.05 = 5000) – but you can ignore this line for now.
In the title of the graph, the statistical power that is achieved in the simulated studies is given
(assuming an alpha of 0.05): The studies have 50% power (with minor variations for each
simulation).
Q1: Since the statistical power is the probability of observing a statistically significant result
assuming there is a true effect, we can also see the power in the figure itself. Where?
• (A) We can calculate the number of p-values larger than 0.5, and divide them by the
number of simulations.
•
(B) We can calculate the number of p-values in the first bar (which contains all
'significant' p-values from 0.00 to 0.05) and divide the p-values in this bar by the
total number of simulations.
• (C) We can calculate the difference between p-values above 0.5 minus the p-values
below 0.5, and divide this number by the total number of simulations.
• (D) We can calculate the difference between p-values above 0.5 minus the p-values
below 0.05, and divide this number by the number of simulations.
Q2: Change the sample size on line 4 in the code from n <- 26 to n <- 51. Run the simulation
by selecting all lines and pressing CTRL+Enter. What is the power in the simulation now
that we have increased the sample size from 26 people to 51 people? Remember that
simulations can sometimes yield slightly varying answers, so choose the answer option
closest to the simulation results.
• (A) 55%
•
(B) 60%
• (C) 80%
• (D) 95%
Q3: If you look at the distribution of p-values, what do you notice?
• (A) The p-value distribution is exactly the same as with 50% power
•
(B) The p-value distribution is much steeper than with 50% power
• (C) The p-value distribution is much flatter than with 50% power
30

<!-- p.41 -->
1.8. Test Yourself
• (D) The p-value distribution is much more normally distributed than with 50%
power
Feel free to increase and decrease the sample size and see what happens if you run the
simulation. When you are done exploring, make sure that n <- 51 again in line 4 before you
continue.
Q4: What would happen when there were no true difference between our simulated samples
and the average score? In this situation, we have no probability to observe an effect, so you
might say we have ‘0 power’. Formally, power is not defined when there is no true effect.
However, we can casually refer to this as 0 power. Change the mean in the sample to 100
(i.e., set m <- 106 to m <- 100). There is now no difference between the mean in our sample,
and the population value we are testing against in the one-sample t-test. Run the script
again. What do you notice?
• (A) The p-value distribution is exactly the same as with 50% powe
•
(B) The p-value distribution is much steeper than with 50% power
• (C) The p-value distribution is basically completely flat (ignoring some minor
variation due to random noise in the simulation)
• (D) The p-value distribution is normally (i.e., bell-shaped) distributed
The question below builds on the simulation above where there was no true difference
between the groups.
Q5: Look at the leftmost bar in the plot produced for Q4, and look at the frequency of
p-values in this bar. What is the formal name for this bar?
• (A) The power (or true positives)
•
(B) The true negatives
• (C) The Type 1 error (or false positives)
• (D) The Type 2 error (or false negatives)
Let’s take a look at just the p-values below 0.05. Bear with me for the next few steps – it will
be worth it. Find the variable that determines how many bars there are, in the statement bars
<- 20 in line 8. Change it to bars <- 100. We will now get 1 bar for p-values between 0 and
0.01, one bar for p-values between 0.01 and 0.02, and 100 bars in total. The red dotted line
will now indicate the frequency of p-values when the null hypothesis is true, where every
31

<!-- p.42 -->
Chapter 1. Using p-values to test a hypothesis
bar contains 1% of the total number of p-values. We only want to look at p-values below
0.05, and we will cut off the plot at 0.05. Change xlim = c(0, 1) to xlim = c(0, 0.05). Instead
of seeing all p-values between 0 and 1, we will only see p-values between 0 and 0.05. Re-run
the simulation (still with m <- 100). We see the same uniform distribution, but now every
bar contains 1% of the p-values, so the p-value distribution is very flat (we will zoom in on
the y-axis later this assignment). The red line now clearly gives the frequency for each bar,
assuming the null hypothesis is true.
Change the mean in the simulation in line 3 to m <- 107 (remember, n is still 51). Re-run
the simulation. It’s clear we have very high power. Most p-values are in the left-most bar,
which contains all p-values between 0.00 and 0.01.
Q6: The plot from the last simulation tells you that we have approximately 90.5% power
(the number in your simulation might vary a bit due to random variation). This is the power
if we use an alpha of 5%. But we can also use an alpha of 1%. What is the statistical power we
have in the simulated studies when we would use an alpha of 1%, looking at the graph? Pick
the answer closest to the answer from your simulations. Note that you can also compute
the power for an alpha of 0.01 by changing p < 0.05 to p < 0.01 in line 15, just make sure to
set it back to 0.05 before your continue.
• (A) ~90%
•
(B) ~75%
• (C) ~50%
• (D) ~5%
To be able to look at the p-values around 0.03 and 0.04, we will zoom in on the y-axis as
well. In the part of the code where the plot is draw, change ylim = c(0, nSims) to ylim = c(0,
10000). Re-run the script.
Change the mean in the sample to 108 (m <- 108), and leave the sample size at 51. Run the
simulation. Look at how the distribution has changed compared to the graph above.
Look at the fifth bar from the left. This bar now contains all the p-values between 0.04 and
0.05. You will notice something peculiar. Remember that the red dotted line indicates the
frequency in each bar, assuming the null hypothesis is true. See how the bar with p-values
between 0.04 and 0.05 is lower than the red line. We have simulated studies with 96% power.
When power is very high, p-values between 0.04 and 0.05 are very rare – they occur less
than 1% of the time (most p-values are smaller than 0.01). When the null hypothesis is true,
p-values between 0.04 and 0.05 occur exactly 1% of the time (because p-values are uniformly
distributed). Now ask yourself: When you have very high power, and you observe a p-value
between 0.04 and 0.05, is it more likely that the null hypothesis is true, or that the alternative
hypothesis is true? Given that you are more likely to observe p-values between 0.04 and
32

<!-- p.43 -->
1.8. Test Yourself
0.05 when the null hypothesis is true, than when the alternative hypothesis is true, in such
a scenario, you should interpret a p-value significant with an alpha of 0.05 as more likely
when the null hypothesis is true than when the alternative hypothesis is true.
In our simulations, we know whether there is a true effect or not, but in the real world, you
don’t know. When you have very high power, use an alpha level of 0.05, and find a p-value
of p = .045, the data is surprising, assuming the null hypothesis is true, but it is even more
surprising, assuming the alternative hypothesis is true. This shows how a significant p-value
is not always evidence for the alternative hypothesis.
Q7: When you know you have very high (e.g., 98%) power for the smallest effect size you
care about, and you observe a p-value of 0.045, what is the correct conclusion?
• (A) The effect is significant, and provides strong support for the alternative
hypothesis.
•
(B) The effect is significant, but it is without any doubt a Type 1 error.
• (C) With high power, you should use an alpha level that is smaller than 0.05, and
therefore, this effect cannot be considered significant.
• (D) The effect is significant, but the data are more likely under the null hypothesis
than under the alternative hypothesis.
Q8: Play around with the sample size (n) and/or the mean (m) by changing the numerical
values (and thus, vary the statistical power in the simulated studies). Look at the simulation
result for the bar that contains p-values between 0.04 and 0.05. The red line indicates how
many p-values would be found in this bar if the null hypothesis was true (and is always at 1%).
At the very best, how much more likely is a p-value between 0.04 and 0.05 to come from a
p-value distribution representing a true effect, than it is to come from a p-value distribution
when there is no effect? You can answer this question by seeing how much higher the bar of
p-values between 0.04 and 0.05 can become. If at best the bar in the simulation is five times
as high at the red line (so the bar shows that 5% of p-values end up between 0.04 and 0.05,
while the red line remains at 1%), then at best p-values between 0.04 and 0.05 are five times
as likely when there is a true effect than when there is no true effect.
• (A) At best, p-values between 0.04 and 0.05 are equally likely under the alternative
hypothesis, and under the null hypothesis.
•
(B) At best, p-values between 0.04 and 0.05 are approximately 4 times more likely
under the alternative hypothesis, than under the null hypothesis.
33

<!-- p.44 -->
Chapter 1. Using p-values to test a hypothesis
• (C) At best, p-values between 0.04 and 0.05 are ~10 times more likely under the
alternative hypothesis, than under the null hypothesis.
• (D) At best, p-values between 0.04 and 0.05 are ~30 times more likely under the
alternative hypothesis, than under the null hypothesis.
For this reason, statisticians warn that p-values just below 0.05 (e.g., between 0.04 and 0.05)
are at the very best weak support for the alternative hypothesis. If you find p-values in this
range, consider replicating the study, or if that’s not possible, interpret the result at least a
bit cautiously. Of course, you can make a claim in a Neyman-Pearson approach that has at
most a 5% Type 1 error rate. The Lindley’s paradox therefore nicely illustrates the difference
between different philosophical approaches to statistical inferences.
1.8.2 Questions about p-value misconceptions
Answer each question. Then click the ‘Show Answers’ button at the bottom of this set of
questions to check which questions you answered correctly.
Q1: When the sample size in each group of an independent t-test is 50 observations (see
Figure 1.3), which statement is correct?
• (A) The mean of the differences you will observe between the two groups is always 0.
•
(B) The mean of the differences you will observe between the two groups is always
different from 0.
• (C) Observing a mean difference of +0.5 or -0.5 is considered surprising, assuming
the null hypothesis is true.
• (D) Observing a mean difference of +0.1 or -0.1 is considered surprising, assuming
the null hypothesis is true.
Q2: In what sense are the null models in Figure 1.3 and Figure 1.4 similar, and in what
sense are they different? Note that these plots do not contain t-values, but you need to infer
what the t-values are for these distributions.
• (A) In both cases, the distributions are centered on zero, and the critical t-value
is between 1.96 and 2 (for a two-sided test, depending on the sample size).
But the larger the sample size, the closer to 0 the mean differences fall that are
considered ‘surprising’.
34
