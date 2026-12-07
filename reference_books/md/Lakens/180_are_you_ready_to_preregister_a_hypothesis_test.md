# Preregistration and Transparency > Are you ready to preregister a hypothesis test?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 411-412. Cite as [Lakens/180_are_you_ready_to_preregister_a_hypothesis_test.md p.N].

<!-- p.411 -->
13.6. What Does a Formalized Analytic Strategy Look Like?
people who did not read this text”) it is not clear what alpha level I plan to use for the t-test,
or whether I will perform Student’s t-test or Welch’s t-test. Researchers often implicitly
treat a p > 0.05 as falsifying a prediction, but this is a common misconception of p-values,
and a hypothesis is often better falsified using a statistical test that can reject the presence of
predicted outcomes, such as an equivalence test. Specifying explicitly how you will evaluate
a hypothesis makes it clear how your prediction will be proven wrong.
In Lakens & DeBruine (2020) we discuss how a good way to remove ambiguity in a hy-
pothesis test described in a preregistration document is to make sure it is machine readable.
Machines are notoriously bad at dealing with ambiguous descriptions, so if the hypothesis is
understandable for a machine, it will be clearly specified. A hypothesis is tested in an analysis
that takes data as input and returns test results. Some of these test results will be compared
to criteria, used in the evaluation of the test result. For example, imagine a hypothesis predicts
that the mean in one group will be higher than the mean in another group. The data is
analyzed with Welch’s t-test, and if the resulting p-value is smaller than a specified criterion
alpha (e.g., 0.01) the prediction is evaluated as being corroborated. Our prediction is falsified
if we can reject effects deemed large enough to matter in an equivalence test, and the result
is inconclusive otherwise. In a clear preregistration of a hypothesis test, all these components
(the analysis, the way results will be compared to criteria, and how results will be evaluated
in terms of corroborating of falsifying a prediction) will be clearly specified.
The most transparent way to specify the statistical hypothesis is in analysis code. The
gold standard for a preregistration is to create a simulated dataset that looks like the data
you plan to collect, and write an analysis script that can be run on the dataset you plan to
collect. Simulating data might sound difficult, but there are great packages for this in R,
and an increasing number of tutorials. Since you will need to perform the analyses anyway,
doing so before you collect the data helps you to carefully think through your experiment.
By preregistering the analysis code, you make sure all steps in the data analysis are clear,
including assumption checks, exclusion of outliers, and the exact analysis you plan to run
(including any parameters that need to be specified for the test). For some examples, see
https://osf.io/un3zx, https://osf.io/c4t28, and section 25 of https://osf.io/gjsft/.
In addition to sharing the analysis code, you will need to specify how you will evaluate
the test result when the analysis code is run on the data you will collect. This is often not
made explicit in preregistrations, but it is an essential part of a hypothesis test, especially
when there are multiple primary hypotheses, such as in our prediction that “Researchers
who have read this text will become better at controlling their alpha level and more clearly
specify what would corroborate or falsify their prediction”. If our hypothesis really predicts
that both of these outcomes should occur, then the evaluation of our hypothesis should
specify that the prediction is falsified if only one of these two effects occurs.
401

<!-- p.412 -->
Chapter 13. Preregistration and Transparency
13.7 Are you ready to preregister a hypothesis test?
It should often happen that the theory you use to make predictions is not strong enough to
lead to falsifiable hypotheses. Especially early in research lines there are too many uncertain-
ties about which analyses we will run, or which effects would be too small to matter. At
these stages in the research process, it is more common to have a cyclical approach where
researchers do an experiment to see what happens, use the insights to reformulate their the-
ory, and design another experiment. The philosopher of science Van Fraassen summarizes
this in his statement: “experimentation is the continuation of theory construction by other
means.” During this process, we often need to examine whether certain assumption we
make hold. This often requires tests of auxiliary hypotheses concerning the measures and
manipulations we use (Uygun Tunç & Tunç, 2022).
As you prepare a preregistration document, you might be faced with many uncertainties
that you don’t exactly know how to address. It might be that this is a sign that you are not
yet ready to preregister a prediction. When testing hypotheses, corroborating a prediction
should be impressive, and falsifying a prediction should be consequential for the theory you
are testing. If you make arbitrary choices as you write down your predictions, the test might
be neither impressive nor consequential. Sometimes you just want to collect data to describe,
examine the relationship between variables, or explore boundary conditions, without testing
anything. If that’s the case, don’t feel forced into a hypothesis testing straight-jacket (Scheel,
Tiokhin, et al., 2021). Of course, such a study also does not allow you to make any claims
that have been severely tested, but that should not be the goal of every study, especially in
new research lines.
13.8 Test Yourself
In this assignment we will go through the steps to complete a high-quality preregistration.
This assignment will continue in the next chapter, where we will focus on a computationally
reproducible analysis pipeline and implementing open science practices such as sharing data
and code. Open science is a set of practices for reproducibility, transparency, sharing, and
collaboration based on openness of data and tools that allows others to reuse and scrutinize
research. You might want to complete this assignment for a real research project you are
involved in. If you are not involved in any real research projects, you can perform a simple
study analyzing publicly accessible data just for this assignment. I will illustrate this using a
hypothesis that can be answered based on movie ratings on the Internet Movie Database
(IMDB). You can come up with any hypothesis you want based on another data source (but
don’t spend to much time on data collection, as that is not the goal if this assignment).
To organize your preregistration, you can follow templates others have created, which you
can find at https://osf.io/zab38/wiki/home/. The default OSF preregistration template
402
