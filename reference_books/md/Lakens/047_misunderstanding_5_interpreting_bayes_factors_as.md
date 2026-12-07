# Bayesian statistics > Preventing common misconceptions about Bayes Factors > Misunderstanding 5: Interpreting Bayes Factors as effect sizes.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 108-109. Cite as [Lakens/047_misunderstanding_5_interpreting_bayes_factors_as.md p.N].

<!-- p.108 -->
Chapter 4. Bayesian statistics
There is a big caveat about the type of statistical inferences that is unaffected by optional
stopping. Optional stopping is no problem for Bayesians only if they refrain from a) making
a dichotomous claim about the presence or absence of an effect, or b) when they refrain
from drawing conclusions about a prediction being supported or falsified. Rouder notes
how “Even with optional stopping, a researcher can interpret the posterior odds as updated
beliefs about hypotheses in light of data.” In other words, even after optional stopping,
a Bayes factor tells researchers how much they should update their belief in a hypothesis.
Importantly, when researchers make dichotomous claims based on Bayes factors (e.g., “The
effect did not differ significantly between the condition, 𝐵𝐹10 = 0.17”) then this claim can be
either correct or an error, so that error rates become a relevant consideration, unlike when
researchers simply present the Bayes factor for readers to update their personal beliefs.
Bayesians disagree among each other about whether Bayes factors should be the basis of
dichotomous claims, or not. Those who promote the use of Bayes factors to make claims
oftenrefertothresholdsproposedbyJeffreys(1939), whereaBF>3is“substantialevidence”,
and a BF > 10 is considered “strong evidence”. Some journals, such as Nature Human
Behavior, have the following requirement for researchers who submit a Registered Report
(a novel article publication format where a preregistration is peer reviewed before the data is
analyzed, and authors receive a decision about whether their article will be published before
the results are known): “For inference by Bayes factors, authors must be able to guarantee
data collection until the Bayes factor is at least 10 times in favour of the experimental
hypothesis over the null hypothesis (or vice versa).” When researchers decide to collect data
until a specific threshold is crossed to make a claim about a test, their claim can be correct or
wrong, just as when p-values are the statistical basis for a claim. As both the Bayes factor
and the p-value can be computed based on the sample size and the t-value (Francis, 2016;
Rouder et al., 2009), there is nothing special about using Bayes factors as the basis of an
ordinal claim. The exact long-run error rates can not be directly controlled when computing
Bayes factors, and the Type 1 and Type 2 error rate depends on the choice of the prior and
the choice for the cut-off used to decide to make a claim. Simulations studies show that
for commonly used priors and a BF > 3 cut-off to make claims, the Type 1 error rate is
somewhat smaller, but the Type 2 error rate is considerably larger (Kelter, 2021).
In summary, whenever researchers make claims, they can make erroneous claims, and error
control should be a worthy goal. Error control is not a consideration when researchers do
not make ordinal claims (e.g., X is larger than Y, there is a non-zero correlation between
X and Y, etc). If Bayes factors are used to quantify how much researchers should update
personal beliefs in a hypothesis, there is no need to consider error control, but, as a corollary,
researchers should also refrain from making any ordinal claims based on Bayes factors in the
Results section or Discussion sections of their paper. Giving up error control also means
giving up claims dichotomous claims about the presence or absence of effects.
98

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
