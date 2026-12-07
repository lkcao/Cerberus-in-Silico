# Error control > Test Yourself > Questions about optional stopping

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 73-79. Cite as [Lakens/029_questions_about_optional_stopping.md p.N].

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

<!-- p.74 -->
Chapter 2. Error control
x <- numeric(n) # store x-values
y <- numeric(n) # store y-values
n <- n + 10 # add 10 to number of datapoints
for (i in 10:n) { # for each simulated participants after the first 10
x[i] <- rnorm(n = 1, mean = 0, sd = 1)
y[i] <- rnorm(n = 1, mean = d, sd = 1)
p[i] <- t.test(x[1:i], y[1:i], var.equal = TRUE)$p.value
}
p <- p[10:n] # Remove first 10 empty p-values
# Create the plot
par(bg = "transparent")
plot(0, col = "red", lty = 1, lwd = 3, ylim = c(0, 1), xlim = c(10, n),
type = "l", xlab = "sample size", ylab = "p-value")
lines(p, lwd = 2)
abline(h = 0.05, col = "darkgrey", lty = 2, lwd = 2) # draw line at p = 0.05
min(p) # Return lowest p-value from all looks
cat("The lowest p-value was observed at sample size", which.min(p) + 10)
cat("The p-value dropped below 0.05 for the first time at sample size:",
ifelse(is.na(which(p < 0.05)[1] + 10), "NEVER", which(p < 0.05)[1] + 10))
Q1: The script above plots the p-value as the sample size increases. Run it 20 times, and
count how often the lowest p-value ends up below 0.05 (we will calculate the long run
probability of this happening through more extensive simulations later). Remember that
you can click the ‘clipboard’ icon on the top right of the code section to copy all the code to
your clipboard, and paste it into RStudio.
Q2: If there is a true effect, we can only observe a true positive or a false negative. Change
the effect size in the second line of the script from d <- 0.0 to d <- 0.3. This is a relatively
small true effect, and with 200 participants in each condition, we have 85% power (that is,
an 85% probability of finding a significant effect). Run the script again. Run the script 20
times. Take a good look at the variation in the p-value trajectory. Remember that with N =
200, in 85% of the cases (17 out of 20), the p-value should have ended up below 0.05. The
script returns the sample size at which the p-value is the lowest and the sample size at which
the p-value drops below 0.05 for the first time. Which statement is true?
• (A) If the p-value drops below 0.05, it stays below 0.05.
•
(B) The p-value randomly moves between 0 and 1, and will every now and then end
up below 0.05.
64

<!-- p.75 -->
2.8. Test Yourself
• (C) The p-value often drops below 0.05 well before 200 participants in each
condition. In around 50% of the simulations, this already happens at N = 100.
• (D) The p-value will typically move below 0.05 and stay there for some time, but
given a large enough sample, it will always move back up to p > 0.05.
Q3: Change the effect size in the second line of the script to d <- 0.8, which can be regarded
as a large effect. Run the script 20 times. Take a good look at the variation in the p-value
trajectory. Which statement is true?
• (A) The p-value randomly moves between 0 and 1, and will every now and then end
up below 0.05.
•
(B) The p-values drop below and stay below 0.05 much earlier than when the true
effect size is 0.3.
• (C) p-values are meaningful when effect sizes are large (e.g., d = 0.8), but meaningless
when effect sizes are small (e.g., d = 0.3).
• (D) When you examine a large effect, whenever a p-value drops below 0.05, it will
always stay below 0.05 as the sample size increases.
Q4: Looking at the interactive vizualization of optional stopping above, which statement is
true?
• (A) Optional stopping does not impact the Type 1 error rate.
•
(B) Optional stopping inflates the Type 1 error rate. We can see this in the first five
bars (p-values between 0.00 and 0.05), which are substantially higher than the
horizontal line.
• (C) Optional stopping inflates the Type 1 error rate. We can see this in the bars just
above 0.05, which dip substantially below the uniform distribution that should
be present if there is no true effect.
For Questions 5 to 8, use the script below:
N <- 100 # total datapoints (per condition)
looks <- 5 # set number of looks at the data
nsims <- 50000 # number of simulated studies
alphalevel <- 0.05 # set alphalevel
65

