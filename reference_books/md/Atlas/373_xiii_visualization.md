# XIII Visualization

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 711-712. Cite as [Atlas/373_xiii_visualization.md p.N].

<!-- p.711 -->
Part XIII
Visualization

<!-- p.712 -->
1 Francis J Anscombe. Graphs in
statistical analysis. The american
statistician, 27(1):17–21, 1973
49
Node Visual Attributes
Data visualization is at the core of any data analysis undertaking –
call it statistics, data science, or whatever else. There are two reasons
why: gathering insights in exploratory data analysis, and presenting
your results.
Let’s start from gathering insights. It is sometimes – not always! –
easier to spot patterns when you look at them with a proper visual-
ization, rather than relying on summary statistics. The classical case
for this position is the Anscombe quartet1. In Figure 49.1(a) you have
four datasets of two variables.
I
II
III
IV
x
y
x
y
x
y
x
y
10
8.04
10
9.14
10
7.46
8
6.58
8
6.95
8
8.14
8
6.77
8
5.76
13
7.58
13
8.74
13
12.74
8
7.71
9
8.81
9
8.77
9
7.11
8
8.84
11
8.33
11
9.26
11
7.81
8
8.47
14
9.96
14
8.1
14
8.84
8
7.04
6
7.24
6
6.13
6
6.08
8
5.25
4
4.26
4
3.1
4
5.39
19
12.5
12
10.84
12
9.13
12
8.15
8
5.56
7
4.82
7
7.26
7
6.42
8
7.91
5
5.68
5
4.74
5
5.73
8
6.89
(a)
4
6
8
10
12
4
6
8
10
12
14
16
18
y
x
4
6
8
10
12
4
6
8
10
12
14
16
18
y
x
4
6
8
10
12
4
6
8
10
12
14
16
18
y
x
4
6
8
10
12
4
6
8
10
12
14
16
18
y
x
I
II
III
IV
(b)
Figure 49.1: (a) Four datasets
with x and y coordinates. (b)
Data visualization of (a) in the
form of a scatter plot.
In all datasets, these variables have the same mean and standard
deviation, the same correlation and even drawing a regression line
between the two variables leads to the same result. You’d think that
the four datasets are identical and no clear patterns distinguish them.
However, simply seeing how these datasets look like – as I show in
Figure 49.1(b) with a humble scatter plot – immediately tells you that
there’s something interesting going on.
