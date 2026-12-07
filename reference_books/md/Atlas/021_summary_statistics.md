# I Background Knowledge > Statistics > Summary Statistics

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 39-43. Cite as [Atlas/021_summary_statistics.md p.N].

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

<!-- p.40 -->
40
the atlas for the aspiring network scientist
4 David J Sheskin. Handbook of parametric
and nonparametric statistical procedures.
Chapman and hall/CRC, 2003
5 Philip J Fleming and John J Wallace.
How not to lie with statistics: the
correct way to summarize benchmark
results. Communications of the ACM, 29
(3):218–221, 1986
tributed – meaning that the average value is actually the mean and
values farther from the mean are progressively more rare. We’ll see
what a normal distribution looks like in Section 3.2. The same section
will also tell you that not all variables distribute like that: in some
cases the mean is actually not a great approximation of your average
(or “typical”) case. Wealth is like that: a tiny fraction of people own
vastly more than the majority. In this case, the median gives you
a better idea4. The median tells you the value that splits the data
in two equally populated halves: 50% of the points are below the
median and 50% of the points are above.
Figure 3.1 shows that the mean and the median can be quite differ-
ent. In network science, we use the mean extensively – even though
maybe we shouldn’t. When we’ll talk about the number of connec-
tions a node has in a network (Chapter 9), we’ll see we routinely
take its “average” by calculating its mean. But connection counts
in real networks typically do not follow a neat normal distribution.
These distributions tend to look more like Figure 3.1(b) than Figure
3.1(a). So, perhaps the mean count of connections is not the most
meaningful thing you can calculate.
Height
Mean
Median
(a)
Wealth
Mean
Median
(b)
Figure 3.1: The mean (blue) and
median (green) or two different
variables (y axis): (a) normally
distributed height; (b) skewed
distribution of wealth.
This disconnect between the mean and the typical case is true for
the arithmetic mean I show here, but there are other types of means
– such as geometric or harmonic – which can take into account some
special properties of the data5.
Variance & Standard Deviation
When we deal with an average observation, we might want to know
not only its expected value, but also how much we expect it to differ
from the actual average value. Even if the average human height is,
let’s say, 1.75 meters, we could think of two radically different popu-
lations. In the first, almost everyone is more or less 1.75 and heights
don’t vary much. In the other, the opposite is true: the average is
still 1.75, but people could be anything between 1 meter and 2.5 me-
ters. So the heights in this second population vary much more. We

<!-- p.41 -->
statistics
41
6 Paul T Von Hippel. Mean, median, and
skew: Correcting a textbook rule. Journal
of statistics Education, 13(2), 2005
need to have a tool allowing us to distinguish these two populations.
Since the difference is all about how much the heights vary, we call
this measure variance. Variance (and standard deviation) helps you
quantify how dispersed your values are away from the mean.
Variance is almost literally the mean difference from the mean.
The only tweak is that we take the square of this difference: var(H) =
µ((H −µ(H))2). We take the square because we don’t want values
below the mean to cancel out values above the mean. The standard
deviation is simply the square root of the variance: σ(H) =
p
var(H).
The advantage of the standard deviation is that it ends up having
the same units as the original variable. For example, for heights
measured in cm, the variance will be in cm2, but the standard devia-
tion will be in cm again. Figure 3.2 shows what it looks like to have
different variances for variables with the same mean.
Height
Figure 3.2: The variances of
three different populations,
going from left (high variance,
bright red) to right (low vari-
ance, dark red).
The concept of variance will be important when we talk about
data dimensionality reduction (Section 5.6) and degree distributions
(Section 9.3). We will even see how to modify its definition to create a
notion of network variance (Section 47.5)
Distribution & Skewness
Knowing how skewed your data is can be quite important – in wealth
distribution, how skewed the data is equals how screwed people are.
Variance and standard deviation can help you quantify this. There
are different formulas and different terms to talk about skewness6,
but for our purposes we limit ourselves to a bit of terminology.
First: what actually is a distribution? I’ve used this term in an
intuitive way without really defining it. Let’s do it here. When you
perform an experiment, or observe a stochastic process, you have
many possible outcomes. For instance, you’re measuring the heights
of all people in a country and so your possible outcomes are all the
possible heights a person can have. Sometimes, you’re not inter-
ested on the frequency of measuring a specific outcome – say 175
cm. Sometimes, you want to study all possible outcomes together,
to determine which is more likely, what you could expect when you

