# Linear Regression with One Regressor > Estimating the Coefficients of the Linear Regression Model

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 78-84. Cite as [ITER/021_estimating_the_coefficients_of_the_linear_regres.md p.N].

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

<!-- p.79 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
78
##
## # load the AER package
library(AER)
# load the the data set in the workspace
data(CASchools)
Once a package has been installed it is available for use at further occasions when invoked with
library() — there is no need to run install.packages() again!
It is interesting to know what kind of object we are dealing with. class() returns the class of an
object. Depending on the class of an object some functions (for example plot() and summary())
behave differently.
Let us check the class of the object CASchools.
class(CASchools)
#> [1] "data.frame"
It turns out that CASchools is of class data.frame which is a convenient format to work with, especially
for performing regression analysis.
With help of head() we get a first overview of our data. This function shows only the first 6 rows of
the data set which prevents an overcrowded console output.
Press ctrl + L to clear the console. This command deletes any code that has been typed
in and executed by you or printed to the console by R functions. The good news is that
anything else is left untouched. You neither lose defined variables etc. nor the code history.
It is still possible to recall previously executed R commands using the up and down keys. If
you are working in RStudio, press ctrl + Up on your keyboard (CMD + Up on a Mac) to
review a list of previously entered commands.
head(CASchools)
#>
district
school
county grades students teachers
#> 1
75119
Sunol Glen Unified Alameda
KK-08
195
10.90
#> 2
61499
Manzanita Elementary
Butte
KK-08
240
11.15
#> 3
61549
Thermalito Union Elementary
Butte
KK-08
1550
82.90
#> 4
61457 Golden Feather Union Elementary
Butte
KK-08
243
14.00
#> 5
61523
Palermo Union Elementary
Butte
KK-08
1335
71.50
#> 6
62042
Burrel Union Elementary
Fresno
KK-08
137
6.40
#>
calworks
lunch computer expenditure
income
english
read
math
#> 1
0.5102
2.0408
67
6384.911 22.690001
0.000000 691.6 690.0
#> 2
15.4167 47.9167
101
5099.381
9.824000
4.583333 660.5 661.9
#> 3
55.0323 76.3226
169
5501.955
8.978000 30.000002 636.3 650.9
#> 4
36.4754 77.0492
85
7101.831
8.978000
0.000000 651.9 643.5
#> 5
33.1086 78.4270
171
5235.988
9.080333 13.857677 641.8 639.9
#> 6
12.3188 86.9565
25
5580.147 10.415000 12.408759 605.7 605.4
We find that the data set consists of plenty of variables and that most of them are numeric.
By the way: an alternative to class() and head() is str() which is deduced from ‘structure’ and
gives a comprehensive overview of the object. Try!
Turning back to CASchools, the two variables we are interested in (i.e., average test score and the

<!-- p.80 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
79
student-teacher ratio) are not included. However, it is possible to calculate both from the provided
data. To obtain the student-teacher ratios, we simply divide the number of students by the number of
teachers. The average test score is the arithmetic mean of the test score for reading and the score of
the math test. The next code chunk shows how the two variables can be constructed as vectors and
how they are appended to CASchools.
# compute STR and append it to CASchools
CASchools$STR <- CASchools$students/CASchools$teachers
# compute TestScore and append it to CASchools
CASchools$score <- (CASchools$read + CASchools$math)/2
If we ran head(CASchools) again we would find the two variables of interest as additional columns
named STR and score (check this!).
Table 4.1 from the textbook summarizes the distribution of test scores and student-teacher ratios.
There are several functions which can be used to produce similar results, e.g.,
• mean() (computes the arithmetic mean of the provided numbers),
• sd() (computes the sample standard deviation),
• quantile() (returns a vector of the specified sample quantiles for the data).
The next code chunk shows how to achieve this. First, we compute summary statistics on the columns
STR and score of CASchools. In order to get nice output we gather the measures in a data.frame
named DistributionSummary.
# compute sample averages of STR and score
avg_STR <- mean(CASchools$STR)
avg_score <- mean(CASchools$score)
# compute sample standard deviations of STR and score
sd_STR <- sd(CASchools$STR)
sd_score <- sd(CASchools$score)
# set up a vector of percentiles and compute the quantiles
quantiles <- c(0.10, 0.25, 0.4, 0.5, 0.6, 0.75, 0.9)
quant_STR <- quantile(CASchools$STR, quantiles)
quant_score <- quantile(CASchools$score, quantiles)
# gather everything in a data.frame
DistributionSummary <- data.frame(Average = c(avg_STR, avg_score),
StandardDeviation = c(sd_STR, sd_score),
quantile = rbind(quant_STR, quant_score))
# print the summary to the console
DistributionSummary
#>
Average StandardDeviation quantile.10. quantile.25. quantile.40.
#> quant_STR
19.64043
1.891812
17.3486
18.58236
19.26618
#> quant_score 654.15655
19.053347
630.3950
640.05000
649.06999
#>
quantile.50. quantile.60. quantile.75. quantile.90.
#> quant_STR
19.72321
20.0783
20.87181
21.86741
#> quant_score
654.45000
659.4000
666.66249
678.85999
As for the sample data, we use plot(). This allows us to detect characteristics of our data, such as

