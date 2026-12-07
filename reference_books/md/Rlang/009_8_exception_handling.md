# 8 Exception handling

Source: R Core Team, R Language Definition (R manual). PDF pages 47-48. Cite as [Rlang/009_8_exception_handling.md p.N].

<!-- p.47 -->
42
8 Exception handling
The exception handling facilities in R are provided through two mechanisms. Functions such
as stop or warning can be called directly or options such as "warn" can be used to control the
handling of problems.
8.1 stop
A call to stop halts the evaluation of the current expression, prints the message argument and
returns execution to top-level.
8.2 warning
The function warning takes a single argument that is a character string. The behaviour of a
call to warning depends on the value of the option "warn". If "warn" is negative warnings are
ignored. If it is zero, they are stored and printed after the top-level function has completed. If
it is one, they are printed as they occur and if it is 2 (or larger) warnings are turned into errors.
If "warn" is zero (the default), a variable last.warning is created and the messages associ-
ated with each call to warning are stored, sequentially, in this vector. If there are fewer than 10
warnings they are printed after the function has finished evaluating. If there are more than 10
then a message indicating how many warnings occurred is printed. In either case last.warning
contains the vector of messages, and warnings provides a way to access and print it.
8.3 on.exit
A function can insert a call to on.exit at any point in the body of a function. The effect of a
call to on.exit is to store the value of the body so that it will be executed when the function
exits. This allows the function to change some system parameters and to ensure that they are
reset to appropriate values when the function is finished. The on.exit is guaranteed to be
executed when the function exits either directly or as the result of a warning.
An error in the evaluation of the on.exit code causes an immediate jump to top-level without
further processing of the on.exit code.
on.exit takes a single argument which is an expression to be evaluated when the function
is exited.
8.4 Error options
There are a number of options variables that can be used to control how R handles errors and
warnings. They are listed in the table below.
‘warn’
Controls the printing of warnings.
‘warning.expression’
Sets an expression that is to be evaluated when a warning occurs.
The normal
printing of warnings is suppressed if this option is set.
‘error’
Installs an expression that will be evaluated when an error occurs.
The normal
printing of error messages and warning messages precedes the evaluation of the
expression.
Expressions installed by options("error") are evaluated before calls to on.exit are carried
out.
One can use options(error = expression(q("yes"))) to get R to quit when an error has
been signalled. In this case an error will cause R to shut down and the global environment will
be saved.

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