<!-- p.42 -->
42
the atlas for the aspiring network scientist
7 In case you were wondering: yes,
statisticians body-shame distributions.
8 Nassim Nicholas Taleb. The black
swan: The impact of the highly improbable,
volume 2. Random house, 2007
measure more people, if there are maximums and minimums you
don’t expect to ever exceed, and so on. This is the task of a distribu-
tion. A distribution is a function that, for each outcome in the set of
all possible ones (called the “sample space”), tells you how many
times you measured a given outcome. Figure 3.3 shows a vignette on
how to interpret a plot showing you a distribution.
Sample Space
Frequency
Outcome i
Distribution
Frequency of outcome i
Figure 3.3: A distribution, con-
necting every possible outcome
in the sample space (x axis) to a
frequency (y axis).
Skewness is a property of a distribution, it measures its symmetry.
A symmetric distribution has no skewness, and any asymmetry will
create a non-zero skewness value: positive if the skewedness is on the
right and negative if it is on the left – see Figure 3.4.
# People
Height
# People
Height
# People
Height
Figure 3.4: Three distributions
with different skewness: (a) the
values lower than the average
are more likely, (b) no skewness,
(c) the values higher than the
average are more likely.
An important related concept to skewness is the heavy-tailed
distribution. There are two types of heavy-tailed distributions that
interest network scientists, because they’re often observed in real
world networks. They are the long tail and the fat tail7. In a long tail,
you can find arbitrarily large outliers: that means the very highest
value can be many times larger than the second-highest one. You
might know these from the popular concept of the black swan8. In
these kinds of distributions, observations can happen that are much
more extreme than anything we have seen so far. You’ll see a network
example in Chapter 9, when we’ll see it is common for nodes in real
network to have a long tail in the number of connections attached to
them. With a fat tail, you still have outliers that can be many times

<!-- p.43 -->
statistics
43
# People
Wealth
Figure 3.5: A long tail (red) and
a fat tail (blue).
over the average value. However, these outliers are more common
and less extreme. Figure 3.5 shows a graphical example.
If we’re talking wealth, a long tail world is a world with a single
Jeff Bezos and everybody else works in an Amazon warehouse. In
a fat tail world, Jeff might not be quite as rich, but there are a few
billionaire friends to keep him company.
3.2
Important Distributions
Chapter 9 will drill in your head how important distributions are for
network science, so it pays off to become familiar with a few of them.
First, let’s make an important distinction. There are two kinds of
distributions, depending on the kinds of values that their underlying
variables can take. There are discrete distributions – for instance, the
distribution of the number of ice cream cones different people ate on
a given day. And there are continuous distributions – for instance the
distances you rode on your bike on different days. The difference is
that the former has specific values that the underlying variable can
take (you may have eaten two or three ice cream cones, but 2.5 is not
an option), the latter can take any real value as an outcome. In the
first discrete case, we call the distribution a “mass function”. In the
second case, we call it a “density function”.
Figure 3.6 shows some stylized representations of the most impor-
tant distributions you should pay attention to, which are:
• Uniform: in this distribution each event is equally likely. This
distribution can be both discrete or continuous. In the discrete
case, if you have n possible events, each occurs with probability
p = 1/n. You get a discrete uniform distribution if you look at
the number on a ball extracted from an urn, where all balls in the
urn are identified by distinct, progressive numbers without gaps.
A continuous uniform distribution could be the amount of time
you have to wait for the next drop to come from a leaky faucet that
drips once a minute: if you haven’t seen the last drop falling, the
wait time could be any time between 0 and 60 seconds.
