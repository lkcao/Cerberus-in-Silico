# Probability Theory

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 15-15. Cite as [ITER/005_probability_theory.md p.N].

<!-- p.15 -->
Chapter 2
Probability Theory
This chapter reviews some basic concepts of probability theory and demonstrates how they can be
applied in R.
Most of the statistical functionalities in base R are collected in the stats package. It provides simple
functions which compute descriptive measures and facilitate computations involving a variety of
probability distributions. It also contains more sophisticated routines that, enable the user to estimate
a large number of models based on the same data or help to conduct extensive simulation studies.
stats is part of the base distribution of R, meaning that it is installed by default, so there is no need to
run install.packages("stats") or library("stats"). Simply execute library(help = "stats")
in the console to view the documentation and a complete list of all functions gathered in stats. For
most packages a documentation that can be viewed within RStudio is available. Documentation can be
invoked using the ? operator, for example, upon execution of ?stats the documentation of the stats
package is shown in the help tab of the bottom-right pane.
Subsequently, our focus is on (some of) the probability distributions handled by R and how to use the
relevant functions to solve simple problems. Afterwards, we will review some core concepts of probability
theory. Among other things, you will learn how to draw random numbers, how to compute densities,
probabilities, quantiles and alike. As we shall see, it is very convenient to do these computations in R.
2.1
Random Variables and Probability Distributions
Let us briefly review some basic concepts of probability theory.
• The mutually exclusive results of a random process are called the outcomes. ‘Mutually exclusive’
means that only one of the possible outcomes can be observed.
• We refer to the probability of an outcome as the proportion that the outcome occurs in the long
run, that is, if the experiment is repeated many times.
• The set of all possible outcomes of a random variable is called the sample space.
• An event is a subset of the sample space and consists of one or more outcomes.
These ideas are unified in the concept of a random variable which is a numerical summary of random
outcomes. Random variables can be discrete or continuous.
• Discrete random variables have discrete outcomes, e.g., 0 and 1.
• A continuous random variable may take on a continuum of possible values.
14