<!-- p.76 -->
Chapter 2. Error control
if(looks > 1){
look_at_n <- ceiling(seq(N / looks, N, (N - (N / looks)) / (looks - 1)))
}
else {
look_at_n <- N
}
look_at_n <- look_at_n[look_at_n > 2] # Remove looks at N of 1 or 2
looks<-length(look_at_n) # if looks are removed, update number of looks
matp <- matrix(NA, nrow = nsims, ncol = looks) # Matrix for p-values l tests
p <- numeric(nsims) # Variable to save pvalues
# Loop data generation for each study, then loop to perform a test for each N
for (i in 1:nsims) {
x <- rnorm(n = N, mean = 0, sd = 1)
y <- rnorm(n = N, mean = 0, sd = 1)
for (j in 1:looks) {
matp[i, j] <- t.test(x[1:look_at_n[j]], y[1:look_at_n[j]],
var.equal = TRUE)$p.value # perform the t-test, store
}
cat("Loop", i, "of", nsims, "\n")
}
# Save Type 1 error rate smallest p at all looks
for (i in 1:nsims) {
p[i] <- ifelse(length(matp[i,which(matp[i,] < alphalevel)]) == 0,
matp[i,looks], matp[i,which(matp[i,] < alphalevel)])
}
hist(p, breaks = 100, col = "grey") # create plot
abline(h = nsims / 100, col = "red", lty = 3)
cat("Type 1 error rates for look 1 to", looks, ":",
colSums(matp < alphalevel) / nsims)
cat("Type 1 error rate when only the lowest p-value for all looks is reported:",
sum(p < alphalevel) / nsims)
Q5: The script to simulate optional stopping provides written output. The first line of
output gives you the Type 1 error rate for each individual look at the results, and the second
summary gives the Type 1 error rate when optional stopping is used. When running the
script with the default values, which statement is true?
• (A) At each look, the Type 1 error rate is higher than the alpha level (0.05). When
using optional stopping (and reporting only the lowest p-value), the Type 1
error rate is higher than 0.05.
66

<!-- p.77 -->
2.8. Test Yourself
•
(B) At each look, the Type 1 error rate is approximately equal to the alpha level
(0.05). When using optional stopping (and reporting only the lowest p-value),
the alpha level also approximately equals the alpha level (0.05).
• (C) At each look, the Type 1 error rate is approximately equal to the alpha level
(0.05). When using optional stopping, the Type 1 error rate is higher than the
alpha level (0.05).
Q6: Change the number of looks in the simulation to 2 (change ‘looks <- 5’ to ‘looks <- 2’),
and leave all other settings the same. Run the simulation again. What is the Type 1 error
rate using optional stopping with only 1 interim analysis, rounded to 2 digits? (Note that
due to the small number of simulations, the exact alpha level you get might differ a little bit
from the answer options below).
• (A) approximately 0.05
•
(B) approximately 0.08
• (C) approximately 0.12
• (D) approximately 0.18
Q7: As Wagenmakers (2007) notes: “a user of NHST could always obtain a significant
result through optional stopping (i.e., analyzing the data as they accumulate and stopping the
experiment whenever the p-value reaches some desired significance level)”. This is correct. It’s
true that the p-value will always drop below the alpha level at some point in time. But, we
need a rather large number of observations. We can calculate the maximum Type 1 error rate
due to optional stopping for any maximum sample size. For example, what is the maximum
Type 1 error rate when optional stopping is used when collecting 200 participants in each
condition, and looking 200 times (or 198 times, given that you can’t perform a t-test on a
sample size of 1 or 2 people)? Set the number of participants to 200, the number of looks
to 200, the number of simulations to 10000 (this simulation will take even longer!), and
the alpha to 0.05.
What is maximum Type 1 error rate when collecting 200 participants in each condition of an
independent t-test, using optional stopping, rounded to 2 digits? (Note that the simulation
will take a while, but still, due to the relatively small number of simulations, the exact alpha
level you get might differ a little bit from the answer options below – choose the answer
option closest to your result).
• (A) 0.05
67

