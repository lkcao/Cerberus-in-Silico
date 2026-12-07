# I Background Knowledge > Statistics > Correlation Coefficients

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 48-50. Cite as [Atlas/024_correlation_coefficients.md p.N].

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

<!-- p.49 -->
statistics
49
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
(c)
Figure 3.9: Three examples of
datasets with (a) positive, (b)
no, and (c) negative covariance
between height and weight.
Covariance (cov(H, W)) and
correlation (ρ(H, W)) values
below the scatter plots.
height in meters rather than centimeters, its covariance with weight
will change, but its Pearson correlation with weight will stay the
same. The Pearson correlation can only take values between −1
(perfect anticorrelation) and +1 (perfect correlation).
The Pearson correlation coefficient is nice and it is used for many
things – including in network science to predict links (Section 23.7),
project bipartite networks (Section 26.2), estimate assortativity (Sec-
tion 31.1), ... you get the idea. There are a couple of problems with
the Pearson correlation. The first is that it only estimates how mono-
tone a relationship is: this means that it wants variables to always
vary together in the same general direction. Figure 3.10 shows a cou-
ple of non-monotone relationships – the classic “U” and “inverted
U” shapes. In this case, even if there clearly is a relationship, Pearson
will return zero and there isn’t much you can do about it.
Injury Risk
Physical Activity Level
(a)
p(New Invention)
# Inventions
(b)
Figure 3.10: Two non monotone
relationships (a) U-shaped:
if you never exercise you’re
frail and prone to injury, and
if you exercise too much you
have more chances to injury
yourself. (b) Inverted U-shaped
(or A-shaped): if there are no
inventions innovation is hard, if
there are too many innovations
there’s nothing left to innovate.
The second issue is that, even if the variables have a roughly
monotone relationship, Pearson only measures it accurately if this
relationship is linear. Pearson will give us the wrong idea if increases
in one variable are associated with changes in another variable, but
less and less so. For example, we visit our friends less often if they
live further away from us, but moving 20 kilometers away if they
lived next door before could make a big difference, whereas moving
20 extra kilometers away if they already lived in another country is
not so meaningful.
One neat trick you can often do to fix this is to do a log-transformation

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
