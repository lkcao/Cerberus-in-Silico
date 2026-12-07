# I Background Knowledge > Statistics

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 39-39. Cite as [Atlas/020_statistics.md p.N].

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
