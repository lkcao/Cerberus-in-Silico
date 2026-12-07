# Experiments and Quasi-Experiments > Potential Outcomes, Causal Effects and Idealized Experiments

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 286-287. Cite as [ITER/084_potential_outcomes_causal_effects_and_idealized.md p.N].

<!-- p.286 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
285
• stargazer(Hlavac, 2022),
• tidyr (Wickham et al., 2023b).
Make sure the following code chunk runs without any errors.
library(AER)
library(dplyr)
library(MASS)
library(mvtnorm)
library(rddtools)
library(scales)
library(stargazer)
library(tidyr)
13.1
Potential Outcomes, Causal Effects and Idealized Experi-
ments
We now briefly recap the idea of the average causal effect and how it can be estimated using the differences
estimator. We advise you to work through Chapter 13.1 of the book for a better understanding.
Potential Outcomes and the average causal effect
A potential outcome is the outcome for an individual under a potential treatment. For this individual,
the causal effect of the treatment is the difference between the potential outcome if the individual
receives the treatment and the potential outcome if she does not. Since this causal effect may be
different for different individuals and it is not possible to measure the causal effect for a single individual,
one is interested in studying the average causal effect of the treatment, hence also called the average
treatment effect.
In an ideal randomized controlled experiment the following conditions are fulfilled:
1. The subjects are selected at random from the population.
2. The subjects are randomly assigned to treatment and control group.
Condition 1 guarantees that the subjects’ potential outcomes are drawn randomly from the same
population distribution such that the expected value of the causal effect in the sample is equal to the
average causal effect in the population. Condition 2 ensures that the receipt of treatment is independent
from the subjects’ potential outcomes. If both conditions are fulfilled, the expected causal effect is the
expected outcome in the treatment group minus the expected outcome in the control group. Using
conditional expectations we have
Average causal effect = E(Yi|Xi = 1) −E(Yi|Xi = 0),
where Xi is a binary treatment indicator.
The average causal effect can be estimated using the differences estimator, which is nothing but the
OLS estimator in the simple regression model
Yi = β0 + β1Xi + ui ,
i = 1, . . . , n,
(13.1)
where random assignment ensures that E(ui|Xi) = 0.
The OLS estimator in the regression model
Yi = β0 + β1Xi + β2W1i + · · · + β1+rWri + ui ,
i = 1, . . . , n
(13.2)

<!-- p.287 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
286
with additional regressors W1, . . . , Wr is called the differences estimator with additional regressors. It is
assumed that treatment assignment Xi is random and independent of the pretreatment characteristic
Wi. This assumption is called conditional mean independence and implies
E(ui|Xi, Wi) = E(ui|Wi) = 0,
so the conditional expectation of the error ui given the treatment indicator Xi and the pretreatment
characteristic Wi does not depend on the Xi. Conditional mean independence replaces the first least
squares assumption in Key Concept 6.4 and thus ensures that the differences estimator of β1 is unbiased.
The differences estimator with additional regressors is more efficient than the differences estimator if
the additional regressors explain some of the variation in the Yi.
13.2
Threats to Validity of Experiments
The concepts of internal and external validity discussed in Key Concept 9.1 are also applicable for
studies based on experimental and quasi-experimental data. Chapter 13.2 of the book provides a
thorough explanation of the particular threats to internal and external validity of experiments including
examples. We limit ourselves to a short repetition of the threats listed there. Consult the book for a
more detailed explanation.
Threats to Internal Validity
1. Failure to Randomize
If the subjects are not randomly assigned to the treatment group, then the outcomes will be
contaminated with the effect of the subjects’ individual characteristics or preferences and it is
not possible to obtain an unbiased estimate of the treatment effect. One can test for nonrandom
assignment using a significance test (F-Test) on the coefficients in the regression model
Xi = β0 + β1W1i + · · · + β2Wri + ui ,
i = 1, . . . , n.
2. Failure to Follow the Treatment Protocol
If subjects do not follow the treatment protocol, i.e., some subjects in the treatment group manage
to avoid receiving the treatment and/or some subjects in the control group manage to receive
the treatment (partial compliance), there is correlation between Xi und ui such that the OLS
estimator of the average treatment effect will be biased. If there are data on both treatment
actually received (Xi) and initial random assignment (Zi), IV regression of the models (13.1) and
(13.2) is a remedy.
3. Attrition
Attrition may result in a nonrandomly selected sample. If subjects systematically drop out of
the study after being assigned to the control or the treatment group (systematic means that the
reason of the dropout is related to the treatment) there will be correlation between Xi and ui
and hence bias in the OLS estimator of the treatment effect.
4. Experimental Effects
If human subjects in treatment group and/or control group know that they are in an experiment,
they might adapt their behaviour in a way that prevents unbiased estimation of the treatment
effect.
5. Small Sample Sizes
