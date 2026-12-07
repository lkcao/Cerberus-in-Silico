# VI Causal Mechanisms with Post-Treatment Variables

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 373-375. Cite as [Ding/166_vi_causal_mechanisms_with_post_treatment_variabl.md p.N].

<!-- p.373 -->
Part VI
Causal Mechanisms with
Post-Treatment Variables

<!-- p.374 -->

<!-- p.375 -->
26
Principal Stratification
Parts II–V of this book focus on the causal effects of a treatment on an out-
come, possibly adjusting for some observed pretreatment covariates. Many
applications also have some post-treatment variable M which happens after
the treatment and is related to the outcome. An important question is how
to use the post-treatment variable M appropriately. I will start with several
motivating examples and then introduce Frangakis and Rubin (2002)’s formu-
lation of this problem based on potential outcomes.
26.1
Motivating Examples
Example 26.1 (noncompliance) In randomized experiments with noncom-
pliance, we can use M to represent the treatment received, which is affected
by the treatment assignment Z and affects the outcome Y . In this example,
M has the same meaning as D in Chapter 21.
Example 26.2 (truncation by death) In randomized experiments to pa-
tients with severe diseases, some patients may die before the measurement of
the outcome Y , e.g., the quality of life. The post-treatment variable M in this
example is the binary indicator of the survival status.
Example 26.3 (unemployment) In job training programs, units are ran-
domly assigned to treatment and control groups, and report their employment
status M and wage Y . Then the post-treatment variable is the binary indicator
of the employment status M.
Example 26.4 (surrogate endpoint) In clinical trials, the outcomes of in-
terest (e.g., 30 years of survival) require a long and costly follow-up. Practi-
tioners instead collect data on some other variables early in the follow-up that
are easy to measure. These variables are called the “surrogate endpoints.” A
concrete example is from clinical trials on HIV patients, where the candidate
surrogate endpoint M is the CD4 cell count (recall that CD4 cells are white
blood cells that fight infection).
Examples 26.1–26.4 above have the similarity that a variable M occurs
349
