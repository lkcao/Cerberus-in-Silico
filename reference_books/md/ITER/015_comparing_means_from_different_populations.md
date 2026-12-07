# A Review of Statistics using R > Comparing Means from Different Populations

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 68-70. Cite as [ITER/015_comparing_means_from_different_populations.md p.N].

<!-- p.68 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
67
ls(t.test(sampledata))
#>
[1] "alternative" "conf.int"
"data.name"
"estimate"
"method"
#>
[6] "null.value"
"p.value"
"parameter"
"statistic"
"stderr"
Though we find that many items are reported, at the moment we are only interested in computing a
95% confidence set for the mean.
t.test(sampledata)$"conf.int"
#> [1]
9.306651 12.871096
#> attr(,"conf.level")
#> [1] 0.95
This tells us that the 95% confidence interval is
[9.31, 12.87] .
In this example, the computed interval obviously does cover the true µY which we know to be 10.
Let us have a look at the whole standard output produced by t.test().
t.test(sampledata)
#>
#>
One Sample t-test
#>
#> data:
sampledata
#> t = 12.346, df = 99, p-value < 2.2e-16
#> alternative hypothesis: true mean is not equal to 0
#> 95 percent confidence interval:
#>
9.306651 12.871096
#> sample estimates:
#> mean of x
#>
11.08887
We see that t.test() does not only compute a 95% confidence interval but automatically conducts
a two-sided significance test of the hypothesis H0 : µY = 0 at the level of 5% and reports relevant
parameters thereof: the alternative hypothesis, the estimated mean, the resulting t-statistic, the degrees
of freedom of the underlying t-distribution (note that t.test() performs the normal approximation)
and the corresponding p-value. This is very convenient!
In this example, we come to the conclusion that the population mean is significantly different from 0
(which is correct) at the level of 5%, since µY = 0 is not an element of the 95% confidence interval
0̸ ∈[9.31, 12.87] .
We come to an equivalent result when using the p-value rejection rule since
p-value = 2.2 · 10−16 ≪0.05.
3.5
Comparing Means from Different Populations
Suppose you are interested in the means of two different populations, denote them µ1 and µ2. More
specifically, you are interested in whether these population means are different from each other and plan

<!-- p.69 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
68
to use a hypothesis test to verify this on the basis of independent sample data from both populations.
A suitable pair of hypotheses is
H0 : µ1 −µ2 = d0 vs. H1 : µ1 −µ2̸ = d0,
(3.12)
where d0 denotes the hypothesized difference in means (so d0 = 0 when the means are equal, under the
null hypothesis). The book teaches us that H0 can be tested with the t-statistic
t = (Y 1 −Y 2) −d0
SE(Y 1 −Y 2)
(3.13)
where
SE(Y 1 −Y 2) =
s
s2
1
n1
+ s2
2
n2
.
(3.14)
This is called a two sample t-test. For large n1 and n2, (3.13) is standard normal under the null
hypothesis. Analogously to the simple t-test we can compute confidence intervals for the true difference
in population means:
(Y 1 −Y 2) ± 1.96 × SE(Y 1 −Y 2)
is a 95% confidence interval for d. In R, hypotheses as in (3.12) can be tested with t.test(), too. Note
that t.test() chooses d0 = 0 by default. This can be changed by setting the argument mu accordingly.
The subsequent code chunk demonstrates how to perform a two sample t-test in R using simulated data.
# set random seed
set.seed(1)
# draw data from two different populations with equal mean
sample_pop1 <- rnorm(100, 10, 10)
sample_pop2 <- rnorm(100, 10, 20)
# perform a two sample t-test
t.test(sample_pop1, sample_pop2)
#>
#>
Welch Two Sample t-test
#>
#> data:
sample_pop1 and sample_pop2
#> t = 0.872, df = 140.52, p-value = 0.3847
#> alternative hypothesis: true difference in means is not equal to 0
#> 95 percent confidence interval:
#>
-2.338012
6.028083
#> sample estimates:
#> mean of x mean of y
#> 11.088874
9.243838
We find that the two sample t-test does not reject the (true) null hypothesis that d0 = 0.

<!-- p.70 -->
CHAPTER 3. A REVIEW OF STATISTICS USING R
69
3.6
An Application to the Gender Gap of Earnings
This section discusses how to reproduce the results presented in the box The Gender Gap of Earnings
of College Graduates in the United States of the book.
In order to reproduce Table 3.1 of the book you need to download the replication data which are hosted
by Pearson and can be downloaded here. This file contains data that range from 1992 to 2008 and
earnings are reported in prices of 2008.
There are several ways to import the .xlsx-files into R. Our suggestion is the function read_excel()
from the readxl package (Wickham and Bryan, 2023). The package is not a part of R’s base version
and has to be installed manually.
# load the 'readxl' package
library(readxl)
You are now ready to import the dataset. Make sure you use the correct path to import the downloaded
file! In our example, the file is saved in a subfolder of the working directory named data. If you are
not sure what your current working directory is, use getwd(), see also ?getwd. This will give you the
path that points to the place R is currently looking for files to work with.
# import the data into R
cps <- read_excel(path = "data/cps_ch3.xlsx")
Next, install and load the package dyplr (Wickham et al., 2023a). This package provides some handy
functions that simplify data wrangling a lot. It makes use of the %>% operator.
# load the 'dplyr' package
library(dplyr)
First, get an overview over the dataset. Next, use %>% and some functions from the dplyr package to
group the observations by gender and year and compute descriptive statistics for both groups.
# get an overview of the data structure
head(cps)
#> # A tibble: 6 x 3
#>
a_sex
year ahe08
#>
<dbl> <dbl> <dbl>
#> 1
1
1992
17.2
#> 2
1
1992
15.3
#> 3
1
1992
22.9
#> 4
2
1992
13.3
#> 5
1
1992
22.1
#> 6
2
1992
12.2
# group data by gender and year and compute the mean, standard deviation
# and number of observations for each group
avgs <- cps %>%
group_by(a_sex, year) %>%
summarise(mean(ahe08),
sd(ahe08),
n())
# print the results to the console
print(avgs)
#> # A tibble: 10 x 5
