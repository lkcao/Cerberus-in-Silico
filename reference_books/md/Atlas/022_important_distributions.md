# I Background Knowledge > Statistics > Important Distributions

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 43-46. Cite as [Atlas/022_important_distributions.md p.N].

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

<!-- p.44 -->
44
the atlas for the aspiring network scientist
Uniform
Normal
Binomial
Poisson
Hypergeometric
Exponential
Power Law
Lognormal
Figure 3.6: A stylized repre-
sentation of the most common
distributions you’ll encounter
as a network scientist. Solid
lines show continuous distribu-
tions, while dots show discrete
ones – note that some distri-
butions can be both (dotted
lines).
• Normal (or Gaussian): this a very common distribution for con-
tinuous variables. The classical example is the distribution of
people’s heights: most people are of average height, and larger
and larger deviations from the average get steadily less likely.
• Binomial: this is a discrete distribution, in which you do n ex-
periments, each with success probability p, and you calculate the
probability of having n′ successes. For instance, suppose you take
five balls from an urn containing 50 red and 50 green balls – each
time putting the ball you extracted back into the urn. Let’s say
we count getting a green ball as a “success” here. The number of
times you got 0, 1, 2, 3, 4 or 5 green balls over a bunch of trials
would follow a binomial distribution.
• Hypergeometric: this is yet another discrete probability func-
tion. It is very similar to a binomial distribution. Where the
binomial described the number of “successes” in an extraction-
with-replacement urn game, the hypergeometric describes the
more common case of extraction-without-replacement. When you
extract a ball from the urn, you don’t put it back. It is mathemati-
cally less tractable, but much more useful. This is used especially
for the task of network backboning (Chapter 27).
• Poisson: this is another discrete distribution, which is the number
of successes in a given time interval, assuming that each success
arrives independently from the previous ones. For instance, the
number of meteorites impacting on the moon each year will have
a Poisson distribution. Interestingly, many examples commonly

<!-- p.45 -->
statistics
45
9 Albert-Laszlo Barabasi. The origin
of bursts and heavy tails in human
dynamics. Nature, 435(7039):207, 2005
10 Mark EJ Newman. Power laws,
pareto distributions and zipf’s law.
Contemporary physics, 46(5):323–351,
2005b
mentioned for explaining a Poisson distribution (number of ad-
mittances to a hospital in an hour, number of emails written in an
hour, and so on) aren’t actually Poisson distributions, because of
the “burstiness” of human behavior9.
• Exponential: the exponential distribution is a continuous dis-
tribution modeling cases in which the probability of something
happening is not dependent of how much time has passed since
you starting observing the phenomenon. For instance, if there’s
an epidemics out, the amount of time you have been infection-free
bears no weight in determining your probability of being infected,
if exposed. This is the reason why this distribution is sometimes
called “memoryless” or that it “doesn’t age”.
• Power law: a power law can be both a discrete or a continuous
distribution. It describes the relationship between two quantities,
the second quantity changes as a power of the first. One practical
consequence is that, if you were given a power law plot without
axis labels, you would not be able to tell where you are in the
distribution, because the slope of the line always looks the same
no matter how much you zoom in or out, or whether you’re on
the head or the tail. An example of discrete power law is Zipf’s
law10 recording the frequency of words in a document against
their frequency rank. We’ll see more than you want to know about
power laws when talking about fitting degree distributions in
Section 9.3.
• Lognormal: a lognormal distribution is the distribution of a
continuous random variable whose logarithm follows a normal
distribution – meaning the logarithm of the random variable, not
of the distribution. This is the typical distribution resulting from
the multiplication of two independent random positive variables.
If you throw a dozen 20-sided dice and multiply the values of their
faces up, you’d get a lognormal distribution. It’s very tricky to tell
this distribution apart from a power law, as we’ll see.
Sometimes, rather than looking at the mass/density functions,
it’s more useful to look at their cumulative versions. In practice,
you want to ask yourself what is the number of – say – x or fewer
successes. Each distribution changes in predictable ways, as Figure
3.7 shows.
For instance, a cumulative uniform distribution is a line that
goes straight up, because each event adds the same value to the
cumulative sum. A cumulative normal distribution has an the shape
of a flattened “S”. In the power law case, as we’ll see, we actually
want to see the complement of the cumulative distribution (1 - CDF).
This is, interestingly, also a power law.

<!-- p.46 -->
46
the atlas for the aspiring network scientist
Normal
Uniform
Power Law
Exponential
Figure 3.7: A stylized repre-
sentation of a few cumulative
distributions. Same legend as
Figure 3.6.
11 Ronald L Wasserstein and Nicole A
Lazar. The asa statement on p-values:
context, process, and purpose, 2016
3.3
p-Values
One of the key tasks of statistics is figuring out whether what you’re
observing – a natural phenomena or the result of an experiment – can
tell us something bigger about how the world works. The way this is
normally done is making an hypothesis, for instance that a specific
drug will cause weight loss. To figure out whether it is true, we need
to prove that taking the drug actually does something rather than
nothing. “The drug does nothing” is what we call the null hypothesis,
which is what we’d expect – after all, most drugs don’t cause weight
loss. This is what we colloquially call “burden of proof”: the person
making the claim that something exists needs to prove that it does,
because if we haven’t proven that something exists yet there is no
reason to believe it does.
We call what you want to prove – “the drug causes weight loss”
– the alternative hypothesis, because it’s the alternative to the null
hypothesis.
p-values are among of the most commonly used tools to deal
with this problem11. The interpretation of p-values is tricky and it
is easy to get it wrong. The “p” stands for “probability”. Suppose
that you give your drug to a bunch of people and, after a few weeks,
you see that their weight decreased by 5kg. The p-value tells you the
probability that you would be observing an effect this strong – a loss
of 5kg – if the null hypothesis was true – i.e. if the drug actually did
nothing. Lower p-values mean there is stronger evidence against the
null hypothesis. What the p-value does not tell you (but might trick
you into thinking it does) is:
• The p-value does NOT tell you how likely you are to be right;
• The p-value does NOT tell you how strong the effect is;
• The p-value does NOT tell you how much evidence you have
against your hypothesis.
Etch these bullet points into your brain, because it is so easy to
fool yourself. The last of them means that a high p-value does not
