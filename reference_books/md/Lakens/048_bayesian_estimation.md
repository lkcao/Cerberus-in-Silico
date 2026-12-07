# Bayesian statistics > Bayesian Estimation

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 109-111. Cite as [Lakens/048_bayesian_estimation.md p.N].

<!-- p.109 -->
4.4. Bayesian Estimation
4.3.5 Misunderstanding 5: Interpreting Bayes Factors as effect sizes.
Bayes factors are not statements about the size of an effect. It is therefore not appropriate to
conclude that the effect size is small or large purely based on the Bayes factor. Depending on
the priors used when specifying the alternative and null model, the same Bayes factor can be
observed for very different effect size estimates. The reverse is also true: The same effect size
can correspond to Bayes factors supporting the null or the alternative hypothesis, depending
on how the null and alternative model are specified. Researchers should therefore always
report and interpret effect size measures separately from their test statistics. Statements
about the size of effects should only be based on these effect size measures, and not on Bayes
factors.
4.4 Bayesian Estimation
The posterior distribution summarizes our belief about the expected number of heads when
flipping a coin after seeing the data, by averaging over our prior beliefs and the data (or the
likelihood). The mean of a Beta distribution can be calculated by 𝛼/(𝛼+𝛽). We can thus
easily calculate the mean of a posterior distribution, which is the expected value based on
our prior beliefs and the data.
We can also calculate a credible interval around the mean, which is a Bayesian version
of a confidence interval with a slightly different interpretation. Instead of the frequentist
interpretation where a parameter has one (unknown) true value, the Bayesian approach
considers the data fixed, but allow the parameter to vary. In Bayesian approaches, probability
distributions represent our degree of belief. When calculating a credible interval, one is
saying ‘I believe it is 95% probable (given my prior and the data) that the true parameter
falls within this credible interval’. A 95% credible interval is simply the area of the posterior
distribution between the 0.025 and 0.975 quantiles.
A credible interval and a confidence interval are the same, when a uniform prior such as
Beta(1,1) is used. In this case, credible interval is numerically identical to the confidence
interval. For an example, see Figure 4.2 where the mean and 95% credible interval are
plotted for the posterior when 10 heads out of 20 coin flips are observed, given a uniform
prior. In this example, the credible interval is identical to the confidence interval. Only
the interpretation differs. Whenever an informed prior is used, the credible interval and
confidence interval differ. If the chosen prior is not representative of the truth, the credible
interval will not be representative of the truth, but it is always a correct formalization of
your beliefs. As will be explained in more detail in Chapter 7, for a single confidence interval,
the probability that it contains the true population parameter is either 0 or 1. Only in the
long run will 95% of confidence intervals contain the true population parameter. These
are important differences between Bayesian credible intervals and frequentist confidence
intervals to keep in mind.
99

<!-- p.110 -->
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
Mean posterior: 0.5 , 95% Credible Interval: 0.3 ; 0.7
Figure 4.2: Plot for the mean of the posterior when 10 out of 20 heads are observed given a
uniform prior.
We can also use the ‘binom’ package in R to calculate the posterior mean, credible interval,
and highest density interval (HDI). The highest density interval is an alternative to the
credible interval that works better when the posterior beta distribution is skewed (and is
identical when the posterior distribution is symmetrical). We won’t go into the calculations
of the HDI here.
library(binom)
n <- 20 # set total trials
x <- 10 # set successes
aprior <- 1 # Set the alpha for the Beta distribution for the prior
bprior <- 1 # Set the beta for the Beta distribution for the prior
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
100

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