<!-- p.81 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
80
outliers which are harder to discover by looking at mere numbers. This time we add some additional
arguments to the call of plot().
The first argument in our call of plot(), score ~ STR, is again a formula that states variables on
the y- and the x-axis. However, this time the two variables are not saved in separate vectors but are
columns of CASchools. Therefore, R would not find them without the argument data being correctly
specified. data must be in accordance with the name of the data.frame to which the variables belong
to, in this case CASchools. Further arguments are used to change the appearance of the plot: main
adds a title, xlab and ylab add custom labels to both axes.
plot(score ~ STR,
data = CASchools,
main = "Scatterplot of Test Score and STR",
xlab = "STR (X)",
ylab = "Test Score (Y)")
14
16
18
20
22
24
26
620
660
700
Scatterplot of Test Score and STR
STR (X)
Test Score (Y)
The plot (Figure 4.2 in the book) shows the scatterplot of all observations on the student-teacher ratio
and test score. We see that the points are strongly scattered, and that the variables are negatively
correlated. That is, we expect to observe lower test scores in bigger classes.
The function cor() (see ?cor for further info) can be used to compute the correlation between two
numeric vectors.
cor(CASchools$STR, CASchools$score)
#> [1] -0.2263627
As the scatterplot already suggests, the correlation is negative but rather weak.
The task we are currently facing is to find a line that best fits the data. We could opt for graphical
inspection and correlation analysis and then select the best fitting line by eyeballing. However, this
would be rather subjective: different observers would draw different regression lines. On this account,
we are interested in techniques that are less arbitrary. Such a technique is given by ordinary least
squares (OLS) estimation.

<!-- p.82 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
81
The Ordinary Least Squares Estimator
The OLS estimator chooses the regression coefficients such that the estimated regression line is as
“close” as possible to the observed data points. Here, closeness is measured by the sum of the squared
mistakes made in predicting Y given X. Let b0 and b1 be some estimators of β0 and β1. Then the sum
of squared estimation mistakes can be expressed as
n
X
i=1
(Yi −b0 −b1Xi)2.
The OLS estimator in the simple regression model is the pair of estimators for intercept and slope
that minimizes the expression above. The derivation of the OLS estimators for both parameters are
presented in Appendix 4.1 of the book. The results are summarized in Key Concept 4.2.
Key Concept 4.2
The OLS Estimator, Predicted Values, and Residuals
The OLS estimators of the slope β1 and the intercept β0 in the simple linear regression model
are
ˆβ1 =
Pn
i=1(Xi −X)(Yi −Y )
Pn
i=1(Xi −X)2
,
ˆβ0 = Y −ˆβ1X.
The OLS predicted values bYi and residuals ˆui are
bYi = ˆβ0 + ˆβ1Xi,
ˆui = Yi −bYi.
The estimated intercept ˆβ0, the slope parameter ˆβ1 and the residuals (ˆui) are computed from
a sample of n observations of Xi and Yi, i=1,...,n. These are estimates of the unknown true
population intercept (β0), slope (β1), and error term (ui).
There are many possible ways to compute ˆβ0 and ˆβ1 in R. For example, we could implement the formulas
presented in Key Concept 4.2 with two of R’s most basic functions: mean() and sum(). Before doing
so we attach the CASchools dataset.
attach(CASchools) # allows to use the variables contained in CASchools directly
# compute beta_1_hat
beta_1 <- sum((STR - mean(STR)) * (score - mean(score))) / sum((STR - mean(STR))ˆ2)
# compute beta_0_hat
beta_0 <- mean(score) - beta_1 * mean(STR)
# print the results to the console
beta_1
#> [1] -2.279808
beta_0
#> [1] 698.9329

