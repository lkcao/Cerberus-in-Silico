# III Simple Properties > Degree > Power Laws and Scale Free Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 145-149. Cite as [Atlas/071_power_laws_and_scale_free_networks.md p.N].

<!-- p.145 -->
degree
145
 0.001
 0.01
 0.1
 1
 1
 10
 100
p(k)
k
(a)
 0.001
 0.01
 0.1
 1
 1
 10
 100
p(k>=x)
x
(b)
Figure 9.13: The degree distri-
bution of the protein-protein
interaction network. The distri-
butions are the same and are
both in log-log scale, but in (a)
we have the degree histogram,
and in (b) we show the CCDF
version (with the best fit in
blue).
25 Mark EJ Newman. Power laws,
pareto distributions and zipf’s law.
Contemporary physics, 46(5):323–351,
2005b
doesn’t really fit. Is this a coincidence, or does it have meaning? To
answer this question we need to enter in the wonderful world of
power-law degree distributions and scale free networks.
9.3
Power Laws and Scale Free Networks
In statistics, a power law is a functional relationship between two
quantities, where a relative change in one quantity results in a pro-
portional relative change in the other quantity. The relation is inde-
pendent of the initial size of those quantities: one quantity varies as a
power of another. I show what I mean in Figure 9.14: each time you
move on the x-axis by a specific increment, you also always move on
the y-axis by a fixed function of that x increment, no matter where
you are in the distribution (head, tail, or middle).
0.001
0.01
0.1
1
1
10
100
p(k>=x)
x
Figure 9.14: An example of
power law, showing how the
red line always goes down by
the same proportion as its right
movement, no matter if we look
a head, middle or tail.
You can find power laws in nature in many places: the frequencies
of words in written texts, the distribution of earthquake intensities,
etc... To grasp the concept you need a visual example, and my fa-
vorite is moon craters25. You can see in Figure 9.15 there are a lot of
tiny craters caused by small debris and a huge one. This is fractal
self-similarity: if the moon were an infinite plane, you could zoom
in and out the picture and the size distributions would be the same.
This is the scale invariance I’m talking about: no matter the zoom, the

<!-- p.146 -->
146
the atlas for the aspiring network scientist
Figure 9.15: The distribution
of crater sizes in the moon is
an example of quasi-power
law, with many tiny ones and
a huge one spanning the entire
picture. If the moon were an
ideal infinite plane and we
could zoom in indefinitely, the
picture we would get would be
equivalent to the original one,
i.e. the scale at which we’re
observing the moon would not
influence the observation result.
26 Michael PH Stumpf and Mason A
Porter. Critical truths about power laws.
Science, 335(6069):665–666, 2012
27 Chaoming Song, Shlomo Havlin, and
Hernan A Makse. Self-similarity of
complex networks. Nature, 433(7024):
392–395, 2005
28 M Angeles Serrano, Dmitri Krioukov,
and Marián Boguná. Self-similarity of
complex networks and hidden metric
spaces. Physical review letters, 100(7):
078701, 2008
29 Jin Seop Kim, Kwang-Il Goh, Byung-
nam Kahng, and Doochul Kim. Frac-
tality and self-similarity in scale-free
networks. New Journal of Physics, 9(6):177,
2007
picture looks the same – obviously in reality it doesn’t, because the
moon isn’t an infinite plane, and you cannot zoom in infinitely many
times (in fact, whether finite systems can actually generate power
laws is a controversial topic26).
This applies to networks too! There are many studies showing
how some networks possess this sort of self-similar structure at differ-
ent scales27,28 – i.e. they are fractals. This is not necessarily the same
thing as looking at the degree distribution29 – although classifying
a network as “scale free” by looking at its degree distribution is a
common operation in the literature and it is also the stance I’ll adopt
from now on in the book.
In Figure 9.16, I show the usual CCDF of the protein-protein
network: there we see that 50% of the nodes have a degree of 2 or
more. This means that 50% of the nodes have degree equal to one. A
formula you’ll see everywhere links the probability of a node having
degree k to k to the power of a constant α. Mathematically speaking,
the scale free network master equation is:
p(k) ∼k−α.
In this formula, we call α the scaling factor. Its value is important,
because it determines many properties of the distribution. In general,
0.001
0.01
0.1
1
1
10
100
p(k>=x)
x
Figure 9.16: An example of
power law in a CCDF. The ver-
tical gray bar shows that the
point in the distribution is asso-
ciated with degree equal to two.
The horizontal gray bar shows
that this degree correspond
to a probability of around 0.5.
This means that half of the net-
work has a degree equal to or
greater than two. Or, in other
words, that the other half of the
network has degree equal to
one.

