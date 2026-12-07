# Introduction > A Very Short Introduction to and RStudio

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 13-15. Cite as [ITER/004_a_very_short_introduction_to_and_rstudio.md p.N].

<!-- p.13 -->
CHAPTER 1. INTRODUCTION
12
Figure 1.1: RStudio: the four panes
1.2
A Very Short Introduction to R and RStudio
R Basics
As mentioned before, this book is not intended to be an introduction to R but a guide on how to use its
capabilities for applications commonly encountered in undergraduate econometrics. Those having basic
knowledge in R programming may feel comfortable starting with Chapter 2. This section, however, is
meant for those who have not worked with R or RStudio before. If you at least know how to create
objects and call functions, you can skip it. If you would like to refresh your skills or get a feeling for
how to work with RStudio, keep reading.
First of all, start RStudio and open a new R script by selecting File, New File, R Script. In the editor
pane, type
1 + 1
and click on the button labeled Run in the top right corner of the editor. By doing so, your line of
code is sent to the console and the result of this operation should be displayed right underneath it.
As you can see, R works just like a calculator. You can do all arithmetic calculations by using the
corresponding operator (+, -, *, / or ^). If you are not sure what the last operator does, try it out and
check the results.
Vectors
In R, you can work with variables or more generally, objects. To define an object, you use the assignment
operator <-, for example, to create a variable named x with the value 10, you can type x <- 10 and
then click the Run button. The new variable should appear in the environment pane on the top right.
However, the console won’t display any results because this line of code doesn’t produce any visible
output. If you want to see the value of x, you can simply type x in the console and press Enter, and R
will display the corresponding value in the console.
x is a scalar, a vector of length 1. You can easily create longer vectors by using the function c() (c is
for “concatenate” or “combine”). To create a vector y containing the numbers 1 to 5 and print it, do
the following.

<!-- p.14 -->
CHAPTER 1. INTRODUCTION
13
y <- c(1, 2, 3, 4, 5)
y
#> [1] 1 2 3 4 5
You can also create a vector of letters or words. For now just remember that characters have to be
surrounded by quotes, else they will be parsed as object names.
hello <- c("Hello", "World")
Here we have created a vector of length 2 containing the words Hello and World.
Do not forget to save your script! To do so, select File and then Save.
Functions
You have seen that the function c() can be used to combine objects. In general, all function calls look
the same: a function name is always followed by round parentheses. Often the parentheses include
arguments.
Here are two simple examples.
# generate the vector `z`
z <- seq(from = 1, to = 5, by = 1)
# compute the mean of the entries in `z`
mean(z)
#> [1] 3
In the first line we use a function called seq() to create the exact same vector as we did in the
previous section, calling it z. The function takes on the arguments from, to and by which should be
self-explanatory. The function mean() computes the arithmetic mean of its argument x. Since we pass
the vector z as the argument x, the result is 3!
If you are not sure which arguments a function expects, you may consult the function’s documentation.
Let’s say we are not sure how the arguments required for seq() work. We then type ?seq in the
console. By hitting return, the documentation page for that function pops up in the lower right pane
of RStudio. In there, the section Arguments holds the information we seek. On the bottom of almost
every help page you find examples on how to use the corresponding functions. This is very helpful for
beginners and we recommend to have a look.
Of course, all of the commands presented above also work in interactive widgets throughout the book.
You may try them below.
This interactive application is only available in the HTML version.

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
