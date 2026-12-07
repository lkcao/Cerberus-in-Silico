# Meta-analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 331-331. Cite as [Lakens/151_meta_analysis.md p.N].

<!-- p.331 -->
11
Meta-analysis
Every single study is just a data-point in a future meta-analysis. If you draw small samples
from a population, the mean and standard deviation in the sample can differ considerably
from the mean and standard deviation in the population. There is great variability in small
samples. Parameter estimates from small samples are very imprecise, and therefore the 95%
confidence intervals around effect sizes are very wide. Indeed, this led Cohen (1994) to
write “I suspect that the main reason confidence intervals are not reported is that they are
so embarrassingly large!” If we want a more precise estimate of our parameter of interest,
such as the mean difference or correlation in the population, we need either run extremely
large single studies, or alternatively, combine data from several studies by performing a meta-
analysis. The most common approach to combine studies is to perform a meta-analysis of
effect size estimates.
You can perform a meta-analysis for a set of studies in a single article you plan to publish
(often called an internal meta-analysis), or you can search the literature for multiple studies
reported in as many different articles as possible, and perform a meta-analysis on all studies
others have published. An excellent introduction to meta-analyses is provided in the book by
Borenstein (2009). There is commercial software you can use to perform meta-analyses, but
I highly recommend against using such software. Almost all commercial software packages
lack transparency, and do not allow you to share your analysis code and data with other
researchers. In this chapter, we will be using R to perform a meta-analysis of effect sizes,
using the metafor package by Viechtbauer (2010). An important benefit of using metafor
is that your meta-analysis can be made completely reproducible. If you plan to perform a
narrative review, it is relatively little additional effort to also code the effect sizes and sample
size, and perform an effect size meta-analysis, and to code the statistical tests and p-values, to
perform a p-curve or z-curve analysis (which will be discussed in the next chapter on bias
detection).
321