<!-- p.147 -->
degree
147
if a real world network has a power law degree distribution, α tends
to be low (α ∼2, and for a majority α < 3, although you can find
networks with higher αs). This is rather unfortunate, because it
means that the degree distribution has a well defined mean, but not
a well defined variance (Section 3.4). This implies that the average
degree has meaning, but it’s not very useful to do anything more
than a superficial description of the network.
 0.001
 0.01
 0.1
 1
 1
 10
 100
p(k>=x)
x
α = 2
α = 3
Figure 9.17: The CCDF degree
distributions of two random
networks with different α expo-
nents.
This is all well and good, but what does it mean exactly to have
α = 2 or α = 3? How do two networks with these two different coeffi-
cients look like? I provide an example of their degree distributions in
Figure 9.17, and I show two very simple random networks with such
degree distributions in Figure 9.18 – obviously, systems this small
are a very rough approximation. From Figure 9.17 you see that α
determines the slope of the degree distribution, with a steeper slope
for α = 3. This means that the hubs in α = 3 are “smaller”, they do
not have a ridiculously high degree.
Figure 9.18 confirms this: in Figure 9.18(a) you see that, for α = 2,
you have only one obvious hub that is head and shoulders above the
(a) α = 2
(b) α = 3
Figure 9.18: An example of two
networks with scale free degree
distributions, with different α
exponents.

<!-- p.148 -->
148
the atlas for the aspiring network scientist
30 Bear with me, I know it has probably
doubled by the time you read this
paragraph.
rest, practically connected to the entire network. In Figure 9.18(b),
instead, you still have a clear winner catching your eye (in the top),
but it is much closer to the second best hub.
The average degree is heavily influenced by the outliers with
thousands of connections. For instance, in Figure 9.16 the average
degree is equal to three, meaning that around 70% of nodes are
below average. This is well illustrated by the stadium example: you
have a stadium with 79, 999 individuals sampled at random from
the US population. If you calculate their average net worth you’ll
obtain a value – it’s difficult to be precise, but let’s say it’s around
$100, 000. So their total net worth is ∼8 billion dollars. However,
the 80, 000th person entering the stadium is our outlier hub: Jeff
Bezos. His net worth alone is 192 billion dollars30. The new average
is 200 billion divided by 80 thousand people: 2.5 million dollars. The
average shifted dramatically: 2.5 million is very different from 100
thousand. This is because net worth distributes broadly and thus
has a crazy variance, which causes tremendous shifts in the average.
This makes it incorrect to apply to this kind of distribution traditional
statistics that are based on variance and standard deviation – such as
regression analysis, as we’ll see in the next section.
0.001
0.01
0.1
1
1
10
100
p(k>=x)
x
10-3
10-2
10-1
100
100
101
102
103
104
p(k>=x)
x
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
p(k>=x)
x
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
p(k>=x)
x
Figure 9.19: A showcase of
broad degree distributions from
the same networks used in
the examples in the previous
section.
Early works have found power law degree distributions in many
networks, prompting the belief that scale free networks are ubiqui-
tous. In fact, this seems true. Figure 9.19 shows the CCDFs of many
networks: protein interactions, PGP, Slashdot, DBpedia concept
network, Gowalla, Internet autonomous system routers.
But we need to be aware of our tendency of seeing patterns when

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
