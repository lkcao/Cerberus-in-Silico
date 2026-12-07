# III Simple Properties > Degree > Testing Power Laws

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 149-152. Cite as [Atlas/072_testing_power_laws.md p.N].

<!-- p.149 -->
degree
149
31 Heiko Bauke. Parameter estimation for
power-law distributions by maximum
likelihood methods. The European
Physical Journal B, 58(2):167–173, 2007
they aren’t there – after all, as Feynman says, the easiest person you
can fool is yourself. So in the next section I’ll give you an arsenal to
defend yourself from your own eyes and brain.
9.4
Testing Power Laws
10-4
10-3
10-2
10-1
100
1
10
100
1000
p(k>=x)
x
???
(a)
10-6
10-5
10-4
10-3
10-2
10-1
100
100
101
102
103
104
105
106
p(k>=x)
x
PowerLaw
Lognormal
(b)
Figure 9.20: (a) An example
of a CCDF that is most defi-
nitely NOT a power law, but
that a researcher with a lack of
proper training might be fooled
into thinking it is. (b) Fitting a
power law (blue) and a lognor-
mal (green) on data (red) can
yield extremely similar results.
Often, people will just assume that any degree distribution is a
power law, calling “power laws” things that are not even deceptively
looking like power laws. I’ve seen distributions as the one in Figure
9.20(a) passing as power laws and that’s just... no. However, I don’t
want to pass as one perpetuating the myth that “everything that
looks like a straight line in a log-log space is a power law”. That is
equally wrong, even if more subtle and harder to catch.
Seeing the plot in Figure 9.20(b), you might be tempted to perform
a linear fit in the log-log space. This more or less looks like fitting the
logged values with a log(p(x)) = α log(x) + β. Transforming this back
into the real values, the slope α becomes the scaling factor, and β is
the intercept, in other words: log(p(x)) = α log(x) + β is equivalent to
p(x) = 10βxα – assuming you logged to the power of ten.
A small aside: if you were to do this on the distributions from Fig-
ure 9.17, you would expect to recover α ∼2 and α ∼3, because I told
you I generated the degree distributions with those exponents. In-
stead, you will obtain α ∼1 and α ∼2, respectively. That is because,
in Figure 9.17, I showed you the CCDF of the degree distribution, not
the distribution itself. The CCDF of a power law is also a power law,
but with a different exponent31. If you’re doing the fit on the CCDF,
you have to remember to add one to your α to recover the actual
exponent of the degree distribution.
Back to parameter estimation. If you perform a simple linear
regression, you’ll get an unbelievably high R2 associated to a super-
significant p value. Well, of course: you’re fitting a straight line over a
straight-ish line. Does that mean you’re looking at a power law? Not
really.
Just because something looks like a straight line in a log-log plot,

<!-- p.150 -->
150
the atlas for the aspiring network scientist
32 Aaron Clauset, Cosma Rohilla Shalizi,
and Mark EJ Newman. Power-law
distributions in empirical data. SIAM
review, 51(4):661–703, 2009
33 Jeff Alstott and Dietmar Plenz Bull-
more. powerlaw: a python package for
analysis of heavy-tailed distributions.
PloS one, 9(1), 2014
34 https://github.com/jeffalstott/
powerlaw
35 Derek de Solla Price. A general theory
of bibliometric and other cumulative
advantage processes. Journal of the
American society for Information science,
27(5):292–306, 1976
36 Vilfredo Pareto. Manuale di economia
politica con una introduzione alla scienza
sociale, volume 13. Società editrice
libraria, 1919
37 Jean-Baptiste Estoup. Gammes
sténographiques: méthode et exercices
pour l’acquisition de la vitesse. Institut
sténographique, 1916
38 Felix Auerbach. Das gesetz der
bevölkerungskonzentration. Petermanns
Geographische Mitteilungen, 59:74–76,
1913
39 GK Zipf. The psycho-biology of
language. 1935
it doesn’t mean it’s a power law. You need a proper statistical test to
confirm your hypothesis. The reason is that other data generating
processes, such as the ones behind a lognormal distribution, can
generate plots that are almost indistinguishable from a power law.
Figure 9.20(b) shows an example. You cannot really tell which of the
two functions fits the data better.
What you need to do is to fit both functions and then estimate
the likelihood (Section 4.3) of each model to explain the observed
data32. This can be done with, for instance, the powerlaw package33,34
– available for Python. However, be prepared for the fact that having
a significant difference between the power law and the lognormal
model is extremely hard.
In most practical scenarios, you’ll have to argue that your network
is a power law. How could you do it? Well, in complex networks
power law degree distributions can arise by many processes, but one
in particular has been observed time and time again: cumulative
advantage. Cumulative advantage in networks says that the more
connections a node has, the more likely it is that the new nodes will
connect to it. For instance, if you write a terrific paper which gathers
lots of citations this year, next year it will likely gain more citations
than the less successful papers35.
This is the same mechanism behind – for instance – Pareto distri-
butions and the 80/20 rule. Pareto says that 80% of the effects are
generated by 20% of the causes36. For instance, 20% of people control
80% of the wealth. And, given that it takes money to make money,
they are likely to hold – or even grow – their share, given their abil-
ity to unlock better opportunities. In fact, the Pareto distribution is
a power law. Similar to this is Zipf’s Law, the observation that the
second most common word in the English language occurs half of the
time as the most common, the third most common a third of the time,
etc37,38,39. In practice, the nth word occurs 1/n as frequently as the
first, or f (n) = n−1, which is a power law with α = 1.
This is opposed to the data generating process of a lognormal
distribution. To generate a lognormal distribution you simply have to
multiply many random and independent variables, each of which is
positive. A lognormal distribution arises if you multiply the results
of many ten-dice rolls. You can see that there is no cumulative advan-
tage here: scoring a six on one die doesn’t make a six more likely on
any other die – nor influences subsequent rolls.
So, to sum up, to test for a power law you have to do a few things.
First, make sure that your observations cannot be explained with an
exponential. Confusion between a power law and some other dis-
tribution such as an exponential is hard. If you think a distribution
might be an exponential, then it’s definitely not a power law. Second,

