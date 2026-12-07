# Likelihoods > Test Yourself > Questions about mixed results

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 94-98. Cite as [Lakens/037_questions_about_mixed_results.md p.N].

<!-- p.94 -->
Chapter 3. Likelihoods
Q4: Earlier we mentioned that with increasing sample sizes, we had collected stronger
relative evidence. Let’s say we would want to compare L(p = 0.4) with L(p = 0.5). What is
the likelihood ratio if 𝐻1 is 0.4, 𝐻0 is 0.5, and you flip 5 heads in 10 trials? From the two
possible ways to calculate the likelihood ratio (𝐻1/𝐻0 and 𝐻0/𝐻1), report the likelihood that
is greater than 1, and round to 2 digits after the decimal point.
Q5: What is the likelihood ratio if 𝐻1 is 0.4, 𝐻0 is 0.5, and you flip 50 heads in 100 trials?
From the two possible ways to calculate the likelihood ratio (𝐻1/𝐻0 and 𝐻0/𝐻1), report the
likelihood that is greater than 1, and round to 2 digits after the decimal point.
Q6: What is the likelihood ratio if 𝐻1 is 0.4, 𝐻0 is 0.5, and you flip 500 heads in 1000 trials?
From the two possible ways to calculate the likelihood ratio (𝐻1/𝐻0 and 𝐻0/𝐻1), report the
likelihood that is greater than 1, and round to 2 digits after the decimal point.
Q7: When comparing two hypotheses (p = X vs p = Y ), a likelihood ratio of:
• (A) 0.02 means that there is not enough evidence in the data for either of the two
hypotheses.
•
(B) 5493 means that hypothesis p = X is most supported by the data.
• (C) 5493 means that hypothesis p = X is much more supported by the data than p =
Y.
• (D) 0.02 means that the hypothesis that the data are 2% more likely under the
hypothesis that p = X than under the hypothesis that p = Y.
3.4.2 Questions about mixed results
Use the interactive calculator above to explore these calculations.
Q8: Which statement is correct when you perform 3 studies?
84

<!-- p.95 -->
3.4. Test Yourself
• (A) When 𝐻1 is true, alpha = 0.05, and power = 0.80, you are almost as likely
to observe one or more non-significant results (48.8%) as to observe only
significant results (51.2%).
•
(B) When alpha = 0.05 and power = 0.80, it is extremely rare that you will find 3
significant results (0.0125%), regardless of whether 𝐻0 is true or 𝐻1 is true.
• (C) When alpha = 0.05 and power = 0.80, 2 out of 3 statistically significant results
is the most likely outcome of all possible outcomes (0 out of 3, 1 out of 3, 2 out
of 3, or 3 out of 3), and occurs 38.4% of the time when 𝐻1 is true.
• (D) When alpha = 0.05 and power = 0.80, the probability of finding at least one
false positive (a significant result when 𝐻0 is true) in three studies is 5%.
Q9: Sometimes in a set of three studies, you’ll find a significant effect in one study, but there
is no effect in the other two related studies. Assume the two related studies were not exactly
the same in every way (e.g., you changed the manipulation, or the procedure, or some of the
questions). It could be that the two other studies did not work because of minor differences
that had some effect that you do not fully understand yet. Or it could be that the single
significant result was a Type 1 error, and 𝐻0 was true in all three studies. Which statement
below is correct, assuming a 5% Type 1 error rate and 80% power?
• (A) All else being equal, the probability of a Type 1 error in one of three studies
is 5% when there is no true effect in all three studies, and the probability of
finding exactly 1 out of 3 significant effects, assuming 80% power in all three
studies, is 80%, which is substantially more likely.
•
(B) All else being equal, the probability of a Type 1 error in one of three studies is
13.5% when there is no true effect in all three studies, and the probability of
finding exactly 1 out fo 3 significant effects, assuming 80% power in all three
studies (and thus a true effect), is 9.6%, which is slightly, but not substantially
less likely.
• (C) All else being equal, the probability of a Type 1 error in one of three studies is
85.7% when there is no true effect in all three studies, and the probability of
finding exactly 1 out of 3 significant effects, assuming 80% power in all three
studies (and thus a true effect), is 0.8%, which is substantially less likely.
• (D) It is not possible to know the probability that you will observe a Type 1 error if
you perform 3 studies.
The idea that most studies have 80% power is slightly optimistic. Examine the correct
85

