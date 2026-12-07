# Error control

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 53-54. Cite as [Lakens/019_error_control.md p.N].

<!-- p.53 -->
2
Error control
In the previous chapter on p-values we learned that in the Neyman-Pearson approach to
hypothesis testing the goal is to make scientific claims while controlling how often you will
make a fool of yourself in the long run. At the core of this frequentist approach to statistics
lies the idea of error control: the desire to make scientific claims based on a methodological
procedure that, when the assumptions are met, limits the percentage of incorrect claims to a
desired maximum value. Frequentist statistics differs from Bayesian approaches to statistics,
which focus on the probability of an event given some prior knowledge or personal belief.
By focusing on long run probabilities, frequentist statistical approaches that rely on error
control can not make statements about the probability that a hypothesis is true based on
the data from a single study. As Neyman and Pearson (1933) write:
But we may look at the purpose of tests from another view-point. Without
hoping to know whether each separate hypothesis is true or false, we may
search for rules to govern our behaviour with regard to them, in following
which we insure that, in the long run of experience, we shall not be too
often wrong.
Researchers often do not control error rates when they make claims, and sometimes in-
tentionally use flexibility in the data analysis to ‘p-hack’ or cherry-pick one out of many
performed analyses that shows the results they wanted to see. From an error-statistical
approach to statistical inferences, this is problematic behavior, as Mayo (2018) writes:
The problem with cherry picking, hunting for significance, and a host
of biasing selection effects – the main source of handwringing behind
the statistics crisis in science – is they wreak havoc with a method’s error
43

<!-- p.54 -->
Chapter 2. Error control
probabilities. It becomes easy to arrive at findings that have not been
severely tested.
2.1 Which outcome can you expect if you perform a study?
If you perform a study and plan to make a claim based on the statistical test you plan
to perform, the long run probability of making a correct claim or an erroneous claim is
determined by three factors, namely the Type 1 error rate, the Type 2 error rate, and the
probability that the null hypothesis is true. There are four possible outcomes of a statistical
test, depending on whether or not the result is statistically significant, and whether or not
the null hypothesis is true.
False Positive (FP): Concluding there is a true effect, when there is a no true effect (𝐻0 is
true). This is also referred to as a Type 1 error, and indicated by 𝛼.
False Negative (FN): Concluding there is a no true effect, when there is a true effect (𝐻1 is
true). This is also referred to as a Type 2 error, and indicated by 𝛽.
True Negative (TN): Concluding there is no true effect, when there is indeed no true effect
(𝐻0 is true). This is the complement of a False Positive, and is thus indicated by 1 - 𝛼.
True Positive (TP): Concluding there is a true effect, when there is indeed a true effect (𝐻1
is true). This is the complement of a False Negative, and is thus indicated by 1 - 𝛽.
The probability of observing a true positive when there is a true effect is, in the long run,
equal to the statistical power of your study. The probability of observing a false positive
when the null hypothesis is true is, in the long run, equal to the alpha level you have set, or
the Type 1 error rate.
44
