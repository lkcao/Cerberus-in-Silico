# Introduction

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 5-10. Cite as [RDExt/002_introduction.md p.N].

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

<!-- p.6 -->
1
INTRODUCTION
inference. The observed outcome Yi is therefore defined as
Yi = (1 −Ti) · Yi(0) + Ti · Yi(1) =
(
Yi(0)
if Xi < c
Yi(1)
if Xi ≥c
.
The canonical Sharp RD design assumes that the potential outcomes (Yi(1), Yi(0)), i = 1, . . . , n,
µ1(x)
µ0(x)
Cutoff
τSRD
c
Score (x)
Outcome
Figure 1.1: Canonical Sharp RD Effect
are random variables by virtue of random sampling and focuses on the average treatment effect at
the cutoff
τSRD ≡E[Yi(1) −Yi(0)|Xi = c] = µ1(c) −µ0(c),
where µ0(x) = E[Yi(0)|Xi = x] and µ1(x) = E[Yi(1)|Xi = x]. This parameter is called the Sharp RD
treatment effect, and is depicted in Figure 1.1, where we also plot the regression functions µ0(x) and
µ1(x) for values of the score Xi = x, with solid and dashed lines corresponding to their estimable
and non-estimable portions, respectively. The continuity-based framework for RD analysis assumes
that µ0(x) and µ1(x) are continuous at x = c, which gives
τSRD = lim
x↓c E[Yi|Xi = x] −lim
x↑c E[Yi|Xi = x].
(1.1)
Equation (1.1) says that, if the average potential outcomes given the score are continuous functions
of the score at c, the difference between the limits of the treated and control average observed
outcomes as the score approaches the cutoff is equal to the average treatment effect at the cutoff.
This identification result is due to Hahn, Todd, and van der Klaauw (2001), and has spurred a
large body of methodological work on identification, estimation, inference, graphical presentation,
4

<!-- p.7 -->
1
INTRODUCTION
and falsification for various RD design settings. In Foundations, we focused exclusively on the
canonical Sharp RD design, presenting a practical discussion of the methods developed by Hahn,
Todd, and van der Klaauw (2001), Lee (2008), McCrary (2008), Calonico, Cattaneo, and Titiunik
(2014b, 2015a), Calonico, Cattaneo, and Farrell (2018, 2020, 2022), Calonico, Cattaneo, Farrell,
and Titiunik (2019), and Cattaneo, Jansson, and Ma (2020), among others.
In this second monograph, we discuss several topics in RD methodology that build on and
extend the analysis of RD designs introduced in Foundations. We first present an alternative RD
conceptual framework based on local randomization ideas, introduced by Cattaneo, Frandsen, and
Titiunik (2015) and further developed by Cattaneo, Titiunik, and Vazquez-Bare (2016, 2017). This
methodological approach can be useful in RD designs with discretely-valued scores, and can also
be used more broadly as a complement to the continuity-based approach in other settings. Second,
employing both continuity-based and local randomization approaches, we extend the canonical
Sharp RD design in multiple directions: fuzzy RD designs, RD designs with discrete scores, and
multi-dimensional RD designs. Most of the methods we discuss build on Calonico, Cattaneo, and
Titiunik (2014b), Calonico, Cattaneo, Farrell, and Titiunik (2019), Keele and Titiunik (2015),
Cattaneo, Keele, Titiunik, and Vazquez-Bare (2016, 2021), Cattaneo, Titiunik, and Vazquez-Bare
(2020a), and references therein.
We start in Section 2 by introducing the local randomization framework for RD designs. In this
framework, the score values are assumed to be as-if randomly assigned in a small window around
the cutoff, so that placement above or below the cutoff and hence treatment assignment can be
interpreted to be as-if experimental. This contrasts with the continuity-based approach, where
extrapolation to the cutoff plays a predominant role. Once the local randomization assumption is
invoked, the analysis can proceed by using tools from the analysis of experiments. This alternative
approach, which we call the local randomization approach to RD analysis, often requires stronger
assumptions than the continuity-based approach discussed in Foundations, and for this reason, it
is not always applicable. Our discussion includes how to interpret the required assumptions, and
how to perform estimation, inference, and falsification.
We continue in Section 3 with a discussion of the Fuzzy RD design where, in contrast to the
Sharp RD design, compliance with the treatment assignment is imperfect: some units above the
cutoff fail to take the treatment despite being assigned to take it, and/or some units below the
cutoff take the treatment despite being assigned to the untreated condition. We define several
parameters of interest that can be recovered under noncompliance, and discuss how to employ both
continuity-based and local randomization approaches for analysis. We also discuss how to perform
falsification analysis under noncompliance.
In Section 4, we discuss RD designs where the running variable is discrete instead of continuous,
and hence multiple units share the same value of the score. For example, the Grade Point Average
(GPA) used by universities is often calculated up to one or two decimal places, and collecting data
on all students in a college campus results in a dataset where hundreds or thousands of students
5

<!-- p.8 -->
1
INTRODUCTION
have the same GPA value. In the RD design, the existence of such “mass points” in the score
variable sometimes requires using alternative methods, as the standard continuity-based methods
discussed in Foundations are no longer generally applicable without modifications. We discuss when
and why continuity-based methods may be inadequate to analyze RD designs with discrete scores,
and also describe how the local randomization approach can be a useful alternative framework for
analysis.
We devote the last section, Section 5, to generalize the assumption of a treatment assignment
rule that depends on a single score and a single cutoff. We start by discussing Multi-Cutoff RD
designs, settings where units have a single score, but different subsets of units face different cutoff
values. We then discuss RD designs with multiple running variables, which we refer to as Multi-
Score RD designs, where the treatment rule requires that two or more scores be above a cutoff
in order to receive the treatment. Our discussion includes a particular case of the Multi-Score
RD design where assignment to treatment changes discontinuously at the border that separates
two geographic areas, typically known as the Geographic RD design. Throughout this section, we
explain how to generalize the methods discussed both in Foundations and in the first sections of
this monograph to both types of designs, which we call Multi-Dimensional RD designs.
Each section illustrates the methods with a different empirical application. In Section 2, we use
the data employed by Cattaneo, Frandsen, and Titiunik (2015) to study the incumbency advantage
of political parties in elections for the U.S. Senate. In Sections 3 and 5, we use the data provided
by Londo˜no-V´elez, Rodr´ıguez, and S´anchez (2020) to study the effect of a government subsidy in
Colombia on enrollment in higher-education institutions. In Section 4, we use the data in Lindo,
Sanders, and Oreopoulos (2010), who analyze the effects of academic probation on subsequent
academic achievement. Finally, in Section 5, we use the geographic data in Keele and Titiunik
(2015), who study the effect of campaign ads on voter turnout.
As in Foundations, all the RD methods we discuss and illustrate are implemented using various
general-purpose software packages (https://rdpackages.github.io/), which are free and avail-
able for Python, R, and Stata, three leading statistical software environments in the social sciences.
Each numerical illustration we present includes an R command with its output, which we truncate
when appropriate to conserve space. The analogous Stata and Python commands are not shown in
the text but are available online. The codes that replicate all our analyses are available at https:
//github.com/rdpackages-replication/CIT_2024_CUP, which complement the replication codes
for Foundations available at https://github.com/rdpackages-replication/CIT_2020_CUP.
The local polynomial methods for continuity-based RD analysis are implemented in the package
rdrobust, which is discussed in three companion software articles: Calonico, Cattaneo, and Titiunik
(2014a), Calonico, Cattaneo, and Titiunik (2015b), and Calonico, Cattaneo, Farrell, and Titiunik
(2017); see also Cattaneo, Titiunik, and Vazquez-Bare (2019) for power calculations and related
methods. The rdrobust package has three functions specifically designed for continuity-based RD
analysis: rdbwselect for data-driven bandwidth selection methods, rdrobust for local polynomial
6

<!-- p.9 -->
1
INTRODUCTION
point estimation and inference, and rdplot for graphical RD analysis. In addition, the package
rddensity, discussed by Cattaneo, Jansson, and Ma (2018), provides manipulation tests of density
discontinuity based on local polynomial density estimation methods. The accompanying package
rdlocrand, which is discussed by Cattaneo, Titiunik, and Vazquez-Bare (2016), implements all
the local randomization RD methods that we use throughout this volume. This package has two
main functions: rdwinselect selects the local randomization window around the cutoff using pre-
treatment covariates, and rdrandinf performs finite-sample and large sample inference in the
selected window. Finally, to analyze multi-dimensional RD designs we employ the package rdmulti,
which is discussed by Cattaneo, Titiunik, and Vazquez-Bare (2016). This package has three main
functions: rdmc for multi-cutoff estimation and inference, rdmcplot for multi-cutoff RD plots, and
rdms for multi-score estimation and inference.
We also provide further references for readers who wish to go beyond the contents we cover.
For readers interested in other practical introductions to RD designs with additional references and
empirical illustrations, we recommend Cattaneo, Titiunik, and Vazquez-Bare (2017) in economics
and public policy, Cattaneo, Titiunik, and Vazquez-Bare (2020b) in political science, and Cattaneo,
Keele, and Titiunik (2023b) in biostatistics and medicine. For readers interested in the technical
results underlying our practical discussion, we offer further references at the end of each section. We
warn the reader, however, that these references are not meant to be exhaustive. A comprehensive
review of the methodological RD literature can be found in Cattaneo and Titiunik (2022).
7

<!-- p.10 -->
2
LOCAL RANDOMIZATION RD APPROACH
2
The Local Randomization Approach to RD Analysis
In Foundations, we discussed in detail the continuity-based approach to RD analysis. That approach,
which is based on assumptions of continuity (and further smoothness) of the regression functions
µ1(x) = E[Yi(1)|Xi = x] and µ0(x) = E[Yi(0)|Xi = x], is by now the standard and most commonly
used method to analyze RD designs. In this section, we discuss a different framework for RD
analysis that is based on a formalization of the idea that the RD design can be interpreted as a
randomized experiment near the cutoff c. This alternative framework can be used as a complement
and robustness check to the continuity-based analysis when the running variable is continuous
(under appropriate assumptions), and is a natural framework for analysis when the running variable
is discrete and has few mass points, a case we discuss in Section 4.
When the RD design was first introduced by Thistlethwaite and Campbell (1960), the justi-
fication for this then-novel research design was not based on approximation and extrapolation of
smooth regression functions, but rather on the idea that the abrupt change in treatment status that
occurs at the cutoff leads to a treatment assignment mechanism that, near the cutoff, resembles
the assignment that we would see in a randomized experiment. Indeed, the authors described a hy-
pothetical experiment where the treatment is randomly assigned near the cutoff as an “experiment
for which the regression-discontinuity analysis may be regarded as a substitute” (Thistlethwaite
and Campbell, 1960, p. 310).
The idea that the treatment assignment is “as good as” randomly assigned in a neighborhood
of the cutoff has been often invoked in the continuity-based framework to describe the required
identification assumptions in an intuitive way, and it has also been used to develop formal results.
However, within the continuity-based framework, the formal derivation of identification and esti-
mation results always ultimately relies on continuity and differentiability of regression functions,
and the idea of local randomization is used as a heuristic device only. In contrast, the local random-
ization approach to RD analysis formalizes the idea that the RD design behaves like a randomized
experiment near the cutoff by imposing explicit randomization-type assumptions that are stronger
than the continuity-based conditions.
In a nutshell, the local randomization approach imposes conditions so that units above and
below the cutoff whose score values lie in a small window around the cutoff are comparable to each
other and thus can be studied “as if” they had been randomly assigned to treatment or control. The
local randomization approach adopts this assumption explicitly, not as a heuristic interpretation,
and builds a set of statistical tools directly based on this specific assumption. In most cases, the
analysis proceeds conditionally on those units whose scores fall within a window near the cutoff.
We discuss how adopting an explicit randomization assumption near the cutoff allows for the use
of new methods of estimation and inference for RD analysis, highlighting the differences between
this approach and the continuity-based approach. When the running variable is continuous, the
local randomization approach typically requires stronger assumptions than the continuity-based
8
