# I Background Knowledge > Probability Theory > Exercises

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 37-39. Cite as [Atlas/019_exercises.md p.N].

<!-- p.37 -->
probability theory
37
16 https://en.wikipedia.org/wiki/
Caesar_cipher
3. The conditional probability P(A|B) tells you the probability of an
outcome A given that you know another outcome B happened. If
P(A|B)̸ = P(A) then the two outcomes are not independent. Bayes’
Theorem allows you to infer P(A|B) from P(B|A).
4. When we track the change over time of one or more random
variables, we’re observing a stochastic process. Markov processes
are stochastic processes whose status exclusively depends on the
status of the system in the previous time step.
5. There are alternative to probability theory when working with
uncertainty. Dempster-Shafer’s theory of evidence allows to work
with the degrees of beliefs in specific hypotheses, while fuzzy logic
allows for multiple things to be a little bit true at the same time.
2.10
Exercises
1. Suppose you’re tossing two coins at the same time. They’re loaded
in different ways, according to the table below. Calculate the
probability of getting all possible outcomes:
p1(H)
p2(H)
H-H
H-T
T-H
T-T
0.5
0.5
0.6
0.7
0.4
0.8
0.1
0.2
0.3
0.4
2. 60% of the emails hitting my inbox is spam. You design a phe-
nomenal spam filter which is able to tell me, with 98% accuracy,
whether an email is spam or not: if an email is not spam, the sys-
tem has a 98% probability of saying so. The filter knows 60% of
emails are spam and so it will flag 60% of my emails. Suppose
that, at the end of the week, I look in my spam box and see 963
emails. Use Bayes’ Theorem to calculate how many of those 963
emails in my spam box I should suspect to be non-spam.
3. You’re given the string: “OCZ XJMMZXO VINRZM”. Each letter
follows a stochastic Markov process with the rules expressed by
the table at http://www.networkatlas.eu/exercises/2/3/data.
txt. Follow the process for three steps and reconstruct the correct
answer. (Note, this is a Caesar cipher16 with shift 7 applied three
times, because the Caesar cipher is a Markov process).
4. Suppose that we are examining a painting and we’re trying to
date it with the century when it was produced. Find out the Belief
and Plausibility values for all hypotheses given the following Mass

<!-- p.38 -->
38
the atlas for the aspiring network scientist
estimation (note that, by definition Ω= {XIV, XV, XVI} must have
Belief and Plausibility equal to one):
Hypothesis
Mass
Belief
Plausibility
∅
0.00
XIV
0.16
XV
0.04
XVI
0.21
{XIV, XV}
0.34
{XV, XVI}
0.16
{XIV, XVI}
0.08
Ω
0.01
1
1

<!-- p.39 -->
1 Charles Wheelan. Naked statistics:
Stripping the dread from the data. WW
Norton & Company, 2013
2 Richard McElreath. Statistical rethinking:
A Bayesian course with examples in R and
Stan. Chapman and Hall/CRC, 2018
3 Darrell Huff. How to lie with statistics.
Penguin UK, 1954
3
Statistics
In Chapter 2 I explained the basic concepts of probability theory
you need to understand to be a good network scientist. This chapter
focuses on basic statistical concepts that are also necessary to analyze
your networks. The disclaimer I put at the beginning of Chapter 2
also holds here: statistics is much more vast and complicated than
what I present here. This chapter is emphatically not a substitute for
a proper statistics textbook1,2, which you could use to study this stuff
further. You’ll get a sense of how powerful statistics is3, in that it can
allow you to support any point. As the saying goes: there are lies,
damn lies, and statistics.
The main difference between probability and statistics is that you
can do a lot of work in probability theory without actually looking
at any data. When data takes the center stage, you enter in the world
of statistics. Statistics covers more than simply describing your data:
you should think in statistical terms also when collecting, cleaning,
validating your data. But here we ignore all that and we focus on the
tools that allow you to say something interesting about your data,
assuming you did a good job collecting, cleaning, and validating it.
3.1
Summary Statistics
Mean & Median
One common use of statistics is to give a quick description of what
is in the data. The most classical task is to try and figure out what
are the values you’d expect to find if you were to look directly at the
data. For instance, if you want to know the height of the average hu-
man, you might want to calculate the mean height: µ(H) = ∑
i
Hi/|H|,
where Hi is the height of one human. The mean in this case would
tell you what you’d expect to see if you were to measure the height of
a random person.
However, that works for height because height is normally dis-
