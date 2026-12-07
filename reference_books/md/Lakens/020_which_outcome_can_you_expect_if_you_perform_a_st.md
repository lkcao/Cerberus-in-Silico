# Error control > Which outcome can you expect if you perform a study?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 54-56. Cite as [Lakens/020_which_outcome_can_you_expect_if_you_perform_a_st.md p.N].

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

<!-- p.55 -->
2.1. Which outcome can you expect if you perform a study?
Figure 2.1: Difference between Type 1 and Type 2 errors. Figure made by Paul Ellis
So, for the next study you will perform, which of the four possible outcomes is most likely?
First, let’s assume you have set the alpha level to 5%. Furthermore, let’s assume you have
designed a study so that it will have 80% power (and for this example, let’s assume that
Omniscient Jones knows you indeed have exactly 80% power). The last thing to specify is
the probability that the null hypothesis is true. Let’s assume for this next study you have no
idea if the null hypothesis is true or not, and that it is equally likely that the null hypothesis
is true, or the alternative hypothesis is true (both have a probability of 50%). We can now
calculate what the most likely outcome of such a study is.
Before we perform this calculation, take a moment to think if you know the answer. You
might have designed studies with a 5% alpha level and 80% power, where you believed it
was equally likely that 𝐻0 or 𝐻1 was true. Surely, it is useful to have reasonable expectations
about which result to expect, when we perform such a study? Yet in my experience, many
researchers perform without thinking about these probabilities at all. They often hope to
observe a true positive, even when in the situation described above, the most likely outcome
is a true negative. Let’s now calculate these probabilities.
Let’s assume we perform 200 studies with a 5% alpha level, 80% power, and a 50% probability
that 𝐻0 is true. How many false positives, true positives, false negatives, and true negatives
should we expect in the long run?
45

<!-- p.56 -->
Chapter 2. Error control
𝐻0 True (50%)
𝐻1 True (50%)
Significant Finding (Positive
result) 𝛼= 5%, 1-𝛽= 80%
False Positive 5% × 50%
= 2.5% (5 studies)
True Positive 80% ×
50% = 40% (80 studies)
Non-Significant Finding
(Negative result) 1-𝛼= 95%, 𝛽=
20%
True Negative 95% ×
50% = 47.5% (95
studies)
False Negative 20% ×
50% = 10% (20 studies)
In the table above we see that 2.5% of all studies will be a false positive (a 5% Type 1 error rate,
multiplied by a 50% probability that 𝐻0 is true). 40% of all studies will be a true positive (80%
power multiplied by a 50% probability that 𝐻1 is true). The probability of a false negative
is 10% (a 20% Type 2 error rate multiplied by a 50% probability that 𝐻1 is true). The most
likely outcome is a true negative, with 47.5% (a 95% probability observing a non-significant
result, multiplied by a 50% probability that 𝐻0 is true). You can check that these percentages
sum to 100, so we have covered all of the possibilities.
It might be that you are not too enthusiastic about this outlook, and you would like to
perform studies that have a higher probability of observing a true positive. What should you
do? We can reduce the alpha level, increase the power, or increase the probability that 𝐻1 is
true. As the probability of observing a true positive depends on the power, multiplied by
the probability that 𝐻1 is true, we should design studies where both of these values are high.
Statistical power can be increased by changes in the design of the study (e.g., by increasing
the sample size). The probability that 𝐻1 is true depends on the hypothesis you are testing.
If the probability that 𝐻1 is true is very high from the outset, you are at the risk of testing
a hypothesis that is already established with enough certainty. A solution, which might
not happen that often in your career, is to come up with the test of a hypothesis that is not
trivial, but that which, when you explain it to your peers, makes a lot of sense to them. In
other words, they would not have come up with the idea themselves, but after explaining it
to them, they think it is extremely plausible. Such creative research ideas will most likely be
very rare in your academic career, if you ever have any at all. Not all research needs to be
this ground-breaking. It is also extremely valuable to perform replication and extension
studies where it is relatively likely that 𝐻1 is true, but the scientific community still benefits
from knowing that findings generalize to different circumstances.
2.2 Positive predictive value
John Ioannidis wrote a well known article titled “Why Most Published Research Findings
Are False” (Ioannidis, 2005). At the same time, we have learned that if you set your alpha
at 5%, the Type 1 error rate will not be higher than 5% (in the long run). How are these
two statements related? Why aren’t 95% of published research findings true? The key to
understanding this difference is that two different probabilities are calculated. The Type 1
46
