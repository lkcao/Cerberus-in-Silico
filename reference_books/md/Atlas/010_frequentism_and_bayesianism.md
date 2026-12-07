# I Background Knowledge > Probability Theory > Frequentism and Bayesianism

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 22-24. Cite as [Atlas/010_frequentism_and_bayesianism.md p.N].

<!-- p.22 -->
1 Willliam Feller. An introduction to
probability theory and its applications,
volume 2. John Wiley & Sons, 1968
2 Rick Durrett. Probability: theory and
examples, volume 49. Duxbury Press,
1996
2
Probability Theory
Before even mentioning networks, I need to lay the groundwork for
a basic understanding of a few concepts necessary to make you a
good network analyst. These concepts are part of four broad subjects:
probability theory, statistics, linear algebra, and machine learning.
We start with probability theory here, because that is the foundation
on top of which this pyramid is built. Then, we deal with more
specialized statistical concepts in Chapter 3, with machine learning in
Chapter 4, and linear algebra in Chapter 5.
These chapters deal with entire fields of human knowledge that
are much more vast a complicated than the extremely simplified
picture I present here. As with many other chapters, my coverage
of the subject is the bare minimum I can get away with. The wisest
course of action for you would be to skip this book part entirely
and take entire courses on these subjects and then come back to this
book and start directly with Part II. Alas, that’s not an option for
everybody, and that is why this book part covers the basics you need
to know to enjoy the rest of the book.
If you want to dive deep into probability theory, there are good
books on the subject you should check out1,2. I will attempt, where
possible, to give forward references to later topics in this book, to let
you know why understanding probability theory is important for a
network scientist.
2.1
Frequentism and Bayesianism
Probability theory is the branch of mathematics that allows you to
work with uncertain events. It gives you the tools to make inferences
in cases of uncertainty.
Probability theory is grounded in mathematical axioms. However,
there are different ways to interpret what we really mean with the
term “probability”. With a very broad brush, we can divide the main
interpretations into two camps: the frequentist and the Bayesian.

<!-- p.23 -->
probability theory
23
There are more subtleties to this, but since these are the two main
approaches we will see in this book, there is no reason to make this
picture more complex than it needs to be.
To understand the difference, let’s suppose you have Mrs. Fre-
quent and Mr. Bayes experimenting with coin tosses. They toss a coin
ten times and six out of ten times it turns heads up. Now they ask
themselves the question: what is the probability that, if we toss the
coin, it will turn heads up again?
Mrs. Frequent reasons as follows: “An event’s probability is the
relative frequency after many trials. We had six heads after ten tosses,
thus my best guess about the probability it’ll come out as heads is
60%”. Note that Mrs. Frequent doesn’t really believe that ten tosses
gave him a perfect understanding of that coin’s odds of landing on
heads. Mrs. Frequent knows that he will get the answer wrong a
certain number of times, that is what confidence intervals are for, but
for the sake of this example we need not to go there.
“Hold on a second,” Mr. Bayes says, “Before we tossed it, I exam-
ined the coin with my Coin ExaminerTM and it said it was a fair coin.
Of course my Coin ExaminerTM might have malfunctioned, but that
rarely happens. We haven’t performed enough experiments to say
it did, but I admit that the data shows it might have. So I think the
probability we’ll get heads again is 51%”. Just like Mrs. Frequent,
also Mr. Bayes is uncertain, and he has a different procedure to es-
timate such uncertainty – in this case dubbed “credible intervals” –
which again we leave out for simplicity.
Herein lies the difference between a frequentist and a Bayesian.
For a frequentist only the outcome of the physical experiment mat-
ters. If you toss the coin an infinite number of times, eventually
you’ll find out what the true probability of it landing on heads is.
For a Bayesian it’s all about degrees of beliefs. The Bayesian has a
set of opinions about how the world works, which they call “priors”.
Performing enough new experiments can change these priors, us-
ing a standard set of procedures to integrate new data. However a
Bayesian will never take a new surprising event at face value if it is
wildly off its priors, because those priors were carefully obtained
knowledge coherent with how the world worked thus far.
Figure 2.1 shows the difference between the mental processes
between a frequentist and a Bayesian. The default mode for this book
is taking a frequentist approach. However, here and there, Bayesian
interpretations are going to pop up, thus you have to know why
we’re doing things that way.

<!-- p.24 -->
24
the atlas for the aspiring network scientist
Frequentist
Experiment outcome
Future expectation
Bayesian
Prior expectation
Updating priors
Figure 2.1: Schematics of the
mental processes used by a fre-
quentist and a Bayesian when
presented with the results of an
experiment.
2.2
Notation
Probability theory is useful because it gives us the instruments to talk
about uncertain processes. For instance, a process could be tossing a
die. The first important thing is to understand the difference between
outcome and event. An outcome is a single possible result of the experi-
ment. A die landing on 2 is an outcome. An event is a set of possible
outcomes on which we’re focusing. In our convention, we use X
to refer to outcomes. X is a random variable and it can take many
values and forms, and we don’t know which of them it will be before
actually running the process. As for events, they are the focus of all
questions in probability theory: you can sum up probability theory
as the set of instruments that allow you to ask and answer questions
about events (sets of X) such as: “What is the probability that X, the
outcome of the process, is this and/or this but not that and/or that?”
Mathematically one writes such a question as P(X ∈S), where S is
a set of the values that X takes in our question. X is an outcome, X ∈
S is an event. For instance, if we were asking about the event “will
the die land on an even number?”, S = {2, 4, 6}. So, P(X ∈S) asks
what’s the probability of the “die lands on an even number” event
– or for X to take either of the 2, 4, 6 values. Note that elements in S
are all possible alternatives: if we write P(X ∈{2, 4, 6}), we’re asking
about the probability of landing on 2 or 4 or 6. If you want to have
the probability of two events happening simultaneously, you have to
explicitly specify it with set notation: P(X ∈{2, 4, 6}) ∩P(X ∈{1})
asks the probability of landing on an even side and on 1 at the same
time.
We also need to consider special questions. For instance, there
is the case in which no event happens: P(X ∈∅) (here ∅refers to
the empty set, a set containing no elements). The converse is also
important: the probability of any event happening. In the case of
the die, there are a total of six possible outcomes. Notation-wise, we
define the set of all possible outcomes as Ω= {1, 2, 3, 4, 5, 6}. So
this is represented as P(X ∈{1, 2, 3, 4, 5, 6}), or P(X ∈Ω). Figure
2.2 shows how the mathematical notation corresponds to our visual
