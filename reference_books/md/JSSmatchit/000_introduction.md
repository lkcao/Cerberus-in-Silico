# Introduction

Source: Ho, Imai, King & Stuart (2011) MatchIt: Nonparametric Preprocessing for Parametric Causal Inference, Journal of Statistical Software 42(8). PDF pages 1-2. Cite as [JSSmatchit/000_introduction.md p.N].

<!-- p.1 -->
JSS
Journal of Statistical Software
June 2011, Volume 42, Issue 8.
http://www.jstatsoft.org/
MatchIt: Nonparametric Preprocessing for
Parametric Causal Inference
Daniel E. Ho
Stanford Law School
Kosuke Imai
Princeton University
Gary King
Harvard University
Elizabeth A. Stuart
Johns Hopkins University
Abstract
MatchIt implements the suggestions of Ho, Imai, King, and Stuart (2007) for improv-
ing parametric statistical models by preprocessing data with nonparametric matching
methods. MatchIt implements a wide range of sophisticated matching methods, making
it possible to greatly reduce the dependence of causal inferences on hard-to-justify, but
commonly made, statistical modeling assumptions. The software also easily ﬁts into ex-
isting research practices since, after preprocessing data with MatchIt, researchers can use
whatever parametric model they would have used without MatchIt, but produce infer-
ences with substantially more robustness and less sensitivity to modeling assumptions.
MatchIt is an R program, and also works seamlessly with Zelig.
Keywords: matching methods, causal inference, balance, preprocessing, R.
1. Introduction
1.1. What MatchIt does
MatchIt implements the suggestions of Ho, Imai, King, and Stuart (2007) for improving
parametric statistical models and reducing model dependence by preprocessing data with
semi-parametric and non-parametric matching methods. After appropriately preprocessing
data with MatchIt, researchers can use whatever parametric model and software they would
have used without MatchIt, without other modiﬁcation, and produce inferences that are
more robust and less sensitive to modeling assumptions. MatchIt reduces the dependence of

<!-- p.2 -->
2
MatchIt: Nonparametric Preprocessing for Parametric Causal Inference
causal inferences on commonly made, but hard-to-justify, statistical modeling assumptions
via the largest range of sophisticated matching methods of any software we know of. The
program includes most existing approaches to matching and even enables users to access
methods implemented in other programs through its single, uniﬁed, and easy-to-use interface.
In addition, we have written MatchIt so that adding new matching methods to the software
is as easy for anyone with the inclination as it is for us.
1.2. Software requirements
MatchIt works in conjunction with the R programming language and statistical software R
Development Core Team (2011) and will run on any platform where R is installed (Windows,
Unix, or Mac OS X). MatchIt is available from the Comprehensive R Archive Network at
http://CRAN.R-project.org/package=MatchIt. MatchIt has been tested on the most re-
cent version of R. A good way to learn R, if you do not know it already, is to learn Zelig which
includes a self-contained introduction to R and can be used to analyze the matched data after
running MatchIt (Imai, King, and Lau 2011, 2008a).
2. Overview
MatchIt is designed for causal inference with a dichotomous treatment variable and a set of
pretreatment control variables. Any number or type of dependent variables can be used. (If
you are interested in the causal eﬀect of more than one variable in your data set, run MatchIt
separately for each one; it is unlikely that any one parametric model will produce valid causal
inferences for more than one treatment variable at a time.) MatchIt can be used for other
types of causal variables by dichotomizing them, perhaps in multiple ways (see also Imai and
van Dyk 2004). MatchIt works for experimental data, but is usually used for observational
studies where the treatment variable is not randomly assigned by the investigator, or the
random assignment goes awry.
We adopt the same notation as in Ho, Imai, King, and Stuart (2007). Unless otherwise noted,
let i index the n units in the data set, n1 denote the number of treated units, n0 denote the
number of control units (such that n = n0 + n1), and xi indicate a vector of pretreatment
(or control) variables for unit i. Let ti = 1 when unit i is assigned treatment, and ti = 0
when unit i is assigned control. (The labels “treatment” and “control” and values 1 and 0
respectively are arbitrary and can be switched for convenience, except that some methods
of matching are keyed to the deﬁnition of the treated group.) Denote yi(1) as the potential
outcome of unit i under treatment — the value the outcome variable would take if ti were
equal to 1, whether or not ti in fact is 0 or 1 – and yi(0) the potential outcome of unit i
under control — the value the outcome variable would take if ti were equal to 0, regardless
of its value in fact. The variables yi(1) and yi(0) are jointly unobservable, and for each i, we
observe one yi = tiyi(1) + (1 −ti)yi(0), and not the other.
Also denote a ﬁxed vector of exogenous confounders (measured at pretreatment) as Xi. These
variables are deﬁned in the hope or under the assumption that conditioning on them appro-
priately will make inferences ignorable; see Ho, Imai, King, and Stuart (2007) for details.
Measures of balance should be computed with respect to all of X, even if some methods of
matching only use some components.
