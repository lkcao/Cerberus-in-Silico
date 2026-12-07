# A Review of Statistics using R

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 47-47. Cite as [ITER/010_a_review_of_statistics_using_r.md p.N].

<!-- p.47 -->
Chapter 3
A Review of Statistics using R
This section reviews important statistical concepts:
• Estimation of unknown population parameters
• Hypothesis testing
• Confidence intervals
These methods are heavily used in econometrics. We will discuss them in the simple context of inference
about an unknown population mean and discuss several applications in R. These R applications rely on
the following packages which are not part of the base version of R:
• readxl - allows to import data from Excel to R.
• dplyr - provides a flexible grammar for data manipulation.
• MASS - a collection of functions for applied statistics.
Make sure these are installed before you go ahead and try to replicate the examples. The safest way to
do so is by checking whether the following code chunk executes without any errors.
library(dplyr)
library(MASS)
library(readxl)
3.1
Estimation of the Population Mean
Key Concept 3.1
Estimators and Estimates
Estimators are functions of sample data that are drawn randomly from an unknown population.
Estimates are numeric values computed by estimators based on the sample data. Estimators
are random variables because they are functions of random data. Estimates are nonrandom
numbers.
Think of some economic variable, for example hourly earnings of college graduates, denoted by Y .
Suppose we are interested in µY the mean of Y . In order to exactly calculate µY we would have to
interview every working graduate in the economy. We simply cannot do this due to time and cost
46
