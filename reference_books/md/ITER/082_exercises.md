# Instrumental Variables Regression > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 284-285. Cite as [ITER/082_exercises.md p.N].

<!-- p.284 -->
CHAPTER 12. INSTRUMENTAL VARIABLES REGRESSION
283
An empirical application has shown how ivreg() can be used to estimate the long-run elasticity of
demand for cigarettes based on CigarettesSW, a panel data set on cigarette consumption and economic
indicators for all 48 continental U.S. states for 1985 and 1995. Different sets of instruments were used
and it has been argued why using the general sales tax as the only instrument is the preferred choice.
The estimate of the demand elasticity deemed the most trustworthy is −0.94. This estimate suggests
that there is a remarkable negative long-run effect on cigarette consumption of increasing prices.
12.6
Exercises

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
