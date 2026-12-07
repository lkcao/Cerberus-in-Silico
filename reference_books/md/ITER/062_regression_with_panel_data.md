# Regression with Panel Data

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 225-226. Cite as [ITER/062_regression_with_panel_data.md p.N].

<!-- p.225 -->
Chapter 10
Regression with Panel Data
Regression using panel data may mitigate omitted variable bias when there is no information on
variables that correlate with both the regressors of interest and the dependent variable and if these
variables are constant in the time dimension or across entities. When panel data is available, panel
regression methods can be used to improve upon multiple regression models. This is because multiple
regression models may produce results that lack internal validity in such a setting, as discussed in
Chapter 9.
This chapter covers the following topics:
• notation for panel data,
• fixed effects regression using time and/or entity fixed effects,
• computation of standard errors in fixed effects regression models.
Following the book, for applications we make use of the dataset Fatalities from the AER package
(Kleiber and Zeileis, 2008b) which is a panel dataset reporting annual state level observations on U.S.
traffic fatalities for the period 1982 through 1988. The applications analyze if there are effects of alcohol
taxes and drunk driving laws on road fatalities and, if present, how strong these effects are.
We introduce plm(), a convenient R function that enables us to estimate linear panel regression models
which comes with the package plm (Croissant et al., 2023). Usage of plm() is very similar as for
the function lm() which we have used throughout the previous chapters for estimation of simple and
multiple regression models.
The following packages and their dependencies are needed for reproduction of the code chunks presented
throughout this chapter on your computer:
• AER
• plm
• stargazer
Check whether the following code chunk runs without any errors.
library(AER)
library(plm)
library(stargazer)
224

<!-- p.226 -->
CHAPTER 10. REGRESSION WITH PANEL DATA
225
10.1
Panel Data
Key Concept 10.1
Notation for Panel Data
In contrast to cross-section data where we have observations on n subjects (entities), panel data
has observations on n entities at T ≥2 time periods. This is denoted as
(Xit, Yit), i = 1, . . . , n
and
t = 1, . . . , T
where the index i refers to the entity while t refers to the time period.
Sometimes panel data is also called longitudinal data as it adds a temporal dimension to cross-sectional
data. Let us have a look at the dataset Fatalities by checking its structure and listing the first few
observations.
# load the packagees and the dataset
library(AER)
library(plm)
data(Fatalities)
# pdata.frame() declares the data as panel data.
Fatalities<- pdata.frame(Fatalities, index = c("state", "year"))
# obtain the dimension and inspect the structure
is.data.frame(Fatalities)
#> [1] TRUE
dim(Fatalities)
#> [1] 336
34
str(Fatalities)
#> Classes 'pdata.frame' and 'data.frame':
336 obs. of
34 variables:
#>
$ state
: Factor w/ 48 levels "al","az","ar",..: 1 1 1 1 1 1 1 2 2 2 ...
#>
..- attr(*, "names")= chr [1:336] "al-1982" "al-1983" "al-1984" "al-1985" ...
#>
..- attr(*, "index")=Classes 'pindex' and 'data.frame':
336 obs. of
2 variables:
#>
.. ..$ state: Factor w/ 48 levels "al","az","ar",..: 1 1 1 1 1 1 1 2 2 2 ...
#>
.. ..$ year : Factor w/ 7 levels "1982","1983",..: 1 2 3 4 5 6 7 1 2 3 ...
#>
$ year
: Factor w/ 7 levels "1982","1983",..: 1 2 3 4 5 6 7 1 2 3 ...
#>
..- attr(*, "names")= chr [1:336] "al-1982" "al-1983" "al-1984" "al-1985" ...
#>
..- attr(*, "index")=Classes 'pindex' and 'data.frame':
336 obs. of
2 variables:
#>
.. ..$ state: Factor w/ 48 levels "al","az","ar",..: 1 1 1 1 1 1 1 2 2 2 ...
#>
.. ..$ year : Factor w/ 7 levels "1982","1983",..: 1 2 3 4 5 6 7 1 2 3 ...
#>
$ spirits
: 'pseries' Named num
1.37 1.36 1.32 1.28 1.23 ...
#>
..- attr(*, "names")= chr [1:336] "al-1982" "al-1983" "al-1984" "al-1985" ...
#>
..- attr(*, "index")=Classes 'pindex' and 'data.frame':
336 obs. of
2 variables:
#>
.. ..$ state: Factor w/ 48 levels "al","az","ar",..: 1 1 1 1 1 1 1 2 2 2 ...
#>
.. ..$ year : Factor w/ 7 levels "1982","1983",..: 1 2 3 4 5 6 7 1 2 3 ...
#>
$ unemp
: 'pseries' Named num
14.4 13.7 11.1 8.9 9.8 ...
#>
..- attr(*, "names")= chr [1:336] "al-1982" "al-1983" "al-1984" "al-1985" ...
#>
..- attr(*, "index")=Classes 'pindex' and 'data.frame':
336 obs. of
2 variables:
#>
.. ..$ state: Factor w/ 48 levels "al","az","ar",..: 1 1 1 1 1 1 1 2 2 2 ...
#>
.. ..$ year : Factor w/ 7 levels "1982","1983",..: 1 2 3 4 5 6 7 1 2 3 ...
#>
$ income
: 'pseries' Named num
10544 10733 11109 11333 11662 ...
#>
..- attr(*, "names")= chr [1:336] "al-1982" "al-1983" "al-1984" "al-1985" ...
