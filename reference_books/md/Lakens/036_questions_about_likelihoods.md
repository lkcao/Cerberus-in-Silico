# Likelihoods > Test Yourself > Questions about likelihoods

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 92-94. Cite as [Lakens/036_questions_about_likelihoods.md p.N].

<!-- p.92 -->
Chapter 3. Likelihoods
−2
0
2
4
6
0.0
0.2
0.4
0.6
t−value
Density
Observed t =  2.1
Figure 3.8: Likelihood ratio for observed t-value under 𝐻0 and 𝐻1.
3.4 Test Yourself
3.4.1 Questions about likelihoods
Q1: Let’s assume that you flip what you believe to be a fair coin. What is the binomial
probability of observing 8 heads out of 10 coin flips, when p = 0.5? (You can use the
functions in the chapter, or compute it by hand).
• (A) 0.044
•
(B) 0.05
• (C) 0.5
• (D) 0.8
Q2: The likelihood curve rises and falls, except in the extreme cases where 0 heads or only
heads are observed. Copy the code below (remember that you can click the ‘clipboard’ icon
on the top right of the code section to copy all the code to your clipboard), and plot the
likelihood curves for 0 heads (x <- 0) out of 10 flips (n <- 10) by running the script. What
does the likelihood curve look like?
82

<!-- p.93 -->
3.4. Test Yourself
n <- 10 # set total trials
x <- 5 # set successes
H0 <- 0.5 # specify one hypothesis you want to compare
H1 <- 0.4 # specify another hypothesis you want to compare
dbinom(x, n, H0) / dbinom(x, n, H1) # Returns the H0/H1 likelihood ratio
dbinom(x, n, H1) / dbinom(x, n, H0) # Returns the H1/H0 likelihood ratio
theta <- seq(0, 1, len = 100) # create probability variable from 0 to 1
like <- dbinom(x, n, theta)
plot(theta, like, type = "l", xlab = "p", ylab = "Likelihood", lwd = 2)
points(H0, dbinom(x, n, H0))
points(H1, dbinom(x, n, H1))
segments(H0, dbinom(x, n, H0), x / n, dbinom(x, n, H0), lty = 2, lwd = 2)
segments(H1, dbinom(x, n, H1), x / n, dbinom(x, n, H1), lty = 2, lwd = 2)
segments(x / n, dbinom(x, n, H0), x / n, dbinom(x, n, H1), lwd = 2)
title(paste("Likelihood Ratio H0/H1:", round(dbinom(x, n, H0) / dbinom(x, n, H1),
digits = 2), " Likelihood Ratio H1/H0:", round(dbinom(x, n, H1) / dbinom(x, n,
H0), digits = 2)))
↪
↪
• (A) The likelihood curve is a horizontal line.
•
(B) The script returns an error message: It is not possible to plot the likelihood
curve for 0 heads.
• (C) The curve starts at its highest point at p = 0, and then the likelihood decreases as
p increases.
• (D) The curve starts at its lowest point at p = 0, and then the likelihood increases as
p increases.
Q3: Get a coin out of your pocket or purse Flip it 13 times, and count the number of heads.
Using the code above, calculate the likelihood of your observed results under the hypothesis
that your coin is fair, compared to the hypothesis that the coin is not fair. Set the number of
successes (x) to the number of heads you observed. Change 𝐻1 to the number of heads you
have observed (or leave it at 0 if you didn’t observe any heads at all!). You can just use 4/13,
or enter 0.3038. Leave 𝐻0 at 0.5. Run the script to calculate the likelihood ratio. What is
the likelihood ratio of a fair compared to a non-fair coin (or 𝐻0/𝐻1) that flips heads as often
as you have observed, based on the observed data? Round your answer to 2 digits after the
decimal.
83

<!-- p.94 -->
Chapter 3. Likelihoods
Q4: Earlier we mentioned that with increasing sample sizes, we had collected stronger
relative evidence. Let’s say we would want to compare L(p = 0.4) with L(p = 0.5). What is
the likelihood ratio if 𝐻1 is 0.4, 𝐻0 is 0.5, and you flip 5 heads in 10 trials? From the two
possible ways to calculate the likelihood ratio (𝐻1/𝐻0 and 𝐻0/𝐻1), report the likelihood that
is greater than 1, and round to 2 digits after the decimal point.
Q5: What is the likelihood ratio if 𝐻1 is 0.4, 𝐻0 is 0.5, and you flip 50 heads in 100 trials?
From the two possible ways to calculate the likelihood ratio (𝐻1/𝐻0 and 𝐻0/𝐻1), report the
likelihood that is greater than 1, and round to 2 digits after the decimal point.
Q6: What is the likelihood ratio if 𝐻1 is 0.4, 𝐻0 is 0.5, and you flip 500 heads in 1000 trials?
From the two possible ways to calculate the likelihood ratio (𝐻1/𝐻0 and 𝐻0/𝐻1), report the
likelihood that is greater than 1, and round to 2 digits after the decimal point.
Q7: When comparing two hypotheses (p = X vs p = Y ), a likelihood ratio of:
• (A) 0.02 means that there is not enough evidence in the data for either of the two
hypotheses.
•
(B) 5493 means that hypothesis p = X is most supported by the data.
• (C) 5493 means that hypothesis p = X is much more supported by the data than p =
Y.
• (D) 0.02 means that the hypothesis that the data are 2% more likely under the
hypothesis that p = X than under the hypothesis that p = Y.
3.4.2 Questions about mixed results
Use the interactive calculator above to explore these calculations.
Q8: Which statement is correct when you perform 3 studies?
84
