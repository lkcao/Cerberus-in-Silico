# Preregistration and Transparency > What Does a Formalized Analytic Strategy Look Like?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 409-411. Cite as [Lakens/179_what_does_a_formalized_analytic_strategy_look_li.md p.N].

<!-- p.409 -->
13.6. What Does a Formalized Analytic Strategy Look Like?
Figure 13.4: Examples of reporting practices that lead to tests with higher or lower severity
and claims with higher or lower validity.
There are different reasons to deviate from a preregistration. Lakens (2024) distingsuishes:
1) unforeseen events, 2) errors in the preregistration, 3) missing information, 4) violations
of untested assumptions, and 5) falsification of auxiliary hypotheses. Some deviations
have no impact on the test severity, while others decrease the severity substantially, even if
they are often still more severe than non-preregistered tests. Under some circumstances
deviating from a preregistration can increase the severity of a test. It can also be justified to
deviate from a preregistration if doing so increases the validity of the inference. For every
deviation clearly specify when, where, and why a deviation from a preregistration occurred,
followed by an evaluation of the impact of the deviation on the severity of the test (and
where relevant, the validity of the inference). Forms to report deviations are available online
(e.g., https://osf.io/6fk87 and https://osf.io/yrvcg).
13.6 What Does a Formalized Analytic Strategy Look Like?
A hypothesis test is a methodological procedure to evaluate a prediction that can be described
on a conceptual level (e.g., “Learning how to preregister improves your research”), an
operationalized level(e.g., “Researcherswhohavereadthistextwillcontroltheiralphalevel
more carefully, and they will more precisely specify what would corroborate or falsify their
prediction in a preregistration document”), and a statistical level (e.g., “An independent
t-test comparing coded preregistration documents written by people who read this text
will show a statistically lower number of ways in which the hypothesis could be tested,
which implies more careful Type 1 error control, compared to people who did not read this
text”). In a preregistration document, the goal should be to specify the hypothesis in detail
at the statistical level. Furthermore, each statistical hypothesis should be clearly linked to
the conceptual and operationalized level. In some studies people perform multiple tests,
399

<!-- p.410 -->
Chapter 13. Preregistration and Transparency
and it is often not clear which pattern of results would falsify the researchers’ predictions.
Currently, preregistrations differ widely in how detailed they are, and not all preregistration
have sufficient detail to treat them as confirmatory tests of predictions (Waldron & Allen,
2022).
Figure 13.5: Different study types plotted on a dimension from fully exploratory to fully
confirmatory (from Waldron & Allen, 2022).
Preregistration is a relatively new practice for most researchers. It should not be surprising
that there is often quite some room for improvement in the way researchers preregister.
It is not sufficient to preregister - the goal is to preregister well enough so that others can
evaluate the severity with which you tested your hypothesis. How do we do this? First, it
is important to acknowledge that it is difficult to describe a hypothesis verbally. Just like
we use notation to describe statistics because it removes ambiguity, verbal descriptions of
hypotheses rarely sufficiently constrain potential flexibility in the data analysis.
For example, in the verbal description of a statistical hypothesis in the previous paragraph
(which read “An independent t-test comparing coded preregistration documents written
by people who read this text will show a statistically lower number of ways in which the
hypothesis could be tested, which implies more careful Type 1 error control, compared to
400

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
