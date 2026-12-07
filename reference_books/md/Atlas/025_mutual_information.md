# I Background Knowledge > Statistics > Mutual Information

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 50-53. Cite as [Atlas/025_mutual_information.md p.N].

<!-- p.50 -->
50
the atlas for the aspiring network scientist
 0
 0.2
 0.4
 0.6
 0.8
 1
 0
 5000
 10000
 15000
 20000
p(Visiting)
Distance (KM)
(a)
 0
 0.2
 0.4
 0.6
 0.8
 1
 0
 1
 2
 3
 4
 5
p(Visiting)
log(Distance (KM))
(b)
Figure 3.11: Data with skewed
distributions across various
orders of magnitude. (a) Linear
plot. (b) Same data, with the x
axis log-transformed.
21 Charles Spearman. The proof and
measurement of association between
two things. Am J Psychol, 15:72–101, 1904
of your data before you calculate a correlation. In Figure 3.11(a) you
can see a pair of variables with an non-linear relationship – the proba-
bility of deciding to visit a friend living at a given distance. Once you
take the logarithm of the distance (Figure 3.11(b)), a linear relation-
ship with the visit probability comes to the surface. Often, you can
log both variables.
Most of the times you can stop here, but when this fails you still
have one tool that allows to calculate correlations of data related in
just about any way. As long as a change in one variable monoton-
ically correspond to a change in the other (so, no U- or A-shapes
where the direction of the relationship changes midway), you can
summarize this with the Spearman rank correlation21. You do not
assume anything at all about how much each variable changes as the
other changes. The Spearman rank correlation is still normalized
to take values between −1 and +1 with the exact same meaning as
Pearson.
How can you achieve this? It’s actually rather simple. You still cal-
culate a Pearson correlation. But rather than calculating it directly on
the values of your variable, you do it on their ranks. The observation
with the highest value becomes a 1, the second largest becomes a 2,
and so on. Then, you calculate the Pearson correlation of these ranks.
That is why this is called the Spearman rank correlation.
Figure 3.12 provides some examples. You can see what a mono-
tonic but not linear relationship looks like (Figure 3.12(a)), that for
data fitting the Pearson’s assumptions Spearman returns comparable
values (Figure 3.12(b)), and the robustness of Spearman to outliers
(Figure 3.12(c)).
3.5
Mutual Information
Mutual Information (MI) is a key concept in information theory. It
is another measure of how related two variables are. You can see it
as a sort of a special correlation. Formally, MI quantifies how much
information you obtain about one variable if you know the value
of the other variable. For example, if we know how tall someone is,

<!-- p.51 -->
statistics
51
60
90
120
150
180
210
240
150
160
170
180
190
Weight
Height
(a)
40
50
60
70
80
90
100
110
150
160
170
180
190
Weight
Height
(b)
40
60
80
100
120
140
160
150
160
170
180
190
Weight
Height
(c)
Figure 3.12: Three pairs of vari-
ables showing the difference
between the Pearson (ρ(H, W))
and the Spearman (ρR(H, W))
correlation coefficients.
22 Thomas M Cover. Elements of in-
formation theory. John Wiley & Sons,
1999
23 David JC MacKay. Information
theory, inference and learning algorithms.
Cambridge university press, 2003
24 Claude Elwood Shannon. A mathemat-
ical theory of communication. The Bell
system technical journal, 27(3):379–423,
1948
25 Andrei N Kolmogorov. Three ap-
proaches to the quantitative definition
ofinformation’. Problems of information
transmission, 1(1):1–7, 1965
does this allow us to make a better guess at their weight? How much
better? This “amount of information” is usually measured in bits.
To understand MI, we need to take a quick crash course on infor-
mation theory22,23, which starts with the definition of information
entropy. It is a lot to take in, but we will extensively use these con-
cepts when it comes to link prediction and community discovery in
Parts VII and X, thus it is a worthwhile effort.
Consider Figure 3.13. The figure contains a representation of a
vector of six elements that can take three different values. The first
thing we want to know is how many bits of information we need to
encode its content.
X
X
= 0
= 10
= 11
0
0
0
10
10
11
9 bits
6 values
= 9 / 6
= 1.5 bits/value
Figure 3.13: A simple example
to understand information
entropy. From left to right: the
vector x has six elements tak-
ing three different values. We
can encode each value with
a sequence of zeros and ones.
Doing so allows us to transmit
x’s six elements using nine bits
of information. This means that
the number of bits per value is
1.5.
We can be smart and use the shortest codes for the elements that
appear most commonly, in this case the red square. Every time
we see a red square, we encode it with a zero. If we don’t see a
red square, we write a one, which means that we need to look at a
second bit to know whether we saw a blue or a green square. If it
was a blue square, we write a zero, if it was green we write another
one. With these rules, we can encode the original vector using nine
bits, i.e. we use 1.5 bits per element.
This is close to – but not exactly – the definition of information
entropy. In information entropy, we weigh the probability of an event
by its logarithm24,25.

