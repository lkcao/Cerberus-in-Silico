# Error control > Positive predictive value

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 56-59. Cite as [Lakens/021_positive_predictive_value.md p.N].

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

<!-- p.57 -->
2.2. Positive predictive value
error rate is the probability of saying there is an effect, when there is no effect. Ioannidis
calculates the positive predictive value (PPV), which is the conditional probability that if a
study turns out to show a statistically significant result, there is actually a true effect. This
probability is useful to understand, because people often selectively focus on significant
results, and because due to publication bias, in some research areas only significant results
are published.
A real-life example where it is useful to understand the concept of the positive predictive
value concerns the number of vaccinated and unvaccinated people admitted to hospital with
COVID-19 symptoms. In some places, official statistics showed that 50% of people who
were hospitalized with COVID-19 were vaccinated. If you do not understand the concept
of a positive predictive value, you might believe this reveals that you are equally likely to
end up in the hospital, whether you are vaccinated or not. This is incorrect. As Figure 2.2
nicely visualizes, the probability that a person is vaccinated is very high, and the probability
that a vaccinated person ends up in the hospital is much lower than the probability that an
unvaccinated person ends up in the hospital. However, if we select only those individuals
who end up in the hospital, we are computing a probability conditional on being in the
hospital.
Figure 2.2: Thepositivepredictivevaluecanbeusedtoexplainwhytherearemorevaccinated
people in the hospital than unvaccinated people.
It is useful to understand what the probability is that, if you have observed a significant
result in an experiment, the result is actually a true positive. In other words, in the long
run, how many true positives can we expect, among all positive results (both true positives
and false positives)? This is known as the Positive Predictive Value (PPV). We can also
calculate how many false positives we can expect, among all positive results (again, both true
positives and false positives). This is known as the False Positive Report Probability
47

<!-- p.58 -->
Chapter 2. Error control
(Wacholder et al., 2004), sometimes also referred to as the False Positive Risk (Colquhoun,
2019).
𝑃𝑃𝑉=
True Positives
(True Positives + False Positives)
𝐹𝑃𝑅𝑃=
False Positives
(True Positives + False Positives)
The PPV and FPRP combine classic Frequentist concepts of statistical power and alpha
levels with prior probabilities that 𝐻0 and 𝐻1 are true. They depend on the proportion of
studies that you run where there is an effect (𝐻1 is true), and where there is no effect (𝐻0 is
true), in addition to the statistical power, and the alpha level. After all, you can only observe
a false positive if the null hypothesis is true, and you can only observe a true positive if the
alternative hypothesis is true. Whenever you perform a study, you are either operating in a
reality where there is a true effect, or you are operating in a reality where there is no effect –
but you don’t know in which reality you are.
When you perform studies, you will be aware of all outcomes of your studies (both the
significant and the non-significant findings). In contrast, when you read the literature,
there is publication bias, and you often only have access to significant results. This is when
thinking about the PPV (and the FPRP) becomes important. If we set the alpha level to
5%, in the long run 5% of studies where 𝐻0 is true (FP + TN) will be significant. But in a
literature with only significant results, we do not have access to all of the true negatives, and
so it is possible that the proportion of false positives in the literature is much larger than
5%.
If we continue the example above, we see there are 85 positive results (80 + 5) in the 200
studies. The false positive report probability is 5/85 = 0.0588. At the same time, the alpha
level of 5% guarantees that (in the long run) 5% of the 100 studies where the null hypothesis
is true will be Type 1 errors: 5% × 100 = 5. When we do 200 studies, at most 5% × 200 =
10 could possibly be false positives (if 𝐻0 was true in all experiments). In the 200 studies
we performed (and where 𝐻0 was true in only 50% of the studies), the proportion of
false positives for all experiments is only 2.5%. Thus, for all experiments you do, the
proportion of false positives will, in the long run, never be higher than the Type I error rate
set by the researcher (e.g., 5% when 𝐻0 is true in all experiments), but it can be lower (when
𝐻0 is true in less than 100% of the experiments). You can check these calculations in the
interactive PPV calculator below.
An interactive PPV calculator is available in the online version of this book.
(Note: FDR and FPRP are different abbreviations for the same thing.)
People often say something like: “Well, we all know 1 in 20 results in the published literature
are Type 1 errors”. You should be able to understand this is not true in practice, after learning
about the positive predictive value. When in 100% of the studies you perform, the null
48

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
