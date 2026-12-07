# V Instrumental variables > Application of the Instrumental Variable Method: Mendelian Randomization > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 372-373. Cite as [Ding/165_homework_problems.md p.N].

<!-- p.372 -->
34625 Application of the Instrumental Variable Method: Mendelian Randomization
25.4
Critiques of the analysis based on MR
MR is an application of the idea of IV. It relies on strong assumptions. I
provide three sets of critiques from the conceptual, biological, and technical
perspectives.
Conceptually, the treatments in most studies based on MR are not well
defined from the potential outcomes perspective. For instance, the treatments
are often defined as the cholesterol level or the BMI. They are composite
variables and can correspond to complex, non-unique definitions of the hypo-
thetical experiments. The SUTVA often does not hold for these treatments.
Recall the discussion in Chapter 2.
Biologically, the fundamental assumptions for the IV analysis may not
hold. Mendel’s second law ensures that the inheritances of different traits are
independent. However, it does not ensure that the candidate IVs are inde-
pendent of the hidden confounders between the treatment and the outcome.
It is possible that these IVs have direct effects on the confounders. It is also
possible that some unmeasured genes affect both the IVs and the confounders.
Mendel’s second law does not ensure the exclusion restriction assumption ei-
ther. It is possible that the IVs have other causal pathways to the outcome,
beyond the pathway through the treatment of interest.
Technically, the statistical assumptions for MR are quite strong. Clearly,
the linear IV model is a strong modeling assumption. The independence of
the ˆγj’s and the ˆΓj’s is also quite strong. Other issues in the data-collecting
process can further complicate the interpretation of the IV assumptions. For
instance, the treatments and outcomes are often measured with errors, and
the genome-wide associate studies are often based on the case-control design
with the samples conditional on the outcomes (see Chapter B.6.3).
VanderWeele et al. (2014) is an excellent review paper that discusses the
methodological challenges in MR.
25.5
Homework Problems
25.1
Data analysis
Analyze the bmi.bmi data in the R package mr.raps. See the package and Zhao
et al. (2020, Section 7.2) for more details.
25.2
Recommended reading
Davey Smith and Ebrahim (2003) reviewed the potentials and limitations of
MR.

<!-- p.373 -->
Part VI
Causal Mechanisms with
Post-Treatment Variables