<!-- p.52 -->
52
the atlas for the aspiring network scientist
26 The amount of information of an
event is a function that only depends
on the probability p of the event to
happen, e.g. ia = f (pa) for event a. If
we have two events, a and b, happening
with probability pa and pb, the event
c defined as a and b happening has
probability pc = papb. Now, each
event also gives you an amount of
information, namely ia and ib. When
c happens, it means that both a and b
happened, thus you got both pieces of
information, or ic = ia + ib. What we
just said can be rewritten as f (pc) =
f (pa) + f (pb), given the equation at
the beginning. Since pc = papb, then
we can also rewrite the equation as
f (papb) = f (pa) + f (pb). The only
function f that we can possibly plug
into this equation maintaining it true
is the logarithm. Since probabilities
are lower than 1, the logarithm would
be lower than zero, which would be
nonsense – you cannot get negative
information. Thus we take the negated
logarithm: ia = −log(pa).
Consider flipping a coin. Once you know the result, you obtain
one bit of information. That is because there are two possible events,
equally likely with a probability p of 50%. Generalizing to all possi-
ble cases, every time an event with probability p occurs, it gives you
−log2(p) bits of information for... reasons26. So, the total informa-
tion of an event is the amount of information you get per occurrence
times the probability of occurrence: −p log2(p). Summed over all
possible events i in x: Hx = −∑
i
pi log2(pi), which is Shannon’s infor-
mation entropy – how many bits you need to encode the occurrence
of all events.
Mutual information is defined for two variables. As I said, it is the
amount of information you gain about one by knowing the other, or
how much entropy knowing one saves you about the other. Consider
Figure 3.14. It shows the relationship between two vectors, x and y.
Note how y has equally likely outcomes: each color appears three
times. However, if we observe a green square in x, we know with
100% confidence that the corresponding square in y is going to be
purple. This means that, knowing x’s values gives us information
about y’s value. Mathematically speaking, mutual information is the
amount of information entropy shared by the two vectors.
It would take −log2(1/3) ∼1.58 bits to encode y on its own (it is
a random coin with three sides). However, knowing x’s values makes
you able to use the inference rules we see in Figure 3.14. Those rules
are helpful: note how our confidence is almost always higher than
33%, which is the probability of getting y’s color right without any
further information. The rules will save you around 0.79 bits, which
is x and y’s mutual information.
The exact formulation of mutual information is similar to the
formula of entropy:
If 
then 
(100%)
If 
then 
(50%)
If 
then 
(50%)
X
Y
If 
then 
(66%)
If 
then 
(33%)
Figure 3.14: An illustration
of what mutual information
means for two vectors. Vector
y has equal occurrences for its
values (there is one third prob-
ability of any colored square).
However, if we know the value
of x we can usually infer the
corresponding y value with a
higher than chance confidence.

<!-- p.53 -->
statistics
53
MIxy = ∑
j∈y ∑
i∈x
pij log
 
pij
pipj
!
,
where pij is the joint probability of i and j. The meat of this equa-
tion is in comparing the joint probability of i and j happening with
what you would expect if i and j were completely independent. If
they are, then pij = pipj, which means we take the logarithm of one,
which is zero. But any time the happening of i and j is not indepen-
dent, we add something to the mutual information. That something
is the number of bits we save.
3.6
Summary
1. If you want to know what an average observation looks like in a
variable, you might want to calculate the mean or the median.
2. The average observation will deviate from the mean: to estimate
how far from the mean it will be on average, you can calculate the
variance or the standard deviation.
3. Data can be skewed, meaning it distributes asymmetrically around
the mean. There could be long or fat tails, depending how extreme
and uncommon outliers are. The more skewed your data is, the
more mean and median will disagree.
4. There are important distributions one should know: uniform,
where all values are equally likely; normal, where values clus-
ter around the mean; and various skewed distributions such as
exponential, lognormal, and power law.
5. A cumulative distribution tells you the probability of observing a
a values equal to or smaller than a given threshold.
6. The p-value tells you the probability of making a given observa-
tion under the null hypothesis (no change, no effect, nothing inter-
esting is happening). A low p-value can prove the null hypothesis
wrong but a high p-value does not prove the null hypothesis is
true.
7. If you do multiple experiments, you need to correct the p-values
you get otherwise you are going to misinterpret them.
8. When you have two variables, covariance tells you how much
the two change together. Correlation coefficients are normalized
covariances that do not change depending on the scale of the data.
If your variables have a non-linear relationship, you need to use a
correlation coefficient that can handle it.
