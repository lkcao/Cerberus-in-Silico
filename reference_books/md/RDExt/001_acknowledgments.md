# Acknowledgments

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 3-5. Cite as [RDExt/001_acknowledgments.md p.N].

<!-- p.3 -->
ACKNOWLEDGMENTS
Acknowledgments
This monograph, together with its accompanying first part (Cattaneo, Idrobo, and Titiunik, 2020),
collects and expands the instructional materials we prepared for more than 50 short courses and
workshops on Regression Discontinuity (RD) methodology that we taught between 2014 and 2023.
These teaching materials were used at various institutions and programs, including the Asian De-
velopment Bank, the Philippine Institute for Development Studies, the International Food Policy
Research Institute, the ICPSR’s Summer Program in Quantitative Methods of Social Research,
the Abdul Latif Jameel Poverty Action Lab, the Inter-American Development Bank, the George-
town Center for Econometric Practice, the Universidad Cat´olica del Uruguay’s Winter School in
Methodology and Data Analysis, the Centre for Research in Economics and Management (NIPE),
the Summer Institute of the Econometric Society (SIES), the International Initiative for Impact
Evaluation (3ie), the National Bureau of Economic Research (NBER), the Bogot´a Summer School
in Economics, Amazon, Inc., the Summer School of the Italian Econometric Association (SIdE), the
Northwestern Workshop on Research Design for Causal Inference, and the Mixtape Sessions. We
also used these materials for teaching at the undergraduate and graduate level at Brigham Young
University, Cornell University, Instituto Tecnol´ogico Aut´onomo de M´exico, Pennsylvania State Uni-
versity, Pontificia Universidad Cat´olica de Chile, Princeton University, University of Michigan,
University of Washington, and Universidad Torcuato Di Tella. We thank all these institutions and
programs, as well as their many members and participants, for the interest, feedback, and support
we received over the years.
The work collected in our two-volume monograph evolved and benefited from many insight-
ful discussions with our current and former collaborators: Sebasti´an Calonico, Rajita Chandak,
Robert Erikson, Juan Carlos Escanciano, Max Farrell, Yingjie Feng, Brigham Frandsen, Sebasti´an
Galiani, Michael Jansson, Luke Keele, Marko Klaˇsnja, Xinwei Ma, Ricardo Masini, Kenichi Naga-
sawa, Brendan Nyhan, Filippo Palomba, Jasjeet Sekhon, Gonzalo Vazquez-Bare, Rae Yu, and Jos´e
Zubizarreta. Their intellectual contribution to our research program on RD designs has been invalu-
able, and certainly has made our monographs much better than they would have been otherwise.
We also thank Alberto Abadie, Joshua Angrist, Ivan Canay, Richard Crump, Scott Cunningham,
David Drukker, Jianqing Fan, Sebastian Galiani, Guido Imbens, Patrick Kline, Jason Lindo, Ju-
liana Londo˜no-V´elez, Justin McCrary, David McKenzie, Douglas Miller, Aniceto Orbeta, Zhuan
Pei, and Andres Santos for the many stimulating discussions and criticisms we received from them
over the years, which also shaped our work in important ways. The co-Editors Michael Alvarez and
Nathaniel Beck offered insightful and constructive comments on several preliminary drafts of our
manuscripts, including the suggestion of splitting the content into two stand-alone volumes. They
were also infinitely patient with us when our plan to complete this volume was massively delayed
due to the Covid-19 pandemic. Last but not least, we gratefully acknowledge the support of the
National Science Foundation through grants SES-1357561, SES-2019432, and SES-2241575.
The goal of our two-part monograph is purposely practical and hence we focus on the empirical
1

<!-- p.4 -->
ACKNOWLEDGMENTS
analysis of RD designs. We do not seek to provide a comprehensive review of the methodological
literature on RD designs, which we do in Cattaneo and Titiunik (2022), nor discuss theoretical
aspects in detail. As we did in the first volume, we mostly refrain from citing prior literature in
the main text; instead, we provide a short list of references at the end of each section to guide
readers who are interested in further methodological details and formal theoretical results. In this
second part, we employ the replication data from Cattaneo, Frandsen, and Titiunik (2015), Lindo,
Sanders, and Oreopoulos (2010), Londo˜no-V´elez, Rodr´ıguez, and S´anchez (2020), and Keele and
Titiunik (2015) for empirical illustration of the different topics. We thank these authors for making
their data and codes publicly available. We provide complete replication codes in Python, R, and
Stata for all the empirical analyses discussed throughout the monograph. The general purpose,
open-source software we use, as well as all replication codes and other supplementary materials,
can be found at:
https://rdpackages.github.io/
2

<!-- p.5 -->
1
INTRODUCTION
1
Introduction
The Regression Discontinuity (RD) design has emerged as one of the most credible research designs
in the social, behavioral, biomedical, and statistical sciences for program evaluation and causal
inference in the absence of an experimentally assigned treatment. In this manuscript, we continue
the discussion in Cattaneo, Idrobo, and Titiunik (2020), covering practical topics in the analysis and
interpretation of RD designs that were not included in our first monograph due to space constraints.
While our discussion is meant to be self-contained, we recommend that readers who are unfamiliar
with the basic features of the RD design consult our first monograph before reading this one, as
several concepts and ideas discussed previously will be assumed known in this volume. In what
follows, we refer to the first monograph as Foundations, and to this monograph as Extensions.
The RD design is defined by three fundamental ingredients: a score (also known as a running
variable, forcing variable, or index), a cutoff, and a treatment rule that assigns units to treatment
or control based on a hard-thresholding rule. All units receive a score, and the treatment is assigned
to units whose value of the score exceeds the cutoff and not assigned to units whose value of the
score is below the cutoff. This assignment rule implies that the probability of treatment assignment
changes abruptly at the known cutoff. If units are not able to perfectly determine or manipulate the
exact value of the score that they receive, the discontinuous change in the probability of treatment
assignment can be used to study the effect of the treatment on outcomes of interest, at least locally,
because units with scores barely below the cutoff can be used as comparisons or “counterfactuals”
for units with scores barely above it.
To formalize, we assume that there are n units, indexed by i = 1, 2, . . . , n, and each unit receives
a score Xi. Units with Xi ≥c are assigned to the treatment condition, and units with Xi < c are
assigned to the untreated or control condition, where c denotes the cutoff. We summarize this in the
treatment assignment rule Ti = 1(Xi ≥c), where 1(·) is the indicator function. In Foundations, we
focused exclusively on the canonical Sharp RD design where the running variable is continuous and
univariate, there is a single cutoff determining treatment assignment, compliance with treatment
assignment is perfect, and the analysis is conducted using continuity-based methods (e.g., local
polynomial approximations with robust bias correction inference). The goal of this manuscript is
to discuss practical RD analysis when these assumptions are extended.
We adopt the potential outcomes framework—see Imbens and Rubin (2015) for an introduction
to potential outcomes and causality, and Abadie and Cattaneo (2018) for a review of program eval-
uation methodology. We assume that each unit has two potential outcomes, Yi(1) and Yi(0), which
correspond, respectively, to the outcomes that would be observed under treatment and control.
Treatment effects are therefore defined in terms of comparisons between features of (the distribu-
tion of) both potential outcomes, such as their mean or quantiles. If unit i receives the treatment,
we observe the unit’s outcome under treatment, Yi(1), but Yi(0) remains unobserved, while if unit
i is untreated, we observe Yi(0) but not Yi(1). This is known as the fundamental problem of causal
3
