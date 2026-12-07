# Experiments and Quasi-Experiments > Threats to Validity of Experiments

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 287-288. Cite as [ITER/085_threats_to_validity_of_experiments.md p.N].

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

<!-- p.288 -->
CHAPTER 13. EXPERIMENTS AND QUASI-EXPERIMENTS
287
As we know from the theory of linear regression, small sample sizes lead to imprecise estimation of
the coefficients and thus imply imprecise estimation of the causal effect. Furthermore, confidence
intervals and hypothesis test may produce wrong inference when the sample size is small.
Threats to External Validity
1. Nonrepresentative Sample
If the population studied and the population of interest are not sufficiently similar, there is no
justification in generalizing the results.
2. Nonrepresentative Program or Policy
If the program or policy for the population studied differs considerably from the program (to be)
applied to population(s) of interest, the results cannot be generalized. For example, a small-scale
program with low funding might have different effects than a widely available scaled-up program
that is actually implemented. There are other factors like duration and the extent of monitoring
that should be considered here.
3. General Equilibrium Effects
If market and/or environmental conditions cannot be kept constant when an internally valid
program is implemented broadly, external validity may be doubtful.
13.3
Experimental Estimates of the Effect of Class Size Re-
ductions
Experimental Design and the Data Set
The Project Student-Teacher Achievement Ratio (STAR) was a large randomized controlled experiment
with the aim of asserting whether a class size reduction is effective in improving education outcomes. It
was conducted in 80 Tennessee elementary schools over a period of four years during the 1980s by the
State Department of Education.
In the first year, about 6400 students were randomly assigned into one of three interventions: small
class (13 to 17 students per teacher), regular class (22 to 25 students per teacher), and regular-with-aide
class (22 to 25 students with a full-time teacher’s aide). Teachers were also randomly assigned to the
classes they taught. The interventions were initiated as the students entered school in kindergarten
and continued through to third grade. Control and treatment groups across grades are summarized in
Table 13.1.
Table 13.1: Control and treatment groups in the STAR experiment
K
1
2
3
Treatment 1
Small class
Small class
Small class
Small class
Treatment 2
Regular class +
aide
Regular class +
aide
Regular class +
aide
Regular class +
aide
Control
Regular class
Regular class
Regular class
Regular class
Each year, the students’ learning progress was assessed using the sum of the points scored on the math
and reading parts of a standardized test (the Stanford Achievement Test).
The STAR data set is part of the package AER.
