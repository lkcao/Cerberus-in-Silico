# 1 Introduction and preliminaries

Source: R Core Team, An Introduction to R (R manual). PDF pages 8-13. Cite as [Rintro/003_1_introduction_and_preliminaries.md p.N].

<!-- p.8 -->
2
1 Introduction and preliminaries
1.1 The R environment
R is an integrated suite of software facilities for data manipulation, calculation and graphical
display. Among other things it has
• an effective data handling and storage facility,
• a suite of operators for calculations on arrays, in particular matrices,
• a large, coherent, integrated collection of intermediate tools for data analysis,
• graphical facilities for data analysis and display either directly at the computer or on hard-
copy, and
• a well developed, simple and effective programming language (called ‘S’) which includes
conditionals, loops, user defined recursive functions and input and output facilities. (Indeed
most of the system supplied functions are themselves written in the S language.)
The term “environment” is intended to characterize it as a fully planned and coherent system,
rather than an incremental accretion of very specific and inflexible tools, as is frequently the
case with other data analysis software.
R is very much a vehicle for newly developing methods of interactive data analysis. It has
developed rapidly, and has been extended by a large collection of packages.
However, most
programs written in R are essentially ephemeral, written for a single piece of data analysis.
1.2 Related software and documentation
R can be regarded as an implementation of the S language which was developed at Bell Labora-
tories by Rick Becker, John Chambers and Allan Wilks, and also forms the basis of the S-Plus
systems.
The evolution of the S language is characterized by four books by John Chambers and
coauthors. For R, the basic reference is The New S Language: A Programming Environment
for Data Analysis and Graphics by Richard A. Becker, John M. Chambers and Allan R. Wilks.
The new features of the 1991 release of S are covered in Statistical Models in S edited by John
M. Chambers and Trevor J. Hastie. The formal methods and classes of the methods package are
based on those described in Programming with Data by John M. Chambers. See [References],
page 92, for precise references.
There are now a number of books which describe how to use R for data analysis and statistics,
and documentation for S/S-Plus can typically be used with R, keeping the differences between
the S implementations in mind. See Section “What documentation exists for R?” in R FAQ for
more information.
1.3 R and statistics
Our introduction to the R environment did not mention statistics, yet many people use R as a
statistics system. We prefer to think of it of an environment within which many classical and
modern statistical techniques have been implemented. A few of these are built into the base R
environment, but many are supplied as packages. There are about 25 packages supplied with
R (called “standard” and “recommended” packages) and many more are available through the
CRAN family of Internet sites (via https://CRAN.R-project.org) and elsewhere. More details
on packages are given later (see Chapter 13 [Packages], page 75).
Most classical statistics and much of the latest methodology is available for use with R, but
users may need to be prepared to do a little work to find it.

<!-- p.9 -->
Chapter 1: Introduction and preliminaries
3
There is an important difference in philosophy between S (and hence R) and the other
main statistical systems. In S a statistical analysis is normally done as a series of steps, with
intermediate results being stored in objects. Thus whereas SAS and SPSS will give copious
output from a regression or discriminant analysis, R will give minimal output and store the
results in a fit object for subsequent interrogation by further R functions.
1.4 R and the window system
The most convenient way to use R is at a graphics workstation running a windowing system.
This guide is aimed at users who have this facility. In particular we will occasionally refer to
the use of R on an X window system although the vast bulk of what is said applies generally to
any implementation of the R environment.
Most users will find it necessary to interact directly with the operating system on their
computer from time to time. In this guide, we mainly discuss interaction with the operating
system on UNIX machines. If you are running R under Windows or macOS you will need to
make some small adjustments.
Setting up a workstation to take full advantage of the customizable features of R is a straight-
forward if somewhat tedious procedure, and will not be considered further here. Users in diffi-
culty should seek local expert help.
1.5 Using R interactively
When you use the R program it issues a prompt when it expects input commands. The default
prompt is ‘>’, which on UNIX might be the same as the shell prompt, and so it may appear that
nothing is happening. However, as we shall see, it is easy to change to a different R prompt if
you wish. We will assume that the UNIX shell prompt is ‘$’.
In using R under UNIX the suggested procedure for the first occasion is as follows:
1. Create a separate sub-directory, say work, to hold data files on which you will use R for
this problem. This will be the working directory whenever you use R for this particular
problem.
$ mkdir work
$ cd work
2. Start the R program with the command
$ R
3. At this point R commands may be issued (see later).
4. To quit the R program the command is
> q()
At this point you will be asked whether you want to save the data from your R session. On
some systems this will bring up a dialog box, and on others you will receive a text prompt
to which you can respond yes, no or cancel (a single letter abbreviation will do) to save
the data before quitting, quit without saving, or return to the R session. Data which is
saved will be available in future R sessions.
Further R sessions are simple.
1. Make work the working directory and start the program as before:
$ cd work
$ R
2. Use the R program, terminating with the q() command at the end of the session.
To use R under Windows the procedure to follow is basically the same. Create a folder as
the working directory, and set that in the Start In field in your R shortcut. Then launch R by
double clicking on the icon.

<!-- p.10 -->
Chapter 1: Introduction and preliminaries
4
1.6 An introductory session
Readers wishing to get a feel for R at a computer before proceeding are strongly advised to work
through the introductory session given in Appendix A [A sample session], page 80.
1.7 Getting help with functions and features
R has an inbuilt help facility similar to the man facility of UNIX. To get more information on
any specific named function, for example solve, the command is
> help(solve)
An alternative is
> ?solve
For a feature specified by special characters, the argument must be enclosed in double or single
quotes, making it a “character string”: This is also necessary for a few words with syntactic
meaning including if, for and function.
> help("[[")
Either form of quote mark may be used to escape the other, as in the string "It's
important". Our convention is to use double quote marks for preference.
On most R installations help is available in HTML format by running
> help.start()
which will launch a Web browser that allows the help pages to be browsed with hyperlinks. On
UNIX, subsequent help requests are sent to the HTML-based help system. The ‘Search Engine
and Keywords’ link in the page loaded by help.start() is particularly useful as it is contains
a high-level concept list which searches though available functions. It can be a great way to get
your bearings quickly and to understand the breadth of what R has to offer.
The help.search command (alternatively ??) allows searching for help in various ways. For
example,
> ??solve
Try ?help.search for details and more examples.
The examples on a help topic can normally be run by
> example(topic)
Windows versions of R have other optional help systems: use
> ?help
for further details.
1.8 R commands, case sensitivity, etc.
Technically R is an expression language with a very simple syntax. It is case sensitive as are most
UNIX based packages, so A and a are different symbols and would refer to different variables.
The set of symbols which can be used in R names depends on the operating system and country
within which R is being run (technically on the locale in use).
Normally all alphanumeric
symbols are allowed1 (and in some countries this includes accented letters) plus ‘.’ and ‘_’, with
the restriction that a name must start with ‘.’ or a letter, and if it starts with ‘.’ the second
character must not be a digit. Names are effectively unlimited in length.
Elementary commands consist of either expressions or assignments. If an expression is given
as a command, it is evaluated, printed (unless specifically made invisible), and the value is lost.
An assignment also evaluates an expression and passes the value to a variable but the result is
not automatically printed.
1 For portable R code (including that to be used in R packages) only A–Z, a–z, and 0–9 should be used.

<!-- p.11 -->
Chapter 1: Introduction and preliminaries
5
Commands are separated either by a semi-colon (‘;’), or by a newline. Elementary commands
can be grouped together into one compound expression by braces (‘{’ and ‘}’). Comments can
be put almost2 anywhere, starting with a hash mark (‘#’), everything to the end of the line is a
comment.
If a command is not complete at the end of a line, R will give a different prompt, by default
+
on second and subsequent lines and continue to read input until the command is syntactically
complete. This prompt may be changed by the user. We will generally omit the continuation
prompt and indicate continuation by simple indenting.
Command lines entered at the console are limited3 to about 4095 bytes (not characters).
1.9 Recall and correction of previous commands
Under many versions of UNIX and on Windows, R provides a mechanism for recalling and re-
executing previous commands. The vertical arrow keys on the keyboard can be used to scroll
forward and backward through a command history. Once a command is located in this way, the
cursor can be moved within the command using the horizontal arrow keys, and characters can
be removed with the DEL key or added with the other keys. More details are provided later: see
Appendix C [The command-line editor], page 90.
The recall and editing capabilities under UNIX are highly customizable. You can find out
how to do this by reading the manual entry for the readline library.
Alternatively, the Emacs text editor provides more general support mechanisms (via ESS,
Emacs Speaks Statistics) for working interactively with R. See Section “R and Emacs” in R
FAQ for more information.
1.10 Executing commands from or diverting output to a file
If commands4 are stored in an external file, say commands.R in the working directory work, they
may be executed at any time in an R session with the command
> source("commands.R")
For Windows Source is also available on the File menu. The function sink,
> sink("record.lis")
will divert all subsequent output from the console to an external file, record.lis. The command
> sink()
restores it to the console once again.
1.11 Data permanency and removing objects
The entities that R creates and manipulates are known as objects. These may be variables, arrays
of numbers, character strings, functions, or more general structures built from such components.
During an R session, objects are created and stored by name (we discuss this process in the
next section). The R command
> objects()
(alternatively, ls()) can be used to display the names of (most of) the objects which are currently
stored within R. The collection of objects currently stored is called the workspace.
2 not inside strings, nor within the argument list of a function definition
3 some of the consoles will not allow you to enter more, and amongst those which do some will silently discard
the excess and some will use it as the start of the next line.
4 of unlimited length.

<!-- p.12 -->
Chapter 1: Introduction and preliminaries
6
To remove objects the function rm is available:
> rm(x, y, z, ink, junk, temp, foo, bar)
All objects created during an R session can be stored permanently in a file for use in future
R sessions. At the end of each R session you are given the opportunity to save all the currently
available objects. If you indicate that you want to do this, the objects are written to a file called
.RData5 in the current directory, and the command lines used in the session are saved to a file
called .Rhistory.
When R is started at later time from the same directory it reloads the workspace from this
file. At the same time the associated commands history is reloaded.
It is recommended that you should use separate working directories for analyses conducted
with R. It is quite common for objects with names x and y to be created during an analysis.
Names like this are often meaningful in the context of a single analysis, but it can be quite
hard to decide what they might be when the several analyses have been conducted in the same
directory.
5 The leading “dot” in this file name makes it invisible in normal file listings in UNIX, and in default GUI file
listings on macOS and Windows.

<!-- p.13 -->
7
2 Simple manipulations; numbers and vectors
2.1 Vectors and assignment
R operates on named data structures. The simplest such structure is the numeric vector, which
is a single entity consisting of an ordered collection of numbers. To set up a vector named x,
say, consisting of five numbers, namely 10.4, 5.6, 3.1, 6.4 and 21.7, use the R command
> x <- c(10.4, 5.6, 3.1, 6.4, 21.7)
This is an assignment statement using the function c() which in this context can take an
arbitrary number of vector arguments and whose value is a vector got by concatenating its
arguments end to end.1
A number occurring by itself in an expression is taken as a vector of length one.
Notice that the assignment operator (‘<-’), which consists of the two characters ‘<’ (“less
than”) and ‘-’ (“minus”) occurring strictly side-by-side and it ‘points’ to the object receiving
the value of the expression. In most contexts the ‘=’ operator can be used as an alternative.
Assignment can also be made using the function assign(). An equivalent way of making
the same assignment as above is with:
> assign("x", c(10.4, 5.6, 3.1, 6.4, 21.7))
The usual operator, <-, can be thought of as a syntactic short-cut to this.
Assignments can also be made in the other direction, using the obvious change in the assign-
ment operator. So the same assignment could be made using
> c(10.4, 5.6, 3.1, 6.4, 21.7) -> x
If an expression is used as a complete command, the value is printed and lost2. So now if we
were to use the command
> 1/x
the reciprocals of the five values would be printed at the terminal (and the value of x, of course,
unchanged).
The further assignment
> y <- c(x, 0, x)
would create a vector y with 11 entries consisting of two copies of x with a zero in the middle
place.
2.2 Vector arithmetic
Vectors can be used in arithmetic expressions, in which case the operations are performed element
by element. Vectors occurring in the same expression need not all be of the same length. If
they are not, the value of the expression is a vector with the same length as the longest vector
which occurs in the expression. Recycling occurs in each binary operation: the shorter vector
is recycled as often as need be (perhaps fractionally) until it matches the length of the longer
vector. In particular a constant is simply repeated. So with the above assignments the command
> v <- 2*x + y + 1
generates a new vector v of length 11 constructed by adding together, element by element, 2*x
repeated 2.2 times, y repeated just once, and 1 repeated 11 times.
1 With other than vector types of argument, such as list mode arguments, the action of c() is rather different.
See Section 6.2.1 [Concatenating lists], page 27.
2 Actually, it is still available as .Last.value before any other statements are executed.