<!-- p.83 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
82
Calling attach(CASchools) enables us to address a variable contained in CASchools by its
name: it is no longer necessary to use the $ operator in conjunction with the dataset: R may
evaluate the variable name directly.
R uses the object in the user environment if this object shares the name of variable contained
in an attached database. However, it is a better practice to always use distinctive names in
order to avoid such (seeming) ambivalences!
Notice that we address variables contained in the attached dataset CASchools directly for
the rest of this chapter!
Of course, there are even more manual ways to perform these tasks. With OLS being one of the most
widely-used estimation techniques, R of course already contains a built-in function named lm() (linear
model) which can be used to carry out regression analysis.
The first argument of the function to be specified is, similar to plot(), the regression formula with the
basic syntax y ~ x where y is the dependent variable and x the explanatory variable. The argument
data determines the data set to be used in the regression. We now revisit the example from the book
where the relationship between the test scores and the class sizes is analyzed. The following code uses
lm() to replicate the results presented in figure 4.3 of the book.
# estimate the model and assign the result to linear_model
linear_model <- lm(score ~ STR, data = CASchools)
# print the standard output of the estimated lm object to the console
linear_model
#>
#> Call:
#> lm(formula = score ~ STR, data = CASchools)
#>
#> Coefficients:
#> (Intercept)
STR
#>
698.93
-2.28
Let us add the estimated regression line to the plot. This time we also enlarge the ranges of both axes
by setting the arguments xlim and ylim.
# plot the data
plot(score ~ STR,
data = CASchools,
main = "Scatterplot of Test Score and STR",
xlab = "STR (X)",
ylab = "Test Score (Y)",
xlim = c(10, 30),
ylim = c(600, 720))
# add the regression line
abline(linear_model)

<!-- p.84 -->
CHAPTER 4. LINEAR REGRESSION WITH ONE REGRESSOR
83
10
15
20
25
30
600
640
680
720
Scatterplot of Test Score and STR
STR (X)
Test Score (Y)
Did you notice that this time, we did not pass the intercept and slope parameters to abline? If you
call abline() on an object of class lm which only contains a single regressor, R draws the regression
line automatically!
4.3
Measures of Fit
After fitting a linear regression model, a natural question is how well the model describes the data.
Visually, this amounts to assessing whether the observations are tightly clustered around the regression
line. Both the coefficient of determination and the standard error of the regression measure how well
the OLS Regression line fits the data.
The Coefficient of Determination
R2, the coefficient of determination, is the fraction of the sample variance of Yi that is explained by Xi.
Mathematically, the R2 can be written as the ratio of the explained sum of squares to the total sum of
squares. The explained sum of squares (ESS) is the sum of squared deviations of the predicted values
ˆYi, from the average of the Yi. The total sum of squares (TSS) is the sum of squared deviations of the
Yi from their average. Thus we have
ESS =
n
X
i=1

ˆYi −Y
2
,
(4.1)
TSS =
n
X
i=1
 Yi −Y
2 ,
(4.2)
R2 = ESS
TSS .
(4.3)
Since TSS = ESS + SSR we can also write
R2 = 1 −SSR
TSS ,