<!-- p.151 -->
degree
151
40 Whether this holds true also for
networks is the starting point of
a surprisingly hot debate, see for
instance [Broido and Clauset, 2019] and
[Voitalov et al., 2018].
41 Gudlaugur Jóhannesson, Gunnlaugur
Björnsson, and Einar H Gudmundsson.
Afterglow light curves and broken
power laws: a statistical study. The
Astrophysical Journal Letters, 640(1):L5,
2006
42 Aaron Clauset, Cosma Rohilla Shalizi,
and Mark EJ Newman. Power-law
distributions in empirical data. SIAM
review, 51(4):661–703, 2009
try to see if you can statistically prefer a power law model over a log-
normal. In the likely event of you not being able to mathematically
do so, you should look at your data generating process. If you have
the suspicion that it could be due to random fluctuations, then you
might have a lognormal. Otherwise, if you can make a convincing
argument of non-random cumulative advantage, go for it.
There are a few more technicalities. Pure power laws in nature are
– as I mentioned earlier – rare40. Your data might be affected by two
impurities. Your power law could be shifted41, or it could have an
exponential cutoff42. In a shifted power law, the function holds only
on the tail. In an exponential cutoff the power law holds only on the
head.
Shifted power laws have an initial regime where the power law
doesn’t hold. Formally, the power law function needs a slowly grow-
ing function on top that will be overwhelmed by the power law for
large values of k – as I show in Figure 9.21(a). So we modify our
master equation as: p(k) ∼f (k)k−α, with f (k) being an arbitrary
but slowly growing. Slowly growing means that, for low values of
k it will overwhelm the k−α term, but for high values of k, the latter
would be almost unaffected. In power law fitting, this means to find
the kmin value of k such that, if k < kmin we don’t observe a power
law, but for k > kmin we do.
10-5
10-4
10-3
10-2
10-1
100
100
101
102
103
104
105
p(k>=x)
x
p(k) ~ f(k)k-α
(a)
10-4
10-3
10-2
10-1
100
1
10
100
1000
p(k>=x)
x
p(k) ~ k-αe-λk
(b)
Figure 9.21: (a) An example of
shifted power law. The area in
which the power law doesn’t
hold is shaded in blue. (b) An
example of truncated power
law: a power law with an ex-
ponential cutoff. The area in
which the power law doesn’t
hold is shaded in green.
Shifted power laws practically mean that “Getting the first kmin
connections is easy”. If you go and sign up for Facebook, you gener-
ally already have a few people you know there. Thus we expect to
find fewer nodes with degree 1, 2, or 3 than a pure power law would
predict. The main takeaway is that, in a shifted power law, we find
fewer nodes with low degrees than we expect in a power law.
Truncated power laws are typical of systems that are not big
enough to show a true scale free behavior. There simply aren’t
enough nodes for the hubs to connect to, or there’s a cost to new
connections that gets prohibitive beyond a certain point. This is
practically a power law excluding its tail, that’s why we call them
“truncated”. Mathematically speaking, this is equivalent to having an

<!-- p.152 -->
152
the atlas for the aspiring network scientist
exponential cutoff added to our master equation: p(k) ∼kαe−λk. The
exponential function is dominated by the power law function for low
values of k, but it becomes dominant for high values of k. See Figure
9.21(b) for an example.
Truncated power laws practically mean that “Getting the last
connections is hard”: the biggest superstar on Twitter has a lot of
followers, but relatively speaking they are not that many more as the
second biggest superstar on Twitter. Thus its degree is not as big as
we would expect. The main takeaway is that, in a truncated power
law, the hubs have lower degrees than we expect in a power law.
At the end of the day, it doesn’t matter too much if your network
has an exponential, lognormal or power law degree distribution. On
one thing the brotherhood of network scientists can agree: the vast
majority of networks have broad degree distributions, spanning mul-
tiple orders of magnitude. Most nodes have below-average degree
and hubs lie many standard deviations above the average. Even if
they are not power laws at all, that’s still pretty darn interesting.
9.5
Summary
1. The degree is the number of edges connected to a node and it’s
probably a node’s most important and basic feature. It tells us how
well connected and how structurally important the node is.
2. In more complex graph models (directed, weighted, bipartite,
multilayer), the degree measure becomes itself more complex. For
instance, in directed networks you have both in- and out-degree,
depending on the direction of the edge.
3. The degree distribution is a plot telling you how many nodes
have a specific degree value in the network, and it is one of the
network’s most important properties.
4. When plotting degree distributions, the standard choice is the
complement of the cumulative distribution, shown in a log-log
scale.
5. Many networks have a power law degree distribution, but rarely
this is a pure power law: it is often shifted or truncated. Fitting
a power law and finding the correct exponent is tricky and you
should not do it using a linear regression: you should use special-
ized tools.
6. Moreover, determining whether the degree follows a power law is
useful for modeling and theory, but it isn’t crucial empirically. The
interesting thing is that networks have broad and unequal degree
