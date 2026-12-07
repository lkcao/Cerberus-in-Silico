# Using p-values to test a hypothesis > Test Yourself > Open Questions

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 51-53. Cite as [Lakens/018_open_questions.md p.N].

<!-- p.51 -->
1.8. Test Yourself
• (A) A p-value is the probability that the null hypothesis is true, given data that is as
extreme or more extreme than the data you have observed.
•
(B) A p-value is the probability that the alternative hypothesis is true, given data
that is as extreme or more extreme than the data you have observed.
• (C) A p-value is the probability of observing data that is as extreme or more extreme
than the data you have observed, assuming the alternative hypothesis is true.
• (D) A p-value is the probability of observing data that is as extreme or more extreme
than the data you have observed, assuming the null hypothesis is true.
1.8.3 Open Questions
1. What determines the shape of the p-value distribution?
2. How does the shape of the p-value distribution change when there is a true effect and
the sample size increases?
3. What is Lindley’s paradox?
4. How are p-values of continuous test statistics (e.g., t-tests) distributed when there is
no true effect?
5. What is the correct definition of a p-value?
6. Why is it incorrect to think that a non-significant p-value means that the null hypoth-
esis is true?
7. Why is it incorrect to think that a significant p-value means that the null hypothesis is
false?
8. Why is it incorrect to think that a significant p-value means that a practically important
effect has been discovered?
9. Why is it incorrect to think that if you have observed a significant finding, the proba-
bility that you have made a Type 1 error (a false positive) is 5%?
10. Why is it incorrect to think that 1 – p (e.g., 1 – 0.05 = 0.95) is the probability that the
effect will replicate when repeated?
11. What are differences between the Fisherian and Neyman-Pearson approach to inter-
preting p-values?
12. What does the null model, or the null hypothesis, represent in a null-hypothesis
significance test?
41

<!-- p.52 -->
Chapter 1. Using p-values to test a hypothesis
13. We cannot use a null hypothesis significance test to conclude there is no (meaningful)
effect. What are some statistical approaches we can use to examine if there is no
(meaningful) effect?
42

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
