# Bias detection

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 365-367. Cite as [Lakens/164_bias_detection.md p.N].

<!-- p.365 -->
12
Bias detection
Diagoras, who is called the atheist, being at Samothrace, one of his friends
showed him several pictures of people who had endured very dangerous
storms; “See,” says he, “you who deny a providence, how many have been
saved by their prayers to the Gods.” “Ay,” says Diagoras, “I see those who
were saved, but where are those painted who were shipwrecked?” The
Tusculanae Disputationes, Cicero, 45 BC.
Bias can be introduced throughout the research process. It is useful to prevent this or to
detect it. Some researchers recommend a skeptical attitude towards any claim you read
in the scientific literature. For example, the philosopher of science Deborah Mayo (2018)
writes: “Confronted with the statistical news flash of the day, your first question is: Are the
results due to selective reporting, cherry picking, or any number of other similar ruses?”.
You might not make yourself very popular if this is the first question you ask a speaker at
the next scientific conference you are attending, but at the same time it would be naïve to
ignore the fact that researchers more or less intentionally introduce bias into their claims.
At the most extreme end of practices that introduce bias into scientific research is research
misconduct: Making up data or results, or changing or omitting data or results such that the
research isn’t accurately represented in the research record. For example, Andrew Wakefield
authored a fraudulent paper in 1998 that claimed a link between the measles, mumps,
and rubella (MMR) vaccine and autism. It was retracted in 2010, but only after it caused
damage to trust in vaccines among some parts of the general population. Another example
from psychology concerned a study by James Vicary on subliminal priming. He claimed to
have found that by flashing ‘EAT POPCORN’ and ‘DRINK COCA-COLA’ subliminally
during a movie screen in a cinema, the sales of popcorn and Coca-Cola had increased with
57.5 and 18.1 percent, respectively. However, it was later found that Vicary most likely
committed scientific fraud, as there was no evidence that the study was ever performed
355

<!-- p.366 -->
Chapter 12. Bias detection
(S. Rogers, 1992--1993). The website Retraction Watch maintains a database that tracks
reasons why scientific papers are retracted, including data fabrication. It is unknown how
often data fabrication occurs in practice, but as discussed in the chapter on research integrity,
we should expect that at least a small percentage of scientists have fabricated, falsified or
modified data or results at least once.
Figure 12.1: Scene in The Dropout about the company Theranos that falsely claimed to
have devices that could perform blood tests on very small amounts of blood.
In the scene, two whistleblowers confront their bosses when they are pressured
to remove datapoints that do not show the desired results.
A different category of mistakes are statistical reporting errors, which range from reporting
incorrect degrees of freedom, to reporting p = 0.056 as p < 0.05 (Nuijten et al., 2015).
Although we should do our best to prevent errors, everyone makes them, and data and code
sharing become more common, it will become easier to detect errors in the work of other
researchers. As Dorothy Bishop (2018) writes: “As open science becomes increasingly the
norm, we will find that everyone is fallible. The reputations of scientists will depend not
on whether there are flaws in their research, but on how they respond when those flaws are
noted.”
Statcheck is software that automatically extracts statistics from articles and recomputes
their p-values, as long as statistics are reported following guidelines from the American
Psychological Association (APA). It checks if the reported statistics are internally consistent:
Given the test statistics and degrees of freedom, is the reported p-value accurate? If it is, that
makes it less likely that you have made a mistake (although it does not prevent coherent
mistakes!) and if it is not, you should check if all the information in your statistical test is
accurate. Statcheck is not perfect, and it will make Type 1 errors where it flags something as
an error when it actually is not, but it is an easy to use tool to check your articles before you
submit them for publication, and early meta-scientific work suggests it can reduce statistical
reporting errors (Nuijten & Wicherts, 2023).
356

<!-- p.367 -->
12.1. Publication bias
Some inconsistencies in data are less easy to automatically detect, but can be identified
manually. For example, N. J. L. Brown & Heathers (2017) show that many papers report
means that are not possible given the sample size (known as the GRIM test). For example,
Matti Heino noticed in a blog post that three of the reported means in the table in a classic
study by Festinger and Carlsmith are mathematically impossible. With 20 observations per
condition, and a scale from -5 to 5, all means should end in a multiple of 1/20, or 0.05. The
three means ending in X.X8 or X.X2 are not consistent with the reported sample size and
scale. Of course, such inconsistencies can be due to failing to report that there was missing
data for some of the questions, but the GRIM test has also been used to uncover scientific
misconduct.
Figure 12.2: Screenshot of the table reporting the main results from Festinger and Carlsmith,
1959.
12.1 Publication bias
Publication bias is one of the biggest challenges that science faces. Publication bias is the
practice of selectively submitting and publishing scientific research, often based on whether
or not the results are ‘statistically significant’ or not. The scientific literature is dominated by
these statistically significant results. In 1959 Sterling (1959) counted how many hypothesis
tests in 4 journals in psychology yielded significant results, and found that 286 out of 294
articles examined (i.e., 97%) rejected the null hypothesis with a statistically significant result.
A replication by Bozarth and Roberts (1972) yielded an estimate of 94%.
At the same time, we know that many studies researchers perform do not yield significant
results. When scientists only have access to significant results, but not to all results, they
357
