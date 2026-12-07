# Using p-values to test a hypothesis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 13-14. Cite as [Lakens/002_using_p_values_to_test_a_hypothesis.md p.N].

<!-- p.13 -->
1
Using p-values to test a hypothesis
Scientists can attempt to answer a wide range of questions by collecting data. One question
that interests scientists is whether measurements that have been collected under different
conditions differ, or not. The answer to such a question is an ordinal claim, where a
researcher states the average of the measurements is larger, or smaller, or the same, when
comparing conditions. For example, a researcher might be interested in the hypothesis that
students learn better if they do tests, during which they need to retrieve information they
have learned (condition A), compared to not doing tests, but spending all of their time
studying (condition B). After collecting data, and observing that the mean grade is higher
for students who spent part of their time doing tests, the researcher can make the ordinal
claim that student performance was better in condition A compared to condition B. Ordinal
claims can only be used to state that there is a difference between conditions. They do not
quantify the size of the effect.
To make ordinal claims, researchers typically rely on a methodological procedure known
as a hypothesis test. One part of a hypothesis test consists of computing a p-value and
examining whether there is a statistically significant difference. ‘Significant’ means that
something is worthy of attention. A hypothesis test is used to distinguish a signal (that is
worth paying attention to) from random noise in empirical data. It is worth distinguishing
statistical significance, which is only used to claim whether an observed effect is a signal
or noise, from practical significance, which depends on whether the size of the effect is
large enough to have any worthwhile consequences in real life. Researchers use a method-
ological procedure to decide whether to make an ordinal claim or not as a safeguard against
confirmation bias. In an internal report for Guinness brewery on the use of statistical tests
in an applied setting, William Gosset (or ‘Student’, who developed the t-test) already wrote
(1904):
On the other hand, it is generally agreed that to leave the rejection of
experiments entirely to the discretion of the experimenter is dangerous, as
3

<!-- p.14 -->
Chapter 1. Using p-values to test a hypothesis
he is likely to be biassed. Hence it has been proposed to adopt a criterion
depending on the probability of such a wide error occurring in the given
number of observations.
Depending on their desires, scientists might be tempted to interpret data as support for
their hypothesis, even when it is not. As Benjamini (2016) notes, a p-value “offers a first line
of defense against being fooled by randomness, separating signal from noise”. There are
indications that banning the use of p-values increases the ability of researchers to present
erroneous claims. Based on qualitative analyses of scientific articles published after the null
hypothesis significance ban in the journal Basic and Applied Social Psychology, Fricker
et al. (2019) conclude: “When researchers only employ descriptive statistics we found
that they are likely to overinterpret and/or overstate their results compared to a researcher
who uses hypothesis testing with the p < 0.05 threshold”. A hypothesis test, when used
correctly, controls the amount of time researchers will fool themselves when they make
ordinal claims.
1.1 Philosophical approaches to p-values
Before we look at how p-values are computed, it is important to examine how they are
supposed to help us make ordinal claims when testing hypotheses. The definition of a
p-value is the probability of observing the sample data, or more extreme data, assuming
the null hypothesis is true. But this definition does not tell us much about how we should
interpret a p-value.
The interpretation of a p-value depends on the statistical philosophy one subscribes to.
Ronald Fisher published ‘Statistical Methods for Research Workers’ in 1925 which popu-
larized the use of p-values. In a Fisherian framework a p-value is interpreted as a descriptive
continuous measure of compatibility between the observed data and the null hypothesis (or
the null model). The null hypothesis is a model of the data that is expected if there is no
effect. For example, if we assume scores from two groups of students are the same, and an
intervention in one of the two groups has no effect on the scores, the null model is that the
difference between the scores is distributed around zero with a certain standard deviation.
In a statistical test a researcher would examine if this null hypothesis can be rejected based
on the observed data, or not.
According to Fisher (1956), p-values “do not generally lead to any probability statement
abouttherealworld, but“arationalandwell-definedmeasureofreluctancetotheacceptance
ofthehypothesestheytest”(p.44). Thelowerthep-value, thegreaterthereluctancetoaccept
the null hypothesis. Spanos (1999) refers to the Fisherian approach as misspecification
testing,asusedwhentestingmodelassumptions. Inamisspecificationtest(suchasmeasures
of goodness of fit) the null hypothesis is tested against any unspecified alternative hypothesis.
4
