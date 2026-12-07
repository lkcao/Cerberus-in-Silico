# Bayesian statistics > Test Yourself

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 111-116. Cite as [Lakens/049_test_yourself.md p.N].

<!-- p.111 -->
4.5. Test Yourself
method
x
n
shape1
shape2
mean
lower
upper
sig
bayes
10
20
11
11
0.5
0.2978068
0.7021932
0.05
The posterior mean is identical to the Frequentist mean, but this is only the case when the
mean of the prior equals the mean of the likelihood (Albers et al., 2018). In your research,
you will most likely need other calculations than the binomial example we have used here,
and a lot of Bayesian tests are now available in the free open source software package JASP.
The math and the priors become more complex, but the basic idea remains the same. You
can use Bayesian statistics to quantify relative evidence, which can inform you how much
you should believe, or update your beliefs, in theories.
This chapter showed the essence of Bayesian inference, where we decide upon a prior distri-
bution, collect data and calculate a marginal likelihood, and use these to calculate a posterior
distribution. From this posterior distribution, we can estimate the mean and the 95% credi-
ble interval. For any specific hypothesis, we can calculate the relative evidence for a posterior
model, compared to a prior model, through the Bayes Factor. There are many different
flavors of Bayesian statistics. This means there are disagreements among Bayesians them-
selves about what the best approach to statistical inferences is, which are at least as vehement
as the disagreements between frequentists and Bayesians. For example, many Bayesians
dislike Bayes factors (McElreath, 2016). Some Bayesians dislike subjective priors as used
in subjective Bayesian analysis, and instead prefer what is known as objective Bayesian
analysis (Berger & Bayarri, 2004). Teaching material on Bayesian statistics will often present
it as superior to frequentist statistics. For a more balanced educational lecture on Bayesian
vs. frequentist statistics that more honestly highlights the strengths and weaknesses of both
approaches, see the first 50 minutes of this lecture by Michael I. Jordan.
4.5 Test Yourself
Q1: The true believer had a prior of Beta(1,0.5). After observing 10 heads out of 20 coin
flips, what is the posterior distribution, given that 𝛼= 𝛼+ x and 𝛽= 𝛽+ n – x?
• (A) Beta(10, 10)
•
(B) Beta(11, 10.5)
• (C) Beta(10, 20)
• (D) Beta(11, 20.5)
Q2: The extreme skeptic had a prior of Beta(100,100). After observing 50 heads out of 100
coin flips, what is the posterior distribution, given that 𝛼= 𝛼+ x and 𝛽= 𝛽+ n – x?
101

<!-- p.112 -->
Chapter 4. Bayesian statistics
• (A) Beta(50, 50)
•
(B) Beta(51, 51)
• (C) Beta(150, 150)
• (D) Beta(11, 20.5)
Use the Bayes Factor calculator above (with default settings: 𝐻0 = 0.5, n = 20, x = 10, 𝛼= 1,
𝛽= 1). The calculator plots the prior (grey), likelihood (blue dashed), and posterior (red),
and shows 𝐵𝐹10 as the ratio of the posterior to prior density at 𝐻0.
Q3: In the calculator, change 𝐻0 to 0.675 (keep everything else at default). If you were
testing the idea that this coin returns 67.5% heads, which statement is true?
• (A) Your belief in this hypothesis, given the data, would have decreased.
•
(B) Your belief in this hypothesis, given the data, would have stayed the same.
• (C) Your belief in this hypothesis, given the data, would have increased.
Q4: Set 𝐻0 back to 0.5 in the calculator. Now set 𝛼= 100 and 𝛽= 100 (keeping n = 20, x =
10) to examine the extreme skeptic’s belief update. Compare 𝐵𝐹10 to the newborn’s 𝐵𝐹10 =
3.70. Which statement is true?
• (A) The belief in the hypothesis that p = 0.5, given the data, has increased for the
extreme skeptic, but not as much as it has for the newborn.
•
(B) The belief in the hypothesis that p = 0.5, given the data, has increased for the
extreme skeptic, exactly as much as it has for the newborn.
• (C) The belief in the hypothesis that p = 0.5, given the data, has increased for the
extreme skeptic, and much more than it has for the newborn.
• (D) The belief in the hypothesis that p = 0.5, given the data, has decreased for the
extreme skeptic.
Copy the R script below and run it. The script will plot the mean for the posterior when
10 heads out of 20 coin flips are observed, given a uniform prior (as in Figure 4.2). The
script will also use the ‘binom’ package to calculate the posterior mean, credible interval,
and highest density interval is an alternative to the credible interval.
102

