# Probability Theory > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 46-47. Cite as [ITER/009_exercises.md p.N].

<!-- p.46 -->
CHAPTER 2. PROBABILITY THEORY
45
col = "steelblue",
freq = FALSE,
breaks = 40,
xlim = c(-3, 3),
ylim = c(0, 0.8),
xlab = paste("n =", n),
main = "")
curve(dnorm(x),
lwd = 2,
col = "darkred",
add = TRUE)
}
n = 5
Density
−3
−2
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
n = 20
Density
−3
−2
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
n = 75
Density
−3
−2
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
n = 100
Density
−3
−2
−1
0
1
2
3
0.0
0.2
0.4
0.6
0.8
We see that the simulated sampling distribution of the standardized average tends to deviate strongly
from the standard normal distribution if the sample size is small, e.g., for n = 5 and n = 10. However
as n grows, the histograms approach the standard normal distribution. The approximation works quite
well, see n = 100.
2.3
Exercises
This interactive part of the book is only available in the HTML version.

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
