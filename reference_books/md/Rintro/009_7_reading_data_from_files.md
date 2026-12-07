# 7 Reading data from files

Source: R Core Team, An Introduction to R (R manual). PDF pages 36-39. Cite as [Rintro/009_7_reading_data_from_files.md p.N].

<!-- p.36 -->
30
7 Reading data from files
Large data objects will usually be read as values from external files rather than entered during
an R session at the keyboard. R input facilities are simple and their requirements are fairly
strict and even rather inflexible. There is a clear presumption by the designers of R that you
will be able to modify your input files using other tools, such as file editors or Perl1 to fit in
with the requirements of R. Generally this is very simple.
If variables are to be held mainly in data frames, as we strongly suggest they should be, an
entire data frame can be read directly with the read.table() function. There is also a more
primitive input function, scan(), that can be called directly.
For more details on importing data into R and also exporting data, see R Data Im-
port/Export.
7.1 The read.table() function
To read an entire data frame directly, the external file will normally have a special form.
• The first line of the file should have a name for each variable in the data frame.
• Each additional line of the file has as its first item a row label and the values for each
variable.
If the file has one fewer item in its first line than in its second, this arrangement is presumed
to be in force. So the first few lines of a file to be read as a data frame might look as follows.


Input file form with names and row labels:
Price
Floor
Area
Rooms
Age
Cent.heat
01
52.00
111.0
830
5
6.2
no
02
54.75
128.0
710
5
7.5
no
03
57.50
101.0
1000
5
4.2
no
04
57.50
131.0
690
6
8.8
no
05
59.75
93.0
900
5
1.9
yes
...

	
By default numeric items (except row labels) are read as numeric variables and non-numeric
variables, such as Cent.heat in the example, as character variables. This can be changed if
necessary.
The function read.table() can then be used to read the data frame directly
> HousePrice <- read.table("houses.data")
Often you will want to omit including the row labels directly and use the default labels. In
this case the file may omit the row label column as in the following.
1 Under UNIX, the utilities sed or awk can be used.

<!-- p.37 -->
Chapter 7: Reading data from files
31


Input file form without row labels:
Price
Floor
Area
Rooms
Age
Cent.heat
52.00
111.0
830
5
6.2
no
54.75
128.0
710
5
7.5
no
57.50
101.0
1000
5
4.2
no
57.50
131.0
690
6
8.8
no
59.75
93.0
900
5
1.9
yes
...

	
The data frame may then be read as
> HousePrice <- read.table("houses.data", header=TRUE)
where the header=TRUE option specifies that the first line is a line of headings, and hence, by
implication from the form of the file, that no explicit row labels are given.
7.2 The scan() function
Suppose the data vectors are of equal length and are to be read in parallel. Further suppose
that there are three vectors, the first of mode character and the remaining two of mode numeric,
and the file is input.dat. The first step is to use scan() to read in the three vectors as a list,
as follows
> inp <- scan("input.dat", list("",0,0))
The second argument is a dummy list structure that establishes the mode of the three vectors
to be read. The result, held in inp, is a list whose components are the three vectors read in. To
separate the data items into three separate vectors, use assignments like
> label <- inp[[1]]; x <- inp[[2]]; y <- inp[[3]]
More conveniently, the dummy list can have named components, in which case the names
can be used to access the vectors read in. For example
> inp <- scan("input.dat", list(id="", x=0, y=0))
If you wish to access the variables separately they may either be re-assigned to variables in
the working frame:
> label <- inp$id; x <- inp$x; y <- inp$y
or the list may be attached at position 2 of the search path (see Section 6.3.4 [Attaching arbitrary
lists], page 28).
If the second argument is a single value and not a list, a single vector is read in, all components
of which must be of the same mode as the dummy value.
> X <- matrix(scan("light.dat", 0), ncol=5, byrow=TRUE)
There are more elaborate input facilities available and these are detailed in the manuals.
7.3 Accessing builtin datasets
Around 100 datasets are supplied with R (in package datasets), and others are available in
packages (including the recommended packages supplied with R). To see the list of datasets
currently available use
data()
All the datasets supplied with R are available directly by name. However, many packages still
use the obsolete convention in which data was also used to load datasets into R, for example
data(infert)

<!-- p.38 -->
Chapter 7: Reading data from files
32
and this can still be used with the standard packages (as in this example). In most cases this
will load an R object of the same name. However, in a few cases it loads several objects, so see
the on-line help for the object to see what to expect.
7.3.1 Loading data from other R packages
To access data from a particular package, use the package argument, for example
data(package="rpart")
data(Puromycin, package="datasets")
If a package has been attached by library, its datasets are automatically included in the
search.
User-contributed packages can be a rich source of datasets.
7.4 Editing data
When invoked on a data frame or matrix, edit brings up a separate spreadsheet-like environment
for editing. This is useful for making small changes once a data set has been read. The command
> xnew <- edit(xold)
will allow you to edit your data set xold, and on completion the changed object is assigned
to xnew. If you want to alter the original dataset xold, the simplest way is to use fix(xold),
which is equivalent to xold <- edit(xold).
Use
> xnew <- edit(data.frame())
to enter new data via the spreadsheet interface.

<!-- p.39 -->
33
8 Probability distributions
8.1 R as a set of statistical tables
One convenient use of R is to provide a comprehensive set of statistical tables. Functions are
provided to evaluate the cumulative distribution function P(X ≤x), the probability density
function and the quantile function (given q, the smallest x such that P(X ≤x) > q), and to
simulate from the distribution.
Distribution
R name
additional arguments
beta
beta
shape1, shape2, ncp
binomial
binom
size, prob
Cauchy
cauchy
location, scale
chi-squared
chisq
df, ncp
exponential
exp
rate
F
f
df1, df2, ncp
gamma
gamma
shape, scale
geometric
geom
prob
hypergeometric
hyper
m, n, k
log-normal
lnorm
meanlog, sdlog
logistic
logis
location, scale
negative binomial
nbinom
size, prob
normal
norm
mean, sd
Poisson
pois
lambda
signed rank
signrank
n
Student’s t
t
df, ncp
uniform
unif
min, max
Weibull
weibull
shape, scale
Wilcoxon
wilcox
m, n
Prefix the name given here by ‘d’ for the density, ‘p’ for the CDF, ‘q’ for the quantile function
and ‘r’ for simulation (random deviates). The first argument is x for dxxx, q for pxxx, p for
qxxx and n for rxxx (except for rhyper, rsignrank and rwilcox, for which it is nn). In not
quite all cases is the non-centrality parameter ncp currently available: see the on-line help for
details.
The pxxx and qxxx functions all have logical arguments lower.tail and log.p and the
dxxx ones have log. This allows, e.g., getting the cumulative (or “integrated”) hazard function,
H(t) = −log(1 −F(t)), by
- pxxx(t, ..., lower.tail = FALSE, log.p = TRUE)
or more accurate log-likelihoods (by dxxx(..., log = TRUE)), directly.
In addition there are functions ptukey and qtukey for the distribution of the studentized
range of samples from a normal distribution, and dmultinom and rmultinom for the multino-
mial distribution. Further distributions are available in contributed packages, notably SuppDists
(https://CRAN.R-project.org/package=SuppDists).
Here are some examples
> ## 2-tailed p-value for t distribution
> 2*pt(-2.43, df = 13)
> ## upper 1% point for an F(2, 7) distribution
> qf(0.01, 2, 7, lower.tail = FALSE)
See the on-line help on RNG for how random-number generation is done in R.
