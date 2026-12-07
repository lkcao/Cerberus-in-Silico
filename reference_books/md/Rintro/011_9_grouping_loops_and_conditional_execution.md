# 9 Grouping, loops and conditional execution

Source: R Core Team, An Introduction to R (R manual). PDF pages 45-47. Cite as [Rintro/011_9_grouping_loops_and_conditional_execution.md p.N].

<!-- p.45 -->
39
9 Grouping, loops and conditional execution
9.1 Grouped expressions
R is an expression language in the sense that its only command type is a function or expression
which returns a result. Even an assignment is an expression whose result is the value assigned,
and it may be used wherever any expression may be used; in particular multiple assignments
are possible.
Commands may be grouped together in braces, {expr_1; ...; expr_m}, in which case the
value of the group is the result of the last expression in the group evaluated. Since such a group
is also an expression it may, for example, be itself included in parentheses and used as part of
an even larger expression, and so on.
9.2 Control statements
9.2.1 Conditional execution: if statements
The language has available a conditional construction of the form
> if (expr_1) expr_2 else expr_3
where expr 1 must evaluate to a single logical value and the result of the entire expression is
then evident.
The “short-circuit” operators && and || are often used as part of the condition in an if
statement. Whereas & and | apply element-wise to vectors, && and || apply to vectors of length
one, and only evaluate their second argument if necessary.
There is a vectorized version of the if/else construct, the ifelse function. This has the
form ifelse(condition, a, b) and returns a vector of the same length as condition, with
elements a[i] if condition[i] is true, otherwise b[i] (where a and b are recycled as necessary).
9.2.2 Repetitive execution: for loops, repeat and while
There is also a for loop construction which has the form
> for (name in expr_1) expr_2
where name is the loop variable. expr 1 is a vector expression, (often a sequence like 1:20), and
expr 2 is often a grouped expression with its sub-expressions written in terms of the dummy
name. expr 2 is repeatedly evaluated as name ranges through the values in the vector result of
expr 1.
As an example, suppose ind is a vector of class indicators and we wish to produce separate
plots of y versus x within classes. One possibility here is to use coplot(),1 which will produce
an array of plots corresponding to each level of the factor. Another way to do this, now putting
all plots on the one display, is as follows:
> xc <- split(x, ind)
> yc <- split(y, ind)
> for (i in 1:length(yc)) {
plot(xc[[i]], yc[[i]])
abline(lsfit(xc[[i]], yc[[i]]))
}
(Note the function split() which produces a list of vectors obtained by splitting a larger
vector according to the classes specified by a factor. This is a useful function, mostly used in
connection with boxplots. See the help facility for further details.)
1 to be discussed later, or use xyplot from package lattice (https://CRAN.R-project.org/package=lattice).

<!-- p.46 -->
Chapter 9: Grouping, loops and conditional execution
40
Warning: for() loops are used in R code much less often than in compiled languages.
Code that takes a ‘whole object’ view is likely to be both clearer and faster in R.
Other looping facilities include the
> repeat expr
statement and the
> while (condition) expr
statement.
The break statement can be used to terminate any loop, possibly abnormally. This is the
only way to terminate repeat loops.
The next statement can be used to discontinue one particular cycle and skip to the “next”.
Control statements are most often used in connection with functions which are discussed in
Chapter 10 [Writing your own functions], page 41, and where more examples will emerge.

<!-- p.47 -->
41
10 Writing your own functions
As we have seen informally along the way, the R language allows the user to create objects of
mode function. These are true R functions that are stored in a special internal form and may be
used in further expressions and so on. In the process, the language gains enormously in power,
convenience and elegance, and learning to write useful functions is one of the main ways to make
your use of R comfortable and productive.
It should be emphasized that most of the functions supplied as part of the R system, such
as mean(), var(), postscript() and so on, are themselves written in R and thus do not differ
materially from user written functions.
A function is defined by an assignment of the form
> name <- function(arg_1, arg_2, ...) expression
The expression is an R expression, (usually a grouped expression), that uses the arguments,
arg i, to calculate a value. The value of the expression is the value returned for the function.
A call to the function then usually takes the form name(expr_1, expr_2, ...) and may
occur anywhere a function call is legitimate.
10.1 Simple examples
As a first example, consider a function to calculate the two sample t-statistic, showing “all the
steps”. This is an artificial example, of course, since there are other, simpler ways of achieving
the same end.
The function is defined as follows:
> twosam <- function(y1, y2) {
n1
<- length(y1); n2
<- length(y2)
yb1 <- mean(y1);
yb2 <- mean(y2)
s1
<- var(y1);
s2
<- var(y2)
s <- ((n1-1)*s1 + (n2-1)*s2)/(n1+n2-2)
tst <- (yb1 - yb2)/sqrt(s*(1/n1 + 1/n2))
tst
}
With this function defined, you could perform two sample t-tests using a call such as
> tstat <- twosam(data$male, data$female); tstat
As a second example, consider a function to emulate directly the Matlab backslash com-
mand, which returns the coefficients of the orthogonal projection of the vector y onto the column
space of the matrix, X. (This is ordinarily called the least squares estimate of the regression
coefficients.) This would ordinarily be done with the qr() function; however this is sometimes
a bit tricky to use directly and it pays to have a simple function such as the following to use it
safely.
Thus given a n by 1 vector y and an n by p matrix X then X\y is defined as (XTX)−XTy,
where (XTX)−is a generalized inverse of X′X.
> bslash <- function(X, y) {
X <- qr(X)
qr.coef(X, y)
}
After this object is created it may be used in statements such as
> regcoeff <- bslash(Xmat, yvar)
and so on.
