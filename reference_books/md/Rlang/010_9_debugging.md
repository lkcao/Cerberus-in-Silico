# 9 Debugging

Source: R Core Team, R Language Definition (R manual). PDF pages 48-50. Cite as [Rlang/010_9_debugging.md p.N].

<!-- p.48 -->
43
9 Debugging
Debugging code has always been a bit of an art. R provides several tools that help users find
problems in their code. These tools halt execution at particular points in the code and the
current state of the computation can be inspected.
Most debugging takes place either through calls to browser or debug. Both of these functions
rely on the same internal mechanism and both provide the user with a special prompt. Any
command can be typed at the prompt. The evaluation environment for the command is the
currently active environment. This allows you to examine the current state of any variables etc.
There are five special commands that R interprets differently. They are,
‘RET’
Go to the next statement if the function is being debugged. Continue execution if
the browser was invoked.
‘c’
‘cont’
Continue the execution.
‘n’
Execute the next statement in the function. This works from the browser as well.
‘where’
Show the call stack
‘Q’
Halt execution and jump to the top-level immediately.
If there is a local variable with the same name as one of the special commands listed above
then its value can be accessed by using get. A call to get with the name in quotes will retrieve
the value in the current environment.
The debugger provides access only to interpreted expressions. If a function calls a foreign
language (such as C) then no access to the statements in that language is provided. Execution
will halt on the next statement that is evaluated in R. A symbolic debugger such as gdb can be
used to debug compiled code.
9.1 browser
A call to the function browser causes R to halt execution at that point and to provide the user
with a special prompt. Arguments to browser are ignored.
> foo <- function(s) {
+ c <- 3
+ browser()
+ }
> foo(4)
Called from: foo(4)
Browse[1]> s
[1] 4
Browse[1]> get("c")
[1] 3
Browse[1]>
9.2 debug/undebug
The debugger can be invoked on any function by using the command debug(fun). Subsequently,
each time that function is evaluated the debugger is invoked. The debugger allows you to control
the evaluation of the statements in the body of the function. Before each statement is executed
the statement is printed out and a special prompt provided. Any command can be given, those
in the table above have special meaning.

<!-- p.49 -->
Chapter 9: Debugging
44
Debugging is turned off by a call to undebug with the function as an argument.
> debug(mean.default)
> mean(1:10)
debugging in: mean.default(1:10)
debug: {
if (na.rm)
x <- x[!is.na(x)]
trim <- trim[1]
n <- length(c(x, recursive = TRUE))
if (trim > 0) {
if (trim >= 0.5)
return(median(x, na.rm = FALSE))
lo <- floor(n * trim) + 1
hi <- n + 1 - lo
x <- sort(x, partial = unique(c(lo, hi)))[lo:hi]
n <- hi - lo + 1
}
sum(x)/n
}
Browse[1]>
debug: if (na.rm) x <- x[!is.na(x)]
Browse[1]>
debug: trim <- trim[1]
Browse[1]>
debug: n <- length(c(x, recursive = TRUE))
Browse[1]> c
exiting from: mean.default(1:10)
[1] 5.5
9.3 trace/untrace
Another way of monitoring the behaviour of R is through the trace mechanism. trace is called
with a single argument that is the name of the function you want to trace. The name does not
need to be quoted but for some functions you will need to quote the name in order to avoid a
syntax error.
When trace has been invoked on a function then every time that function is evaluated the
call to it is printed out. This mechanism is removed by calling untrace with the function as an
argument.
> trace("[<-")
> x <- 1:10
> x[3] <- 4
trace: "[<-"(*tmp*, 3, value = 4)
9.4 traceback
When an error has caused a jump to top-level a special variable called .Traceback is placed into
the base environment. .Traceback is a character vector with one entry for each function call
that was active at the time the error occurred. An examination of .Traceback can be carried
out by a call to traceback.

<!-- p.50 -->
45
10 Parser
The parser is what converts the textual representation of R code into an internal form which
may then be passed to the R evaluator which causes the specified instructions to be carried out.
The internal form is itself an R object and can be saved and otherwise manipulated within the
R system.
10.1 The parsing process
10.1.1 Modes of parsing
Parsing in R occurs in three different variants:
• The read-eval-print loop
• Parsing of text files
• Parsing of character strings
The read-eval-print loop forms the basic command line interface to R. Textual input is read
until a complete R expression is available. Expressions may be split over several input lines.
The primary prompt (by default ‘> ’) indicates that the parser is ready for a new expression,
and a continuation prompt (by default ‘+ ’) indicates that the parser expects the remainder of
an incomplete expression. The expression is converted to internal form during input and the
parsed expression is passed to the evaluator and the result is printed (unless specifically made
invisible). If the parser finds itself in a state which is incompatible with the language syntax, a
“Syntax Error” is flagged and the parser resets itself and resumes input at the beginning of the
next input line.
Text files can be parsed using the parse function. In particular, this is done during execution
of the source function, which allows commands to be stored in an external file and executed as
if they had been typed at the keyboard. Note, though, that the entire file is parsed and syntax
checked before any evaluation takes place.
Character strings, or vectors thereof, can be parsed using the text= argument to parse. The
strings are treated exactly as if they were the lines of an input file.
10.1.2 Internal representation
Parsed expressions are stored in an R object containing the parse tree. A fuller description
of such objects can be found in Section 2.1.3 [Language objects], page 3, and Section 2.1.4
[Expression objects], page 4. Briefly, every elementary R expression is stored in function call
form, as a list with the first element containing the function name and the remainder containing
the arguments, which may in turn be further R expressions. The list elements can be named,
corresponding to tagged matching of formal and actual arguments.
Note that all R syntax
elements are treated in this way, e.g. the assignment x <- 1 is encoded as "<-"(x, 1).
10.1.3 Deparsing
Any R object can be converted to an R expression using deparse.
This is frequently used
in connection with output of results, e.g. for labeling plots. Notice that only objects of mode
"expression" can be expected to be unchanged by reparsing the output of deparsing.
For
instance, the numeric vector 1:5 will deparse as "c(1, 2, 3, 4, 5)", which will reparse as a
call to the function c. As far as possible, evaluating the deparsed and reparsed expression gives
the same result as evaluating the original, but there are a couple of awkward exceptions, mostly
involving expressions that weren’t generated from a textual representation in the first place.