<!-- p.78 -->
Chapter 2. Error control
•
(B) 0.11
• (C) 0.20
• (D) 0.41
Q8: Read the Wikipedia entry about the Pocock boundary: https://en.wikipedia.org/wiki/
Pocock_boundary. There can be good ethical reasons to look at the data, while it is being
collected. These are clear in medicine, but similar arguments can be made for other research
areas (see Lakens, 2014). Researchers often want to look at the data multiple times. This is
perfectly fine, as long as they design a study with a number of looks in advance, and control
their Type 1 error rate.
The Pocock boundary provides a very easy way to control the type 1 error rate in sequential
analyses. Sequential analysis is the formal way to do optional stopping. Researchers should
use a slightly lower alpha level for each look, the make sure the overall alpha level (after all
looks) is not larger than 5%.
Set the number of participants to 100, the number of looks to 5, and the number of
simulations to 50000 (so back to the original script). In the Wikipedia article on the Pocock
boundary, find the corrected alpha level for 5 looks at the data. Change the alpha level in the
simulation to this value. Run the simulation. Which of the following statements is true?
• (A) The Type 1 error rate at each look is approximately 0.03, and the overall alpha
level is approximately 0.05.
•
(B) The Type 1 error rate at each look is approximately 0.03, and the overall alpha
level is approximately 0.15.
• (C) The Type 1 error rate at each look is approximately 0.016, and the overall alpha
level is approximately 0.05.
• (D) The Type 1 error rate at each look is approximately 0.016, and the overall alpha
level is approximately 0.08.
Q9: Look at the graph of the p-value distribution when using the Pocock boundary, and
compare it to the graph you obtained when not using the Pocock boundary. You can flip
back and forth between plots you have generated in RStudio using the blue arrows on the
Plots tab. Which statement is true?
• (A) Without Pocock’s boundary, small p-values (e.g., p = 0.01) are more likely
than slightly higher p-values (p = 0.04). With Pocock’s boundary, small p-
values(e.g., p =0.01)arealso morelikelythanslightlyhigherp-values(p =0.04).
68

<!-- p.79 -->
2.8. Test Yourself
•
(B) Without Pocock’s boundary, small p-values (e.g., p = 0.01) are more likely
than slightly higher p-values (p = 0.04). With Pocock’s boundary, small
p-values (e.g., p = 0.01) are less likely than slightly higher p-values (p = 0.04).
• (C) Without Pocock’s boundary, small p-values (e.g., p = 0.01) are less likely than
slightly higher p-values (p = 0.04). With Pocock’s boundary, small p-values
(e.g., p = 0.01) are more likely than slightly higher p-values (p = 0.04).
• (D) Without Pocock’s boundary, small p-values (e.g., p = 0.01) are less likely
than slightly higher p-values (p = 0.04). With Pocock’s boundary, small
p-values(e.g., p =0.01)arealso lesslikelythanslightlyhigherp-values(p =0.04).
2.8.3 Open Questions
1. What is the definition of the positive predictive value?
2. What is the definition of a false positive?
3. What is the definition of a false negative?
4. What is the definition of a true positive?
5. What is the definition of a true negative?
6. If you perform 200 studies, where there is a 50% probability H0 is true, you have 80%
power, and use a 5% Type 1 error rate, what is the most likely outcome of a study?
7. How can you increase the positive predictive value in lines of research you decide to
perform?
8. Why is it incorrect to think that “1 in 20 results in the published literature are Type 1
errors”?
9. What is the problem with optional stopping?
10. How do multiple tests inflate the Type 1 error rate, and what can be done to correct
for multiple comparisons?
11. What is the difference between a union-intersection testing approach, and an
intersection-union testing approach, and under which testing approach is it
important to correct for multiple comparisons to not inflate the Type 1 error rate?
12. In a replication study, what determines the probability that you will observe a signifi-
cant effect?
13. Which approach to statistical inferences is the Neyman-Pearson approach part of,
and what is the main goal of the Neyman-Pearson approach?
69
