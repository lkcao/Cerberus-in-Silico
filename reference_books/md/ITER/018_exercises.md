# A Review of Statistics using R > Exercises

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 75-76. Cite as [ITER/018_exercises.md p.N].

<!-- p.75 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
74
−3
−2
−1
0
1
2
−4
−2
0
2
Correlation = 0.81
X
Y
−4
−2
0
2
−4
−2
0
2
4
Correlation = −0.81
X
Y
−2
−1
0
1
2
−3
−2
−1
0
1
2
Correlation = 0
X
Y
−3
−2
−1
0
1
2
3
−10
−8
−6
−4
−2
0
2
Correlation = 0
X
Y
3.8
Exercises
This interactive part of the book is only available in the HTML version.

<!-- p.76 -->
Chapter 4
Linear Regression with One
Regressor
This chapter introduces the basics in linear regression and shows how to perform regression analysis
in R. In linear regression, the aim is to model the relationship between a dependent variable Y and
one or more explanatory variables denoted by X1, X2, . . . , Xk. Following the book we will focus on the
concept of simple linear regression throughout the whole chapter. In simple linear regression, there is
just one explanatory variable X1. If, for example, a school cuts its class sizes by hiring new teachers,
that is, the school lowers X1, the student-teacher ratios of its classes, how would this affect Y , the
performance of the students involved in a standardized test? With linear regression we can not only
examine whether the student-teacher ratio does have an impact on the test results but we can also
learn about the direction and the strength of this effect.
The following packages are needed for reproducing the code presented in this chapter:
• AER - accompanies the Book Applied Econometrics with R Kleiber and Zeileis (2008a) and provides
useful functions and data sets.
• MASS - a collection of functions for applied statistics.
Make sure these are installed before you go ahead and try to replicate the examples. The safest way to
do so is by checking whether the following code chunk executes without any errors.
library(AER)
library(MASS)
4.1
Simple Linear Regression
To start with an easy example, consider the following combinations of average test score and the average
student-teacher ratio in some fictional school districts.
To work with these data in R we begin by generating two vectors: one for the student-teacher ratios
1
2
3
4
5
6
7
TestScore
680
640
670
660
630
660.0
635
STR
15
17
19
20
22
23.5
25
75
