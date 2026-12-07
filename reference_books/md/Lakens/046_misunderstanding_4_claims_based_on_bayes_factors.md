# Bayesian statistics > Preventing common misconceptions about Bayes Factors > Misunderstanding 4: Claims based on Bayes Factors do not require error control.

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 107-108. Cite as [Lakens/046_misunderstanding_4_claims_based_on_bayes_factors.md p.N].

<!-- p.107 -->
4.3. Preventing common misconceptions about Bayes Factors
4.3.3 Misunderstanding 3:
Not specifying the null and/or alternative
model.
Given that Bayes factors are relative evidence for or against one model compared to another
model, it might be surprising that many researchers fail to specify the alternative model
to begin with when reporting their analysis. And yet, in a systematic review of how psy-
chologists use Bayes factors, van de Schoot et al. (2017) found that “31.1% of the articles
did not even discuss the priors implemented”. Whereas in a null hypothesis significance
test researchers do not need to specify the model that the test is based on, as the test is by
definition a test against an effect of 0, and the alternative model consists of any non-zero
effect size (in a two-sided test), this is not true when computing Bayes factors. The null
model when computing Bayes factors is often (but not necessarily) a point null as in NHST,
but the alternative model is typically only one of many possible alternative hypotheses that
a researcher could test against. It has become common to use ‘default’ priors, but as with
any heuristic, defaults will most often give an answer to a nonsensical question, and quickly
become a form of mindless statistics. When introducing Bayes factors as an alternative to
frequentist t-tests, Rouder et al. (2009) write:
This commitment to specify judicious and reasoned alternatives places a
burden on the analyst. We have provided default settings appropriate
to generic situations. Nonetheless, these recommendations are just that
and should not be used blindly. Moreover, analysts can and should
consider their goals and expectations when specifying priors. Simply put,
principled inference is a thoughtful process that cannot be performed by
rigid adherence to defaults.
The priors used when computing a Bayes factor should therefore be both specified and
justified.
4.3.4 Misunderstanding 4: Claims based on Bayes Factors do not require er-
ror control.
In a paper with the provocative title “Optional stopping: No problem for Bayesians” Rouder
(2014) argues that “Researchers using Bayesian methods may employ optional stopping in
their own research and may provide Bayesian analysis of secondary data regardless of the
employed stopping rule.” A reader who merely read the title and abstract of that paper might
come to the conclusion that Bayes factors are a wonderful solution to the error inflation
due to optional stopping in the frequentist framework, but this is not correct (de Heide &
Grünwald, 2017).
97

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
