# 4 Ordered and unordered factors

Source: R Core Team, An Introduction to R (R manual). PDF pages 22-24. Cite as [Rintro/006_4_ordered_and_unordered_factors.md p.N].

<!-- p.22 -->
16
4 Ordered and unordered factors
A factor is a vector object used to specify a discrete classification (grouping) of the components
of other vectors of the same length. R provides both ordered and unordered factors. While the
“real” application of factors is with model formulae (see Section 11.1.1 [Contrasts], page 52), we
here look at a specific example.
4.1 A specific example
Suppose, for example, we have a sample of 30 tax accountants from all the states and territories
of Australia1 and their individual state of origin is specified by a character vector of state
mnemonics as
> state <- c("tas", "sa",
"qld", "nsw", "nsw", "nt",
"wa",
"wa",
"qld", "vic", "nsw", "vic", "qld", "qld", "sa",
"tas",
"sa",
"nt",
"wa",
"vic", "qld", "nsw", "nsw", "wa",
"sa",
"act", "nsw", "vic", "vic", "act")
Notice that in the case of a character vector, “sorted” means sorted in alphabetical order.
A factor is similarly created using the factor() function:
> statef <- factor(state)
The print() function handles factors slightly differently from other objects:
> statef
[1] tas sa
qld nsw nsw nt
wa
wa
qld vic nsw vic qld qld sa
[16] tas sa
nt
wa
vic qld nsw nsw wa
sa
act nsw vic vic act
Levels:
act nsw nt qld sa tas vic wa
To find out the levels of a factor the function levels() can be used.
> levels(statef)
[1] "act" "nsw" "nt"
"qld" "sa"
"tas" "vic" "wa"
4.2 The function tapply() and ragged arrays
To continue the previous example, suppose we have the incomes of the same tax accountants in
another vector (in suitably large units of money)
> incomes <- c(60, 49, 40, 61, 64, 60, 59, 54, 62, 69, 70, 42, 56,
61, 61, 61, 58, 51, 48, 65, 49, 49, 41, 48, 52, 46,
59, 46, 58, 43)
To calculate the sample mean income for each state we can now use the special function
tapply():
> incmeans <- tapply(incomes, statef, mean)
giving a means vector with the components labelled by the levels
act
nsw
nt
qld
sa
tas
vic
wa
44.500 57.333 55.500 53.600 55.000 60.500 56.000 52.250
The function tapply() is used to apply a function, here mean(), to each group of components
of the first argument, here incomes, defined by the levels of the second component, here statef2
1 Readers should note that there are eight states and territories in Australia, namely the Australian Capital
Territory, New South Wales, the Northern Territory, Queensland, South Australia, Tasmania, Victoria and
Western Australia.
2 Note that tapply() also works in this case when its second argument is not a factor, e.g., ‘tapply(incomes,
state)’, and this is true for quite a few other functions, since arguments are coerced to factors when necessary
(using as.factor()).

<!-- p.23 -->
Chapter 4: Ordered and unordered factors
17
, as if they were separate vector structures. The result is a structure of the same length as the
levels attribute of the factor containing the results. The reader should consult the help document
for more details.
Suppose further we needed to calculate the standard errors of the state income means. To do
this we need to write an R function to calculate the standard error for any given vector. Since
there is an builtin function var() to calculate the sample variance, such a function is a very
simple one liner, specified by the assignment:
> stdError <- function(x) sqrt(var(x)/length(x))
(Writing functions will be considered later in Chapter 10 [Writing your own functions], page 41.
Note that R’s a builtin function sd() is something different.) After this assignment, the standard
errors are calculated by
> incster <- tapply(incomes, statef, stdError)
and the values calculated are then
> incster
act
nsw
nt
qld
sa tas
vic
wa
1.5 4.3102 4.5 4.1061 2.7386 0.5 5.244 2.6575
As an exercise you may care to find the usual 95% confidence limits for the state mean
incomes. To do this you could use tapply() once more with the length() function to find
the sample sizes, and the qt() function to find the percentage points of the appropriate t-
distributions. (You could also investigate R’s facilities for t-tests.)
The function tapply() can also be used to handle more complicated indexing of a vector
by multiple categories. For example, we might wish to split the tax accountants by both state
and sex. However in this simple instance (just one factor) what happens can be thought of as
follows. The values in the vector are collected into groups corresponding to the distinct entries
in the factor. The function is then applied to each of these groups individually. The value is a
vector of function results, labelled by the levels attribute of the factor.
The combination of a vector and a labelling factor is an example of what is sometimes called
a ragged array, since the subclass sizes are possibly irregular. When the subclass sizes are all
the same the indexing may be done implicitly and much more efficiently, as we see in the next
section.
4.3 Ordered factors
The levels of factors are stored in alphabetical order, or in the order they were specified to
factor if they were specified explicitly.
Sometimes the levels will have a natural ordering that we want to record and want our
statistical analysis to make use of. The ordered() function creates such ordered factors but
is otherwise identical to factor. For most purposes the only difference between ordered and
unordered factors is that the former are printed showing the ordering of the levels, but the
contrasts generated for them in fitting linear models are different.

<!-- p.24 -->
18
5 Arrays and matrices
5.1 Arrays
An array can be considered as a multiply subscripted collection of data entries, for example
numeric.
R allows simple facilities for creating and handling arrays, and in particular the
special case of matrices.
A dimension vector is a vector of non-negative integers. If its length is k then the array is
k-dimensional, e.g. a matrix is a 2-dimensional array. The dimensions are indexed from one up
to the values given in the dimension vector.
A vector can be used by R as an array only if it has a dimension vector as its dim attribute.
Suppose, for example, z is a vector of 1500 elements. The assignment
> dim(z) <- c(3,5,100)
gives it the dim attribute that allows it to be treated as a 3 by 5 by 100 array.
Other functions such as matrix() and array() are available for simpler and more natural
looking assignments, as we shall see in Section 5.4 [The array() function], page 20.
The values in the data vector give the values in the array in the same order as they would
occur in FORTRAN, that is “column major order,” with the first subscript moving fastest and
the last subscript slowest.
For example if the dimension vector for an array, say a, is c(3,4,2) then there are 3 × 4 ×
2 = 24 entries in a and the data vector holds them in the order a[1,1,1], a[2,1,1], ...,
a[2,4,2], a[3,4,2].
Arrays can be one-dimensional: such arrays are usually treated in the same way as vectors
(including when printing), but the exceptions can cause confusion.
5.2 Array indexing. Subsections of an array
Individual elements of an array may be referenced by giving the name of the array followed by
the subscripts in square brackets, separated by commas.
More generally, subsections of an array may be specified by giving a sequence of index vectors
in place of subscripts; however if any index position is given an empty index vector, then the full
range of that subscript is taken.
Continuing the previous example, a[2,,] is a 4 × 2 array with dimension vector c(4,2) and
data vector containing the values
c(a[2,1,1], a[2,2,1], a[2,3,1], a[2,4,1],
a[2,1,2], a[2,2,2], a[2,3,2], a[2,4,2])
in that order. a[,,] stands for the entire array, which is the same as omitting the subscripts
entirely and using a alone.
For any array, say Z, the dimension vector may be referenced explicitly as dim(Z) (on either
side of an assignment).
Also, if an array name is given with just one subscript or index vector, then the corresponding
values of the data vector only are used; in this case the dimension vector is ignored. This is not
the case, however, if the single index is not a vector but itself an array, as we next discuss.
