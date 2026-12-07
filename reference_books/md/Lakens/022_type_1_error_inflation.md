# Error control > Type 1 error inflation

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 59-61. Cite as [Lakens/022_type_1_error_inflation.md p.N].

<!-- p.59 -->
2.3. Type 1 error inflation
hypothesis is true, and all studies are published, only then are 1 in 20 studies, in the long
run, false positives (and the rest correctly reveal no statistically significant difference). It
also explains why the common p-value misconception “If you have observed a significant
finding, the probability that you have made a Type 1 error (a false positive) is 5%.” is not
correct, because in practice the null hypothesis is not true in all tests that are performed
(sometimes the alternative hypothesis is true). Importantly, as long as there is publication
bias (where findings with desired results end up in the scientific literature, and for example
non-significant results are not shared) then even if researchers use a 5% alpha level, it is quite
reasonable to assume much more than 5% of significant findings in the published literature
are false positives. In the scientific literature, the false positive report probability can be
quite high, and under specific circumstances, it might even be so high that most published
research findings are false. This will happen when researchers examine mostly studies where
1) the null hypothesis is true, 2) with low power, or 3) when the Type 1 error rate is inflated
due to p-hacking or other types of bias.
2.3 Type 1 error inflation
Figure 2.3: Quote from the 1830 book by Babbage, “Reflections on the Decline of Science
in England And on Some of Its Causes.”
49

<!-- p.60 -->
Chapter 2. Error control
If you perform multiple comparisons, there is a risk that the Type 1 error rate may become
inflated. When multiple comparisons are planned, in some cases it is possible to control the
Type 1 error rate by lowering the alpha level for each individual analysis. The most widely
known approach to control for multiple comparisons is the Bonferroni correction, where
the alpha level is divided by the number of tests that is performed. However, researchers also
often use informal data analysis strategies that inflate the Type 1 error rate. Babbage (1830)
already complained about these problematic practices in 1830, and two centuries later, they
are still common. Barber (1976) provides an in-depth discussion of a range of approaches,
such as eyeballing the data to decide which hypotheses to test (sometimes called “double
dipping”); selectively reporting only those analyses that confirm predictions and ignoring
non-significant results, collecting many variables and performing multitudes of tests, or
performing sub-group analyses when the planned analysis yields nonsignificant results; or
after a nonsignificant prediction, deriving a new hypothesis that is supported by the data,
and testing the hypothesis on the data that the hypothesis was derived from (sometimes
called HARKing, Hypothesizing After Results are Known (Kerr, 1998)). Many researchers
admit to having used practices that inflate error rates (see section about questionable research
practices in Chapter 15 on research integrity). I myself have used such practices in the first
scientific article I published, before I was fully aware of how problematic this was - for an
article that my co-authors and I published several years later in which we reflect on this, see
Jostmann et al. (2016).
For some paradigms, researchers have a lot of flexibility in how to compute the main depen-
dent variable. Elson and colleagues examined 130 publications that used the Competitive
Reaction Time Task, in which participants select the duration and intensity of blasts of an
unpleasent noise to be delivered to a competitor (Elson et al., 2014). The task is used to
measure ‘aggressive behavior’ in an ethical manner. To compute the score, researchers can
use the duration of a noise blast, the intensity, or a combination thereof, averaged over any
number of trials, with several possible transformations of the data. The 130 publications
that were examined reported 157 different quantification strategies in total, showing that
most calculations of the dependent variable were unique, used only in a single article. One
might wonder why the same authors sometimes used different computations across arti-
cles. One possible explanation is that they used this flexibility in the data analysis to find
statistically significant results.
50

<!-- p.61 -->
2.4. Optional stopping
Figure 2.4: Plot of publications using CRTT (blue) and unique quantifications of the
measure (red). Figure from FlexibleMeasures.com by Malte Elson.
2.4 Optional stopping
Figure 2.5: Screenshot a scientific paper explicitly admitting to using optional stopping.
One practice that inflates the Type 1 error rate is known as optional stopping. In optional
stopping a researcher repeatedly analyzes the data, continues the data collection when the
test result is not statistically significant, but stops when a significant effect is observed. The
quote from a published article in Figure 2.5 is an example where researchers transparently
report they used optional stopping, but more commonly people do not disclose the use of
optional stopping in their methods sections. In recent years, many researchers have learned
that optional stopping is problematic. This has led some to the general idea that you should
never collect data, look at whether the results are significant, and stop data collection when
the result is significant, or if not, continue data collection. That is not the correct conclusion,
and is an example of becoming too inflexible. The correct approach — to collect data in
batches, called sequential analysis — has been extensively developed by statisticians, and
is used in many medical trials. We discuss sequential analyses in Chapter 10. The main
lesson is that certain research practices can increase the flexibility and efficiency of studies
you perform, when done right, but the same practices can inflate the Type 1 error rate when
done wrong. Let’s therefore try to get a better understanding of when and how we risk
inflating our Type 1 error rate with optional stopping, and how to do this correctly using
sequential analysis.
Using the interactive app below, you can simulate an ongoing data collection. After 10
participants in each condition, a p-value is calculated by performing an independent t-test,
51