<!-- p.113 -->
4.5. Test Yourself
n <- 20 # set total trials
x <- 10 # set successes
aprior <- 1 # Set the alpha for the Beta distribution for the prior
bprior <- 1 # Set the beta for the Beta distribution for the prior
ymax <- 10 # set max y-axis
alikelihood <- x + 1 # Calculate the alpha for the Beta distribution for the
likelihood
↪
blikelihood <- n - x + 1 # Calculate the beta for the Beta distribution for the
likelihood
↪
aposterior <- aprior + alikelihood - 1 # Calculate the alpha for the Beta distribution
for the posterior
↪
bposterior <- bprior + blikelihood - 1 # Calculate the beta for the Beta distribution
for the posterior
↪
theta <- seq(0, 1, 0.001) # create probability range p from 0 to 1
prior <- dbeta(theta, aprior, bprior) # deterine prior distribution
likelihood <- dbeta(theta, alikelihood, blikelihood) # determine likelihood
distribution
↪
posterior <- dbeta(theta, aposterior, bposterior) # determine posterior distribution
plot(theta, posterior, ylim = c(0, ymax), type = "l", lwd = 3, xlab = bquote(theta),
ylab = "Density", las = 1) # draw posterior distribution
↪
lines(theta, prior, col = "grey", lwd = 3) # draw prior distribution
lines(theta, likelihood, lty = 2, lwd = 3, col = "dodgerblue") # draw likelihood
distribution
↪
LL <- qbeta(.025, aposterior, bposterior) # calculate lower limit credible interval
UL <- qbeta(.975, aposterior, bposterior) # calculate upper limit credible interval
abline(v = aposterior / (aposterior + bposterior)) # draw line mean
abline(v = LL, col = "grey", lty = 3) # draw line lower limit
abline(v = UL, col = "grey", lty = 3) # draw line upper limit
polygon(c(theta[theta < LL], rev(theta[theta < LL])), c(posterior[theta < LL], rep(0,
sum(theta < LL))), col = "lightgrey", border = NA)
↪
polygon(c(theta[theta > UL], rev(theta[theta > UL])), c(posterior[theta > UL], rep(0,
sum(theta > UL))), col = "lightgrey", border = NA)
↪
title(paste("Mean posterior: ", round((aposterior / (aposterior + bposterior)), digits
= 5), ", 95% Credible Interval: ", round(LL, digits = 2), ";", round(UL, digits =
2), sep = ""))
↪
↪
103

<!-- p.114 -->
Chapter 4. Bayesian statistics
0.0
0.2
0.4
0.6
0.8
1.0
0
2
4
6
8
10
θ
Density
Mean posterior: 0.5, 95% Credible Interval: 0.3;0.7
if (!require(binom)) {
install.packages("binom")
}
library(binom)
binom.bayes(x, n, type = "central", prior.shape1 = aprior, prior.shape2 = bprior)
binom.bayes(x, n, type = "highest", prior.shape1 = aprior, prior.shape2 = bprior)
method
x
n
shape1
shape2
mean
lower
upper
sig
bayes
10
20
11
11
0.5
0.2978068
0.7021932
0.05
method
x
n
shape1
shape2
mean
lower
upper
sig
bayes
10
20
11
11
0.5
0.2978068
0.7021932
0.05
The posterior mean is identical to the Frequentist mean, but this is only the case when the
mean of the prior equals the mean of the likelihood.
Q5: Assume the outcome of 20 coin flips had been 18 heads. Change x to 18 in line 2 and
run the script. Remember that the mean of the prior Beta(1,1) distribution is 𝛼/ (𝛼+ 𝛽),
or 1/(1+1) = 0.5. The Frequentist mean is simply x/n, or 18/20=0.9. Which statement is
true?
104