<!-- p.96 -->
Chapter 3. Likelihoods
answer to the previous question across a range of power values (e.g., 50% power, and
30% power).
Q10: Several papers suggest it is a reasonable assumption that the power in the psychological
literature might be around 50%. Set the number of studies to 4, the number of successes
also to 4, and the assumed power slider to 50%, and look at the table at the bottom of the
app. How likely is it that you will observe 4 significant results in 4 studies, assuming there is
a true effect?
• (A) 6.25%
•
(B) 12.5%
• (C) 25%
• (D) 37.5%
Imagine you perform 4 studies, and 3 show a significant result. Change these numbers in
the online app. Leave the power at 50%. The output in the text tells you:
When the observed results are equally likely under 𝐻0 and 𝐻1, the likelihood ratio is 1. Bench-
marks to interpret Likelihood Ratios suggest that when 1<LR<8 there is weak evidence, when
8<LR<32 there is moderate evidence, and when LR>32, there is strong evidence.
The data are more likely under the alternative hypothesis than the null hypothesis with a
likelihood ratio of 526.32.
These calculations show that, assuming you have observed three significant results out of
four studies, and assuming each study had 50% power, you are 526 times more likely to have
observed these data when the alternative hypothesis is true, than when the null hypothesis
is true. In other words, your are 526 times more likely to find a significant effect in three
studies when you have 50% power, than to find three Type 1 errors in a set of four studies.
Q11: Maybe you don’t think 50% power is a reasonable assumption. How low can the
power be (rounded to 2 digits), for the likelihood to remain higher than 32 in favor of 𝐻1
when observing 3 out of 4 significant results?
• (A) 5% power
•
(B) 17% power
• (C) 34% power
• (D) 44% power
86

<!-- p.97 -->
3.4. Test Yourself
The main take-home message of these calculations is to understand that 1) mixed results
are supposed to happen, and 2) mixed results can contain strong evidence for a true effect,
across a wide range of plausible power values. The app also tells you how much evidence, in
a rough dichotomous way, you can expect. This is useful for our educational goal. But when
you want to evaluate results from multiple studies, the formal way to do so is by performing
a meta-analysis.
The above calculations make a very important assumption, namely that the Type 1 error
rate is controlled at 5%. If you try out many different tests in each study, and only report the
result that yielded p < 0.05, these calculations no longer hold.
Q12: Go back to the default settings of 2 out of 3 significant results, but now set the Type
1 error rate to 20%, to reflect a modest amount of p-hacking. Under these circumstances,
what is the highest likelihood in favor of 𝐻1 you can get if you explore all possible values for
the true power?
• (A) Approximately 1
•
(B) Approximately 4.63
• (C) Approximately 6.70
• (D) Approximately 62.37
As the scenario above shows, p-hacking makes studies extremely uninformative. If you
inflate the error rate, you quickly destroy the evidence in the data. You can no longer
determine whether the data are more likely when there is no effect, than when there is an
effect. Sometimes researchers complain that people who worry about p-hacking and try to
promote better Type 1 error control are missing the point, and that other things (better
measurement, better theory, etc.) are more important. I fully agree that these aspects of
scientific research are at least as important as better error control. But better measures and
theories will require decades of work. Better error control could be accomplished today,
if researchers would stop inflating their error rates by flexibly analyzing their data. And
as this assignment shows, inflated rates of false positives very quickly make it difficult to
learn what is true from the data we collect. Because of the relative ease with which this part
of scientific research can be improved, and because we can achieve this today (and not in
a decade), I think it is worth stressing the importance of error control, and publish more
realistic-looking sets of studies.
Q13: Some ‘prestigious’ journals (which, when examined in terms of scientific quality such
as reproducibility, reporting standards, and policies concerning data and material sharing,
are quite low-quality despite their prestige) only publish manuscripts with a large number
of studies, which should all be statistically significant. If we assume an average power in
psychology of 50%, only 3.125% of 5-study articles should contain exclusively significant
87

<!-- p.98 -->
Chapter 3. Likelihoods
results. If you pick up a random issue from such a prestigious journal, and see 10 articles,
each reporting 5 studies, and all manuscripts have exclusively significant results, would you
trust the reported findings more, or less, than when all these articles had reported mixed
results? Why?
Q14: Unless you manage to power all your studies at 99.99% for the rest of your career
(which would be slightly inefficient, but great if you don’t like insecurity about erroneous
statistical claims), you will observe mixed results within any given line of research. How do
you plan to deal with these mixed results?
3.4.3 Open Questions
1. What is the difference between a probability and a likelihood?
2. Why is it important to remember that a likelihood ratio is relative evidence?
3. If we compare 2 hypotheses, 𝐻0 and 𝐻1, and the likelihood ratio of 𝐻1 compared to
𝐻0 is 77, what does this mean?
4. What are benchmarks for medium and strong evidence according to Royall (1997)?
5. How can it be the case that we have observed that a likelihood ratio of 200, but both
hypotheses are incorrect?
6. If we perform multiple studies and find that only 2 out of 3 studies show a significant
result, how can this actually be strong evidence for 𝐻1?
88
