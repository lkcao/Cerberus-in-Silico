# Meta-analysis > Test Yourself

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 359-363. Cite as [Lakens/162_test_yourself.md p.N].

<!-- p.359 -->
11.11. Test Yourself
R.
11.11 Test Yourself
Q1: What is true about the standard deviation of the sample, and the standard deviation of
the mean (or the standard error)?
• (A) As the sample size increases, the standard deviation of the sample becomes
smaller, and the standard deviation of the mean (or standard error) becomes
smaller.
•
(B) As the sample size increases, the standard deviation of the sample becomes more
accurate, and the standard deviation of the mean (or standard error) becomes
smaller.
• (C) As the sample size increases, the standard deviation of the sample becomes more
smaller, and the standard deviation of the mean (or standard error) becomes
more accurate.
• (D) As the sample size increases, the standard deviation of the sample becomes more
accurate, and the standard deviation of the mean (or standard error) becomes
more accurate.
Q2: If we would perform a meta-analysis by just averaging all observed effect sizes, an effect
size of d = 0.7 from a small study with 20 observations would influence the meta-analytic
effect size estimate just as much as a d = 0.3 from a study with 2000 observations. How is
the meta-analytic effect size estimate computed instead?
• (A) Effect sizes estimates from small studies undergo a small study correction before
being included.
•
(B) Effect size estimates from small studies are ignored when computing a
meta-analytic effect size estimate.
• (C) Effect sizes are weighed based on the precision of their estimate, determined by
the standard error.
• (D) Effect sizes are weighed based on how close they are to the meta-analytic effect
size estimate, with studies further removed receiving less weight.
Q3: The size of the squares indicating effect sizes in a forest plot vary as a function of the:
349

<!-- p.360 -->
Chapter 11. Meta-analysis
• (A) Power of the study
•
(B) Size of the effect
• (C) Sample size
• (D) Type 1 error rate
Q4: One can compute a ‘fixed effect model’ or a ‘random effects model’ when performing a
meta-analysis on studies in the scientific literature. Which statement is true?
• (A) It is generally recommended to compute a fixed effect model, mainly because
not all studies included in a meta-analysis will be functionally similar.
•
(B) It is generally recommended to compute a random effects model, mainly
because not all studies included in a meta-analysis will be functionally similar.
• (C) It is generally recommended to compute a fixed effect model, as this reduces
the heterogeneity in the set of studies.
• (D) It is generally recommended to compute a random effects model, as this
reduces the heterogeneity in the set of studies.
Q5: When there is no heterogeneity in the effect size estimates included in a meta-analysis,
a fixed effect and random effects model will yield similar conclusions. If there is variability
in the effect size estimates, the two models can yield different results. Below, we see two
forest plots based on the same 5 simulated studies. The top plot is based on a random
effects meta-analysis, the bottom plot based on a fixed effect meta-analysis. A random effects
meta-analysis incorporates uncertainty about the variability of effect size estimates into the
final meta-analytic estimate. How does this translate into a difference between the two
plots?
350

<!-- p.361 -->
11.11. Test Yourself
Random−Effects Model
−0.2
0.1
0.4
0.7
1
Hedges' g
Study 5
Study 4
Study 3
Study 2
Study 1
0.11 [−0.19, 0.41]
0.37 [ 0.06, 0.67]
0.58 [ 0.18, 0.99]
0.04 [−0.36, 0.44]
0.43 [ 0.12, 0.74]
0.30 [ 0.12, 0.48]
Study
Estimate [95% CI]
Figure 11.8: Simulated studies under a random effects model.
Fixed−Effect Model
−0.2
0.1
0.4
0.7
1
Hedges' g
Study 5
Study 4
Study 3
Study 2
Study 1
0.11 [−0.19, 0.41]
0.37 [ 0.06, 0.67]
0.58 [ 0.18, 0.99]
0.04 [−0.36, 0.44]
0.43 [ 0.12, 0.74]
0.30 [ 0.15, 0.45]
Study
Estimate [95% CI]
Figure 11.9: Simulated studies under a fixed effect model.
• (A) There is no difference in the meta-analytic effect size estimate between the plots,
as each effect size estimate from the 5 studies is identical.
351

<!-- p.362 -->
Chapter 11. Meta-analysis
•
(B) The effect size in the random effects model is identical to the estimate from the
fixed effect model, but the confidence interval is larger.
• (C) The effect size in the random effects model is identical to the estimate from the
fixed effect model, but the confidence interval is smaller.
• (D) The effect size in the random effects model is larger than the estimate from the
fixed effect model, as it incorporates additional uncertainty about bias in the
estimate.
Q6: Which statement is true about the two measures of heterogeneity discussed above,
Cochran’s 𝑄and 𝐼2?
• (A) Cochran’s 𝑄relies on a hypothesis testing approach to detecting heterogeneity,
and with few studies, it can have low power. 𝐼2 relies on an estimation approach,
and with few studies, it can have large uncertainty.
•
(B) Cochran’s 𝑄relies on an estimation approach, and with few studies, it can
have large uncertainty. 𝐼2 relies on a hypothesis testing approach to detecting
heterogeneity, and with few studies, it can have low power.
Q7: Researchers who perform very similar studies in a research line can combine all studies
(whether they all yield statistically significant results, or not) into an internal meta-analysis,
combining the effect sizes into a meta-analytic estimate. What is a strength of this approach,
and what is a risk?
• (A) A strength is an internal meta-analysis can reduce the Type 1 error rate when
multiple studies have been performed, each with their own 5% alpha level, but a
weakness is that by selectively including studies in an internal meta-analysis,
researcher have additional flexibility to p-hack.
•
(B) A strength is an internal meta-analysis can reduce the Type 1 error rate when
multiple studies have been performed, each with their own 5% alpha level, but
a weakness is that the effect size estimate might be biased compared to the
estimates from the single studies, especially when there is heterogeneity.
• (C) A strength is an internal meta-analysis can prevent publication bias by providing
a way to report all results (including non-significant results), but a weakness is
that by selectively including studies in an internal meta-analysis, researcher have
additional flexibility to p-hack.
352

<!-- p.363 -->
11.11. Test Yourself
• (D) A strength is an internal meta-analysis can prevent publication bias by providing
a way to report all results (including non-significant results), but a weakness is
that the effect size estimate might be biased compared to the estimates from the
single studies, especially when there is heterogeneity.
Q8: What is the best way to guarantee the statistical results in a meta-analysis are computa-
tionally reproducible? Choose the best answer.
• (A) Use open source software, such as metafor for R, share the analysis data, and
share the analysis code, so that anyone can run the code on the data.
•
(B) Use commercial software, such as 'Comprehensive Meta-Analysis', that
although it does not allow you to export the data or the analysis code, allows
you to share a picture of a forest plot.
11.11.1 Open Questions
1. What is the difference between the standard deviation and the standard error, and
what happens to each as the sample size increases?
2. What is an internal meta-analysis?
3. If you analyze only a single study, a t-test and a meta-analysis differ slightly in the
results. Why?
4. What are the black squares in a forest plot, and what are the horizontal lines through
each black square?
5. Effect sizes in a meta-analysis are not simply averaged. Why not, and how are they
combined instead?
6. What is the difference between a fixed effect and random effects meta-analysis?
7. What is heterogeneity in a meta-analysis, and why is it interesting?
8. What is the problem of ‘garbage in, garbage out’?
353
