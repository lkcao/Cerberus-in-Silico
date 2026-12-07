# Experiments and Quasi-Experiments

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 285-286. Cite as [ITER/083_experiments_and_quasi_experiments.md p.N].

<!-- p.285 -->
Chapter 13
Experiments and Quasi-Experiments
This chapter discusses statistical tools that are commonly applied in program evaluation, where interest
lies in measuring the causal effects of programs, policies or other interventions. An optimal research
design for this purpose is what statisticians call an ideal randomized controlled experiment. The
basic idea is to randomly assign subjects to two different groups, one that receives the treatment (the
treatment group) and one that does not (the control group) and to compare outcomes for both groups
in order to get an estimate of the average treatment effect.
Such experimental data is fundamentally different from observational data. For example, one might use
a randomized controlled experiment to measure how much the performance of students in a standardized
test differs between two classes where one has a “regular”” student-teacher ratio and the other one has
fewer students. The data produced by such an experiment would be different from, e.g., the observed
cross-section data on the students’ performance used throughout Chapters 4 to 8 where class sizes are
not randomly assigned to students but instead are the results of an economic decision where educational
objectives and budgetary aspects were balanced.
For economists, randomized controlled experiments are often difficult or even infeasible to implement.
For example, due to ethic, moral and legal reasons it is practically impossible for a business owner to
estimate the causal effect on the productivity of workers of setting them under psychological stress
using an experiment where workers are randomly assigned either to the treatment group that is under
time pressure or to the control group where work is under regular conditions, at best without knowledge
of being in an experiment (see the box The Hawthorne Effect on p. 528 of the book).
However, sometimes external circumstances produce what is called a quasi-experiment or natural
experiment. This “as if” randomness allows for estimation of causal effects that are of interest for
economists using tools which are very similar to those valid for ideal randomized controlled experiments.
These tools draw heavily on the theory of multiple regression and also on IV regression (see Chapter
12). We will review the core aspects of these methods and demonstrate how to apply them in R using
the STAR data set (see the description of the data set).
The following packages and their dependencies are needed for reproduction of the code chunks presented
throughout this chapter:
• AER (Kleiber and Zeileis, 2008b),
• dplyr (Wickham et al., 2023a),
• MASS (Ripley, 2023),
• mvtnorm (Genz et al., 2023),
• rddtools (Stigler and Quast, 2022),
• scales (Wickham and Seidel, 2022),
284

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