<!-- p.115 -->
4.5. Test Yourself
• (A) The frequentist mean is higher than the mean of the posterior, because by
combining the prior with the data, the mean of the posterior is closer to the
mean of the prior distribution.
•
(B) The frequentist mean is lower than the mean of the posterior, because by
combining the prior with the data, the mean of the posterior is closer to the
mean of the prior distribution.
• (C) The frequentist mean is higher than the mean of the posterior, because by
combining the prior with the data, the mean of the posterior is further from
the mean of the prior distribution.
• (D) The frequentist mean is lower than the mean of the posterior, because by
combining the prior with the data, the mean of the posterior is further from
the mean of the prior distribution.
Q6: What is, today, your best estimate of the probability that the sun will rise tomorrow?
Assume you were born with an uniform Beta(1,1) prior. The sun can either rise, or not.
Assume you have seen the sun rise every day since you were born, which means there has
been a continuous string of successes for every day you have been alive. It is OK to estimate
the days you have been alive by just multiplying your age by 365 days. What is your best
estimate of the probability that the sun will rise tomorrow?
Q7: What would have been the best estimate of the probability from Q6 from a frequentist
perspective?
_
Q8: What do you think the goal of science is? Rozeboom (1960) has criticized Neyman-
Pearson hypothesis testing by stating:
But the primary aim of a scientific experiment is not to precipitate deci-
sions, but to make an appropriate adjustment in the degree to which one
accepts, or believes, the hypothesis or hypotheses being tested”.
Frick (1996) has argued against Rozeboom, by stating:
Rozeboom (1960) suggested that scientists should not be making decisions
about claims, they should be calculating and updating the probability
105

<!-- p.116 -->
Chapter 4. Bayesian statistics
of these claims. However, this does not seem practical. If there were
only a handful of potential claims in any given area of psychology, it
would be feasible to assign them probabilities, to be constantly updating
the probabilities, and to expect experimenters to keep track of these ever-
changing probabilities. In fact, just the number of claims in psychology is
overwhelming. It would probably be impossible for human beings to keep
track of the probability for each claim, especially if these probabilities were
constantly changing. In any case, scientists do not assign probabilities to
claims. Instead, scientists act like the goal of science is to collect a corpus of
claims that are considered to be established (Giere, 1972).
When it comes to philosophy of science, there are no right or wrong answers. Reflect in 250
words on your thoughts about the two goals of science outlines by Rozeboom and Frick,
and how these relate to your philosophy of science.
4.5.1 Open Questions
1. What is a Bayes factor?
2. What is the difference between a Bayes factor and a likelihood ratio?
3. What does a Bayes factor of 1 mean?
4. What is the prior in Bayesian inference, and is it possible that different people have
different priors?
5. Give a definition of a credible interval.
6. WhatisthedifferencebetweenafrequentistconfidenceintervalandaBayesiancredible
interval?
7. What is the difference between a uniform and an informed prior when we compute
the posterior distribution?
8. When computing a Bayes factor to, for example, analyze the mean difference between
two independent groups, why is it incorrect to write “The Bayes factor of 0.2 indicated
that there was no effect”?
9. When computing a Bayes factor to, for example, analyze the mean difference between
two independent groups, why is it incorrect to write “The Bayes factor of 8 indicated
that the alternative hypothesis was more likely than the null hypothesis”?
106
