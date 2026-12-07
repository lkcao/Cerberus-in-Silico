# I Background Knowledge > Statistics > p-Values

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 46-48. Cite as [Atlas/023_p_values.md p.N].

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

<!-- p.47 -->
statistics
47
12 Raymond Hubbard and R Murray
Lindsay. Why p values are not a useful
measure of evidence in statistical
significance testing. Theory & Psychology,
18(1):69–88, 2008
13 “When a measure becomes a target, it
ceases to be a good measure.”
14 Megan L Head, Luke Holman,
Rob Lanfear, Andrew T Kahn, and
Michael D Jennions. The extent and
consequences of p-hacking in science.
PLoS biology, 13(3):e1002106, 2015
15 https://xkcd.com/882/
mean that the null hypothesis is true. A high p-value just means
that the observations we have are compatible with a world where
the null hypothesis is true. But it could also mean that our sample is
not big enough to draw firm conclusions. Given how tricky it is to
get them right, some researchers have called for not using p-values
altogether12.
Figure 3.8 shows a graphical way to understand the p-value. You
have a distribution of values that would be produced by the null
hypothesis, you pit your measurements against those values, and the
more unusual your observations look compared to those that would
be produced by the null hypothesis, the lower the p-value. Exactly
how to produce this null hypothesis distribution is not something
we’ll cover here, because it is not so close to the core of network
science – although we’ll see something similar in Section 19.1.
 0
 50
 100
 150
 200
 250
-8
-6
-4
-2
 0
 2
 4
 6
 8
# Null Observations
Weight Change
Figure 3.8: In red we have the
number of observations (y axis)
with a given weight change (x
axis) under the null hypothesis.
In blue we have an observation
of 2kg weight loss after taking
the drug (p
=
0.14). In green
we have an observation of 5kg
weight loss after taking the
drug (p = 0.003).
One thing is worth mentioning, though. You will often see some
magical p-value thresholds that people use as standards – the most
common being p < 0.05 and p < 0.01. These p-value thresholds say
something about the strength of the evidence we want to see before
we are willing to reject the null hypothesis of no effect. Beware of
these. Not only because – as I said before – they don’t mean what
you think they mean, but also because of Goodhart’s Law13. If we say
p < 0.01 is the gold standard we need to achieve to publish a paper,
the natural tendency would be to try and repeat/modify experiments
until we get p < 0.01. This is know in the literature as p-hacking14
and has led researchers to publish a flurry of false results.
If the p-value tells you the probability of observing a given result
under the null hypothesis, then if you repeat your experiments
100 times the probability that at least one of them will leave to a
p-value ≤0.01 is actually 63%!15 That is because the probability
of getting a p > 0.01 is 99% – with this standard of evidence, one
percent of the time, you will reject the null hypothesis by accident.
You try 100 times, so the formula to know how likely a p ≤0.01 is

<!-- p.48 -->
48
the atlas for the aspiring network scientist
16 Carlo Bonferroni. Teoria statistica
delle classi e calcolo delle probabilita.
Pubblicazioni del R Istituto Superiore di
Scienze Economiche e Commericiali di
Firenze, 8:3–62, 1936
17 Olive Jean Dunn. Multiple com-
parisons among means. Journal of the
American statistical association, 56(293):
52–64, 1961
18 Sture Holm. A simple sequentially
rejective multiple test procedure.
Scandinavian journal of statistics, pages
65–70, 1979
19 John A Rice. Mathematical statistics and
data analysis. Cengage Learning, 2006
20 Francis Galton. Typical laws of
heredity. Royal Institution of Great
Britain, 1877
becomes 1 −(0.99100). Sometimes, of course, you do need to run
more than one test, and look at more than one p-value. A couple of
common options to deal with this are applying the Bonferroni16,17 or
the Holm-Bonferroni18 corrections to your p-values, systematically
lowering the significance threshold to make up for “cheating” by
running multiple tests.
p-values are important for network science because we will of-
ten have to create null models to figure out whether some property
we observe in a network is actually interesting (Section 19.1). An-
other case is figuring out whether an edge has a weight significantly
different from zero (i.e. it actually exists) or not (Chapter 27).
3.4
Correlation Coefficients
So far we have worked with a single variable and we have done our
best to describe how it distributes. However, more often than not,
you have more than one variable and you want to know something
interesting about how one relates to the other. For instance, you
might want to describe how the weight of a person tends to be
related to their height.
In general, the taller a person is, the more we expect them to
weigh. In this sense the two variables vary together. Therefore, we
call this concept “covariance19.” The formula is pretty simple, it is
the mean of the product of the deviations from the mean of both
variables, so: cov(H, W) = µ((H −µ(H))(W −µ(W))).
If a person is both a lot taller than the mean and a lot heavier than
the mean, the product of their height and weight deviations will be
big, and they will contribute a large positive value to the covariance
calculation. If a person is both a lot shorter than the mean and a
lot lighter than the mean, the product of their height and weight
deviations, both negative, will again be a large positive. So, they will
also make the covariance turn out bigger. If someone is both tall and
light, their positive height deviation and negative weight deviation
will be multiplied to become a large negative number, pulling the
covariance down. The covariance will be large in total if we observe
many tall/heavy and short/light people, and not so many tall/light
or short/heavy people (see Figure 3.9, the covariance values are in
the figure’s caption, first row under cov(H, W)).
One problem is that the covariance depends on the units of your
variables. That means the size of the covariance can be difficult
to interpret – is a covariance of 5.5 high or low? To make sense
of it, it helps to normalize it. This is what the Pearson correlation
coefficient tries to do20. It divides the covariance by the variances
of both variables. That means, for example, that if start measuring
