# Linear Regression with One Regressor > Simple Linear Regression

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 76-78. Cite as [ITER/020_simple_linear_regression.md p.N].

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

<!-- p.77 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
76
(STR) and one for test scores (TestScore), both containing the data from the table above.
# Create sample data
STR <- c(15, 17, 19, 20, 22, 23.5, 25)
TestScore <- c(680, 640, 670, 660, 630, 660, 635)
# Print out sample data
STR
#> [1] 15.0 17.0 19.0 20.0 22.0 23.5 25.0
TestScore
#> [1] 680 640 670 660 630 660 635
To build simple linear regression model, we hypothesize that the relationship between dependent and
independent variable is linear, formally:
Y = b · X + a.
For now, let us suppose that the function which relates test score and student-teacher ratio to each
other is
TestScore = 713 −3 × STR.
It is always a good idea to visualize the data you work with. Here, it is suitable to use plot() to
produce a scatterplot with STR on the x-axis and TestScore on the y-axis. Just call plot(y_variable
~ x_variable) whereby y_variable and x_variable are placeholders for the vectors of observations
we want to plot. Furthermore, we might want to add a systematic relationship to the plot. To draw a
straight line, R provides the function abline(). We just have to call this function with arguments a
(representing the intercept) and b (representing the slope) after executing plot() in order to add the
line to our plot.
The following code reproduces Figure 4.1 from the textbook.
# create a scatterplot of the data
plot(TestScore ~ STR,ylab="Test Score",pch=20)
# add the systematic relationship to the plot
abline(a = 713, b = -3)
16
18
20
22
24
630
650
670
STR
Test Score
We find that the line does not touch any of the points although we claimed that it represents the
systematic relationship. The reason for this is randomness. Most of the time there are additional
influences which imply that there is no bivariate relationship between the two variables.

<!-- p.78 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
77
In order to account for these differences between observed data and the systematic relationship, we
extend our model from above by an error term u which captures additional random effects. Put
differently, u accounts for all the differences between the regression line and the actual observed data.
Beside pure randomness, these deviations could also arise from measurement errors or, as will be
discussed later, could be the consequence of leaving out other factors that are relevant in explaining
the dependent variable.
Which other factors are plausible in our example? For one thing, the test scores might be driven by
the teachers’ quality and the background of the students. It is also possible that in some classes, the
students were lucky on the test days and thus achieved higher scores. For now, we will summarize such
influences by an additive component:
TestScore = β0 + β1 × STR + other factors.
Of course this idea is very general as it can be easily extended to other situations that can be described
with a linear model. Hence, the basic linear regression model we will work with is
Yi = β0 + β1Xi + ui.
Key Concept 4.1 summarizes the linear regression model and its terminology.
Key Concept 4.1
Terminology for the Linear Regression Model with a Single Regressor
The linear regression model is
Yi = β0 + β1X1 + ui,
where
• the index i runs over the observations, i = 1, . . . , n;
• Yi is the dependent variable, the regressand, or simply the left-hand variable;
• Xi is the independent variable, the regressor, or simply the right-hand variable;
• Y = β0 + β1X is the population regression line also called the population regression
function;
• β0 is the intercept of the population regression line;
• β1 is the slope of the population regression line;
• ui is the error term.
4.2
Estimating the Coefficients of the Linear Regression Model
In practice, the intercept β0 and slope β1 of the population regression line are unknown. Therefore, we
must employ data to estimate both unknown parameters. In the following, a real world example will
be used to demonstrate how this is achieved. We want to relate test scores to student-teacher ratios
measured in Californian schools. The test score is the district-wide average of reading and math scores
for fifth graders. Again, the class size is measured as the number of students divided by the number of
teachers (the student-teacher ratio). As for the data, the California School data set (CASchools) comes
with an R package called AER, an acronym for Applied Econometrics with R (Kleiber and Zeileis, 2008b).
After installing the package with install.packages("AER") and attaching it with library(AER) the
data set can be loaded using the function data().
## # install the AER package (once)
## install.packages("AER")
