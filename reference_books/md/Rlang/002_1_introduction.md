# 1 Introduction

Source: R Core Team, R Language Definition (R manual). PDF pages 6-7. Cite as [Rlang/002_1_introduction.md p.N].

<!-- p.6 -->
1
1 Introduction
R is a system for statistical computation and graphics. It provides, among other things, a pro-
gramming language, high level graphics, interfaces to other languages and debugging facilities.
This manual details and defines the R language.
The R language is a dialect of S which was designed in the 1980s and has been in widespread
use in the statistical community since. Its principal designer, John M. Chambers, was awarded
the 1998 ACM Software Systems Award for S.
The language syntax has a superficial similarity with C, but the semantics are of the FPL
(functional programming language) variety with stronger affinities with Lisp and APL. In par-
ticular, it allows “computing on the language”, which in turn makes it possible to write functions
that take expressions as input, something that is often useful for statistical modeling and graph-
ics.
It is possible to get quite far using R interactively, executing simple expressions from the
command line. Some users may never need to go beyond that level, others will want to write
their own functions either in an ad hoc fashion to systematize repetitive work or with the
perspective of writing add-on packages for new functionality.
The purpose of this manual is to document the language per se. That is, the objects that it
works on, and the details of the expression evaluation process, which are useful to know when
programming R functions. Major subsystems for specific tasks, such as graphics, are only briefly
described in this manual and will be documented separately.
Although much of the text will equally apply to S, there are also some substantial differences,
and in order not to confuse the issue we shall concentrate on describing R.
The design of the language contains a number of fine points and common pitfalls which may
surprise the user. Most of these are due to consistency considerations at a deeper level, as we
shall explain. There are also a number of useful shortcuts and idioms, which allow the user
to express quite complicated operations succinctly. Many of these become natural once one is
familiar with the underlying concepts. In some cases, there are multiple ways of performing a
task, but some of the techniques will rely on the language implementation, and others work at
a higher level of abstraction. In such cases we shall indicate the preferred usage.
Some familiarity with R is assumed. This is not an introduction to R but rather a pro-
grammers’ reference manual. Other manuals provide complementary information: in particular
An Introduction to R provides an introduction to R and Section “System and foreign language
interfaces” in Writing R Extensions details how to extend R using compiled code.

<!-- p.7 -->
2
2 Objects
In every computer language variables provide a means of accessing the data stored in memory.
R does not provide direct access to the computer’s memory but rather provides a number
of specialized data structures we will refer to as objects. These objects are referred to through
symbols or variables. In R, however, the symbols are themselves objects and can be manipulated
in the same way as any other object. This is different from many other languages and has wide
ranging effects.
In this chapter we provide preliminary descriptions of the various data structures provided
in R. More detailed discussions of many of them will be found in the subsequent chapters. The
R specific function typeof returns the type of an R object. Note that in the C code underlying
R, all objects are pointers to a structure with typedef SEXPREC; the different R data types are
represented in C by SEXPTYPE, which determines how the information in the various parts of
the structure is used.
The following table describes the possible values returned by typeof and what they are.
"NULL"
NULL
"symbol"
a variable name
"pairlist"
a pairlist object (mainly internal)
"closure"
a function
"environment"
an environment
"promise"
an object used to implement lazy evaluation
"language"
an R language construct
"special"
an internal function that does not evaluate its arguments
"builtin"
an internal function that evaluates its arguments
"char"
a ‘scalar’ string object (internal only) ***
"logical"
a vector containing logical values
"integer"
a vector containing integer values
"double"
a vector containing real values
"complex"
a vector containing complex values
"character"
a vector containing character values
"..."
the special variable length argument ***
"any"
a special type that matches all types: there are no objects
of this type
"expression"
an expression object
"list"
a list
"bytecode"
byte code (internal only) ***
"externalptr"
an external pointer object
"weakref"
a weak reference object
"raw"
a vector containing bytes
"S4"
an S4 object which is not a simple object
Users cannot easily get hold of objects of types marked with a ‘***’.
Function mode gives information about the mode of an object in the sense of Becker, Cham-
bers & Wilks (1988), and is more compatible with other implementations of the S language.
Finally, the function storage.mode returns the storage mode of its argument in the sense of
Becker et al. (1988). It is generally used when calling functions written in another language,
such as C or FORTRAN, to ensure that R objects have the data type expected by the routine
being called. (In the S language, vectors with integer or real values are both of mode "numeric",
so their storage modes need to be distinguished.)
> x <- 1:3
> typeof(x)
