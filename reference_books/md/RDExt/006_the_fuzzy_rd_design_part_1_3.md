# The Fuzzy RD Design (part 1/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 36-45. Cite as [RDExt/006_the_fuzzy_rd_design_part_1_3.md p.N].

<!-- p.36 -->
3
THE FUZZY RD DESIGN
3
The Fuzzy RD Design
We now discuss how to modify the analysis and interpretation of the RD design when some units fail
to comply with the treatment condition that is assigned to them. In all RD designs, the assignment
of treatment follows the rule Ti = 1(Xi ≥c), which assigns all units whose score is below the cutoff
c to the control condition, and all units whose score is above c to the treatment condition. In the
Sharp RD design, all units assigned to the treatment condition do in fact take the treatment, and
no units assigned to the control condition take the treatment. In this case, the rule Ti = 1(Xi ≥c)
indicates not only the treatment assigned to the units, but also the treatment received by the units.
However, it is common in practice to encounter RD designs where either some of the units with
Xi ≥c fail to receive the treatment or some of the units with Xi < c receive the treatment anyway—
or both. The phenomenon of units receiving a treatment condition different from the condition that
is originally assigned to them is generally known as imperfect compliance or non-compliance. The
RD design with imperfect compliance is usually referred to as the Fuzzy RD design, to distinguish
it from the Sharp RD design where compliance is perfect. Imperfect compliance is common in
randomized experiments, and is no less common in RD designs.
The Fuzzy RD treatment assignment rule is still Ti = 1(Xi ≥c) but compliance with this
assignment is imperfect. As a consequence, although the probability of receiving treatment still
jumps abruptly at the cutoff, it no longer changes from 0 to 1 as in the Sharp RD case. (Naturally,
the probability of being assigned to treatment still jumps from 0 to 1 at c.) We use the binary
variable Di to denote whether the treatment was actually received by unit i. Our notation now
distinguishes between the treatment assigned, Ti, and the treatment received, Di. We can thus say
that the key characteristic of the Fuzzy RD design is that there are some units for which Ti̸ = Di.
We illustrate the difference between the Sharp and Fuzzy RD designs in Figure 3.1, where we
plot the conditional probability of receiving treatment given the score, P(Di = 1|Xi = x), for
different values of the running variable Xi. As shown in Figure 3.1(a), in a Sharp RD design the
probability of receiving treatment changes exactly from zero to one at the cutoff. In contrast, in a
Fuzzy RD design, the change in the probability of being treated at the cutoff is always less than
one. Figure 3.1(b) illustrates a Fuzzy RD design with so-called two-sided non-compliance: near
the cutoff, some control units receive the treatment, and some treated units fail to receive the
treatment.
The treatment received Di, also known as the treatment take-up, has two potential values:
Di(1) is the treatment received by i when this unit is assigned to the treatment condition (i.e,
when Xi ≥c and Ti = 1) and Di(0) is the treatment received when this unit is assigned to the
control condition (i.e, when Xi < c and Ti = 0), with Di(1), Di(0) ∈{0, 1}. For example, if unit
i receives the treatment when assigned to the control condition, we write Di(0) = 1, and if this
unit complies with the control assignment, we write Di(0) = 0. The observed treatment taken is
Di = Ti · Di(1) + (1 −Ti) · Di(0) and the fundamental problem of causal inference now extends to
34

<!-- p.37 -->
3
THE FUZZY RD DESIGN
Assigned to Treatment
Assigned to Control
Cutoff
0
1
c
Score (x)
Probability of Receiving Treatment, P(D=1|X=x)
(a) Sharp RD
Assigned to Treatment
Assigned to Control
Cutoff
0
1
c
Score (x)
Probability of Receiving Treatment, P(D=1|X=x)
(b) Fuzzy RD
Figure 3.1: Conditional Probability of Receiving Treatment in Sharp vs. Fuzzy RD Designs
the treatment received in addition to the outcome: for every unit, we observe either Di(1) or Di(0),
but never both. The quantities Di(1) and Di(0) are thus the potential decisions to comply with the
treatment assignment; for brevity, we refer to them as potential treatments.
Given the possibility of noncompliance, we generalize the notation for the potential outcomes
to Yi(Ti, Di(Ti)), which now includes both the treatment assigned (Ti) and the treatment received
(Di) as arguments. Because Ti and Di are both binary, we now have four potential outcomes instead
of two. The potential outcome when unit i is assigned to treatment is Yi(1, Di(1)) = Di(1)Yi(1, 1)+
(1 −Di(1))Yi(1, 0), which results in Yi(1, 1) or Yi(1, 0) depending on whether Di(1) is equal to 1 or
0. Similarly, the potential outcome when i is assigned to control is Yi(0, Di(0)) = Di(0)Yi(0, 1) +
(1 −Di(0))Yi(0, 0). The observed outcome is now Yi = TiYi(1, Di(1)) + (1 −Ti)Yi(0, Di(0)).
In the Fuzzy RD design, researchers are usually interested in the effects of both assigning the
treatment and receiving the treatment on the outcome of interest. Since it is always the case that
all units below the cutoff are assigned to control and all units above it are assigned to treatment,
the analysis of the effect of assigning the treatment follows standard Sharp RD design methods.
In contrast, studying the effect of receiving the treatment requires modifications and different
assumptions. We devote this section to discussing both types of effects, organizing our discussion
around the same topics previously discussed in Foundations and in the last section: estimation
of effects, inference, falsification, graphical illustration, and interpretation. As in the Sharp RD
case, the analysis of Fuzzy RD designs can be based on a continuity-based approach or a local
randomization approach, depending on the assumptions invoked. After introducing our empirical
example, we discuss and illustrate both approaches together in Section 3.2.
35

<!-- p.38 -->
3
THE FUZZY RD DESIGN
3.1
The Effect of Financial Aid on Post-Secondary Education Attainment
We illustrate with the study by Londo˜no-V´elez, Rodr´ıguez, and S´anchez (2020) of the effects of
a governmental subsidy for post-secondary education in Colombia. The program, Ser Pilo Paga
(SPP), funds the full tuition of a four-year or five-year undergraduate program in any government-
certified higher education institution (HEI) with high-quality status. Program eligibility depends
on both merit and economic need: in order to qualify for the program, students must obtain a high
grade in Colombia’s national standardized high school exit exam, SABER 11, and they must also
come from economically disadvantaged families, measured by a survey-based wealth index known
as SISBEN. In both cases, eligibility follows a deterministic rule with fixed cutoffs: students must
obtain a SABER 11 score in the top 9 percent of scores, and they must come from a household
with SISBEN index below a region-specific threshold.
The analysis includes only students who took the SABER 11 test in the fall of 2014; this is the
first cohort of beneficiaries of the SPP program. Because program eligibility is based on whether
observed scores exceed fixed cutoffs, the SPP program is a clear example of an RD design. However,
it differs from the setup discussed in Foundations and in the prior section in this Element in two
ways. First, because some eligible students did not receive the SPP subsidy, there is imperfect
compliance with the treatment assignment, making this a Fuzzy RD design. Second, program
eligibility is determined by two scores as opposed to one, which makes this a multi-dimensional RD
design in general.
For the purposes of this section, we transform this two-dimensional RD design into a one-
dimensional RD design by considering only the subset of students whose SABER 11 score is above
the merit cutoff. For this subsample, program eligibility obeys a one-dimensional Fuzzy RD design
where the score is the SISBEN wealth index. (We re-analyze this application using the full sample
and considering both scores simultaneously in Section 5, where we discuss multi-dimensional RD
designs.) In this one-dimensional Fuzzy RD design, the unit of analysis is a student, the running
variable is the student’s SISBEN wealth index, the treatment is receipt of the SPP subsidy, and
the cutoff varies according to the student’s area of residence (40.75 in rural areas, 57.21 in the
fourteen main metropolitan areas, and 56.32 in other urban areas). The SISBEN wealth index is
continuous and ranges between 0 (poorest) and 100 (richest); it is constructed based on a household
survey that measures housing quality, ownership of durable goods, pubic utility services, and other
indicators of wealth. The main outcome of interest is enrollment in a high-quality HEI.
In our replication dataset there are 23,132 total observations, corresponding to students whose
SABER 11 score was above the cutoff and whose household received welfare benefits. The running
variable X1 is the difference between the student’s SISBEN wealth index and her corresponding
cutoff, ranging from −43.84 to 56.23 in the sample; the cutoff is thus normalized to zero. The
treatment assignment (Ti) is an indicator equal to one when the running variable is below zero,
which indicates that the student is eligible to receive the SPP subsidy. The treatment received (Di)
is an indicator equal to one if the student actually received the subsidy, regardless of their SISBEN
36

<!-- p.39 -->
3
THE FUZZY RD DESIGN
score value. Approximately 66.7% of the students in this sample are eligible to receive the SPP
program, but only 40% actually receive it. As we will see, the 40% of students who do receive the
program does not include any students with SISBEN score below the eligibility cutoff, which makes
this an example of a Fuzzy RD design with one-sided non-compliance.
The main outcome of interest is an indicator equal to one if the student enrolled in a HEI
immediately after receiving the subsidy (Yi). We also use six predetermined covariates for the
falsification analysis: an indicator equal to one if the student identifies as female (icfes female),
the student’s age (icfes age), an indicator equal to one if the student identifies as an ethnic
minority (icfes urm), the residential stratum of the student’s household (icfes stratum), an
indicator equal to one if the student attends a private high school (icfes privatehs), and the
student’s family size (icfes famsize).
3.2
Estimation and Inference Methods
The presence of non-compliance complicates the study of RD treatment effects. As it occurs in
randomized experiments, complications arise because some units may strategically decide to take
or refuse the treatment based on their expected gains from receiving the treatment. This introduces
confounding between potential outcomes and compliance decisions that, in the absence of additional
assumptions, prevents us from learning causal treatment effects for all units. Thus, in settings with
non-compliance, it is common to shift the focus to different parameters that can still be recovered
under reasonable assumptions and, despite being less general than the average treatment effect, are
still of potential interest.
In order to define such parameters, we start by applying the Sharp RD estimation strategy to
the observed outcome in a Fuzzy RD design, and considering what kind of effect is recovered in
this case. As we discussed in Foundations, a continuity-based analysis of a Sharp RD proceeds by
separately (and locally) estimating the average observed outcome given the score, E[Yi|Xi = x], for
observations above and below the cutoff, and then taking the limit of those averages as x approaches
the cutoff c. When we apply this same strategy in the Fuzzy RD context, we estimate the following
parameter,
τY ≡lim
x↓c E[Yi|Xi = x] −lim
x↑c E[Yi|Xi = x]
= lim
x↓c E[Yi(1, Di(1))|Xi = x] −lim
x↑c E[Yi(0, Di(0))|Xi = x],
where the equality follows from the more general definition of the observed outcome given above
and thus requires no special assumptions.
Analogously, applying the Sharp RD estimation strategy in the local randomization framework
37

<!-- p.40 -->
3
THE FUZZY RD DESIGN
yields
θY ≡
1
NW
X
i:Xi∈W
EW
h
TiYi
PW[Ti = 1]
i
−
1
NW
X
i:Xi∈W
EW
h
(1 −Ti)Yi
1 −PW[Ti = 1]
i
=
1
NW
X
i:Xi∈W
EW
hTiYi(1, Di(1))
PW[Ti = 1]
i
−
1
NW
X
i:Xi∈W
EW
h(1 −Ti)Yi(0, Di(0))
1 −PW[Ti = 1]
i
.
In words, τY and θY are the parameters that are estimated in a Fuzzy RD design when we compare
the average outcome of observations just below the cutoff to the average outcome of observations
just above the cutoff using, respectively, a continuity-based approach that takes the limit to the
cutoff or a local randomization approach that compares observations in the small window W.
A natural approach to the analysis of a Fuzzy RD design is to investigate different assumptions
under which these quantities yield parameters that are of interest to the researcher. There are two
main strategies. One is to focus on assumptions that allow us to interpret τY and θY as the effect
of assigning the treatment on the outcome. The other is to focus on assumptions that allow us to
learn about the effect of receiving the treatment on the outcome, at least for some subpopulation
of units. Whether one or the other strategy is preferable depends on the specific application and
goals of the researcher.
3.2.1
Intention-to-treat Effects
We start by considering the first strategy, where the focus is on learning about the effects of the
treatment assignment, not the treatment received. Following the experimental literature, we call
the effects of assigning the treatment on any outcome of interest intention-to-treat (ITT) effects.
To obtain ITT parameters in the continuity-based framework, we generalize the conditions
discussed in Foundations, and assume that the regression functions E[Yi(1, Di(1))|Xi = x] and
E[Yi(0, Di(0))|Xi = x] are smooth near the cutoff c. In other words, seeing Ti as the intervention
of interest, we ask that the regression functions for both values of this variable be continuous in
the score at the cutoff. This assumption implicitly restricts how compliance decisions change at the
cutoff: for example, if Di(1), seen as a function of the score x, changes discontinuously at x = c
for some units and that leads to discontinuity of E[Yi(1, Di(1))|Xi = x] at c, the assumption would
not hold. Under continuity, we have
τY = τITT,
τITT ≡E[Yi(1, Di(1)) −Yi(0, Di(0))|Xi = c],
and the estimated jump in the average observed outcome at the cutoff recovers the average effect
of Ti on Yi at c, which we denote τITT.
In the local randomization framework, adapting the assumptions discussed in Section 2, we
continue to require that the treatment assignment mechanism be known and unconfounded in W,
38

<!-- p.41 -->
3
THE FUZZY RD DESIGN
but now we also require that the augmented potential outcomes Yi(1, Di(1)) and Yi(0, Di(0)) not
be functions of Xi inside W. Under these assumptions, we have
θY = θITT,
θITT ≡
1
NW
X
i:Xi∈W
EW[Yi(1, Di(1)) −Yi(0, Di(0))],
and thus the estimated difference in the average observed outcomes inside the window recovers the
average ITT effect of Ti on Yi in W, which we call θITT.
The perfect compliance Sharp RD setting can now be understood as a particular case of the fuzzy
RD design where P[Di(0) = 0|Xi = x] = 1 for x < c (no units with score below the cutoff receive
the treatment) and P[Di(1) = 1|Xi = x] = 1 for x ≥c (all units with score above the cutoff receive
the treatment), the treatment assignment rule reduces to the sharp rule, Di = Ti = 1(Xi ≥c), the
four potential outcomes reduce to Yi(1, 1) = Yi(1) and Yi(0, 0) = Yi(0), and the ITT parameters
become τITT = E[Yi(1)−Yi(0)|Xi = c] and θITT = EW[Yi(1)−Yi(0)|Xi ∈W]. Thus, when compliance
is perfect, the ITT effects of the treatment assignment on the outcome reduce to the Sharp RD
effects of the treatment received.
In addition to investigating the effects on the outcome, an ITT analysis of a Fuzzy RD design
should include a study of how the RD assignment rule affects the probability of receiving the
treatment. The effect of the treatment assignment on the treatment received reveals information
about compliance and the effectiveness of the RD rule in inducing individuals to take the treatment.
We define parameters analogous to τY and θY, but this time treating Di as the outcome. Applying
a Sharp RD estimation strategy that compares observations just above and below the cutoff, we
define
τD ≡lim
x↓c E[Di|Xi = x] −lim
x↑c E[Di|Xi = x]
and
θD ≡
1
NW
X
i:Xi∈W
EW
h
TiDi
PW[Ti = 1]
i
−
1
NW
X
i:Xi∈W
EW
h
(1 −Ti)Di
1 −PW[Ti = 1]
i
,
for the continuity-based and local randomization frameworks, respectively. Since Di is binary, τD
and θD capture the difference in the probability of receiving the treatment between units assigned
to treatment and units assigned to control, at the cutoff or in the window.
In order to interpret these parameters as the causal effect of Ti on Di, we must extend the
above assumptions. In the continuity-based case, we assume continuity at c of E[Di(1)|Xi = x]
and E[Di(0)|Xi = x], seen as functions of x. In the local randomization case, we require that the
potential treatments, Di(1) and Di(0), satisfy the local randomization assumptions in W. Under
these assumptions, we have
τD = τFS,
τFS ≡E[Di(1) −Di(0)|Xi = c]
39

<!-- p.42 -->
3
THE FUZZY RD DESIGN
and
θD = θFS,
θFS ≡
1
NW
X
i:Xi∈W
EW[Di(1) −Di(0)].
The parameters τFS and θFS thus capture the effect of assigning the treatment on receiving the
treatment for units with scores near or at the cutoff. Following the instrumental variables (IV)
literature, we call them first-stage effects.
In sum, to study ITT effects in a Fuzzy RD design we must augment the continuity and local ran-
domization assumptions appropriately to cover the regression functions of the augmented potential
outcomes Yi(t, d), and the additional potential treatments Di(t). In the continuity-based framework,
we require continuity of the regression functions of the potential outcomes, E[Yi(1, Di(1))|Xi = x]
and E[Yi(0, Di(0))|Xi = x], and the potential treatments, E[Di(1)|Xi = x] and E[Di(0)|Xi = x].
In the local randomization framework, the exclusion restriction requires that both the potential
outcomes and the potential treatments be unaffected by the score within W. Informally, these ex-
tended continuity and local randomization assumptions require that near the cutoff, the outcomes
of units with scores below the cutoff be similar to the outcomes that the units with scores above the
cutoff would have had if they had been assigned to the control condition instead of the treatment.
As in any Sharp RD design, if any important variable other than the treatment assignment changes
abruptly at the cutoff, these assumptions will fail to hold.
Once we generalize the continuity and local randomization conditions to accommodate non-
compliance, estimation, inference, and validation for the ITT parameters θITT, θFS, τITT, and τFS
proceed by applying the methods of analysis for Sharp RD designs. More precisely, local random-
ization and continuity-based Sharp RD methods are deployed where Xi remains the RD score,
Ti = 1(Xi ≥c) is seen as the “treatment” of interest, and now both Yi and Di are viewed as out-
comes for the analysis. In the continuity-based framework, the ITT parameters can be estimated
with the difference in the intercepts of local polynomials of the observed outcome on the score, fit
separately for observations above and below the cutoff,
ˆτITT = lim
x↓c
bE[Yi|Xi = x] −lim
x↑c
bE[Yi|Xi = x]
and
ˆτFS = lim
x↓c
bE[Di|Xi = x] −lim
x↑c
bE[Di|Xi = x],
with bandwidth selection and inference methods as discussed in Sections 4.2 and 4.3 in Foundations.
In the local randomization framework, θITT and θFS can be estimated by calculating sample
difference-in-means between units above and below the cutoff for units with scores in W:
bθITT = ¯YW,+ −¯YW,−
and
bθFS = ¯DW,+ −¯DW,−,
40

<!-- p.43 -->
3
THE FUZZY RD DESIGN
where
¯YW,+ =
1
NW,+
X
i:Xi∈W
ωiTiYi,
¯YW,−=
1
NW,−
X
i:Xi∈W
ωi(1 −Ti)Yi
and
¯DW,+ =
1
NW,+
X
i:Xi∈W
ωiTiDi,
¯DW,−=
1
NW,−
X
i:Xi∈W
ωi(1 −Ti)Di,
with the weights appropriately selected as discussed in Section 2.2.2, and after the window W has
been selected, preferably based on pre-treatment covariates as discussed in Section 2.2.4. Inference
can similarly proceed based on the methods we discussed in Section 2, using either Fisherian
or super-population methods, depending on whether the potential outcomes are seen as fixed or
stochastic.
Under the appropriate assumptions, θITT and τITT capture the average overall effect of assigning
the treatment on the outcome, not of receiving the treatment. In some applications, this effect
will be of primary interest. For example, when households with income below a cutoff are eligible
to receive a cash transfer, households whose income would have been above but near the cutoff
might decrease their labor supply so that they become eligible for the program. In such a case, the
effects of program eligibility on outcomes of interest are essential to characterizing the impact of
the program in the population.
3.2.2
Treatment Effects for Subpopulations
In some Fuzzy RD applications, researchers are interested in learning about the effect of receiving
the treatment itself rather than the effect of the assignment. In these cases, it is common to consider
other parameters which, under different assumptions, can provide information about the treatment
received, at least for a subpopulation of units.
When interest is on the effect of the treatment received, it is common to focus on the parameters
τFRD ≡τY
τD
and
θFRD ≡θY
θD
for the continuity-based and local randomization frameworks, respectively. We call these parameters
the Fuzzy RD parameters, and discuss conditions under which they can be interpreted as the average
effect of the treatment for some subpopulations.
Under the augmented continuity and local randomization assumptions discussed above for the
ITT effects, these Fuzzy parameters will be equal to the ratio of the effects of the treatment assign-
ment on the outcome and the treatment received, τFRD = τITT
τFS and θFRD = θITT
θFS . This interpretation of
the Fuzzy RD parameters as the ratio of two ITT effects is analogous to results in the IV literature.
However, our upcoming discussion does not assume that these conditions hold.
Putting aside conditions to recover ITT effects, we now explore assumptions under which the
41

<!-- p.44 -->
3
THE FUZZY RD DESIGN
Fuzzy RD parameters θFRD and τFRD can be directly interpreted as treatment effects. The first
assumption we discuss is analogous to the exclusion restriction in IV settings: the treatment assign-
ment must affect the potential outcomes and potential treatments only via the treatment received,
but not directly. In other words, given a particular value of the treatment received, Di = d, the
potential outcomes (or their distributions) should not be affected by the value of Ti, at least not
near the cutoff.
This exclusion restriction is already imposed in the local randomization framework when we
assume that the potential outcomes and potential treatments cannot be a function of the score
within W. Since the assignment Ti = 1(Xi ≤c) is a function of Xi, assuming that Yi(Ti, 1) and
Yi(Ti, 0) (or their distributions) are not functions of Xi within W implies assuming that, given a
value of the treatment received, Di = d, the potential outcomes (or their distributions) do not
depend on Ti. In contrast, in the continuity-based framework, it is still possible for Xi to affect
the potential outcomes directly because all parameters are defined at the same point Xi = c,
which makes any direct effects of Xi irrelevant. In this case, the exclusion restriction requires, at a
minimum, that conditional on Di = d, there is no discontinuity in the regression functions at the
cutoff—that is, that E[Yi(Ti, 0)|Xi = x] and E[Yi(Ti, 1)|Xi = x] are continuous in x at c, ensuring
that the effect of the treatment assignment at the cutoff is entirely driven by the treatment received.
Assuming that the treatment assignment has no effect on the outcome except via the treatment
received is not sufficient to recover the effects of the treatment in the Fuzzy RD design. The reason
is that the decision to comply or not with the treatment assignment is still unrestricted and does
not allow us to decompose τY and θY in a way that leads to treatment effects of interest, which is the
typical strategy to obtain treatment effects in IV settings. We thus need an additional assumption.
One possibility is to assume that the potential outcomes are unrelated to or independent of the
potential treatments for values of the score in W or near the cutoff. In this case, the Fuzzy RD
parameters τFRD and θFRD simplify to τSRD and θSRD, respectively, thus capturing the same effects as
in the Sharp RD setup. This assumption is rarely invoked because it requires that an individual’s
decision to comply or not with the treatment assignment be unrelated to the anticipated gains from
taking the treatment, which is implausible in most applications.
An alternative assumption restricts the type of non-compliance that may occur in a more flexible
way, allowing for strategic compliance decisions based on anticipated treatment gains. To explain
this assumption, we informally define four different groups of units according to their compliance
decisions. Compliers are those units whose treatment received coincides with their treatment as-
signed; Never-takers are those who always refuse the treatment regardless of their assignment;
Always-takers are those who always take the treatment regardless of their assignment; and De-
fiers are those who receive the opposite treatment to the one they are assigned. These definitions
are formalized differently depending on whether the local randomization or the continuity-based
framework is used and usually applies to units with scores near the cutoff.
Under the assumption that there are no defiers inside W or at (or near) c, known as monotonic-
42

<!-- p.45 -->
3
THE FUZZY RD DESIGN
ity, θFRD and τFRD recover the effect of the treatment received for the subpopulation of units that com-
ply with the treatment assignment. We let Bi be a binary variable that denotes compliance status,
with Bi = 1 if unit i is a complier and Bi = 0 otherwise. Adding monotonicity, it can be shown that
τFRD = E[Yi(1, 1) −Yi(0, 0)|Xi = c, Bi = 1] and θFRD =
1
NW
P
i:Bi=1,Xi∈W EW[Yi(1, 1) −Yi(0, 0)|Bi =
1]. In other words, under the additional assumption of monotonicity, the Fuzzy RD parameters
recover the average effect of the treatment at the cutoff for compliers. Following the IV literature,
these effects are sometimes called Local Average Treatment Effects (LATE) or Complier Average
Treatment Effects (CATE).
In the local randomization framework, the formal definitions of complier strata and monotonicity
are analogous to those in the IV literature, restricted to units whose scores are in W. In contrast,
in the continuity-based framework, the formalization of monotonicity and related conditions is less
straightforward, and several alternatives have been proposed. The technical details are beyond the
scope of our practical guide, but we offer references at the end of this section for the interested
reader. The general conclusion is that by adding a monotonicity assumption to the continuity
conditions, the Fuzzy RD parameters can be interpreted as the average treatment effect at the
cutoff for the compliers.
Naturally, estimation and inference for the Fuzzy RD parameters θFRD and τFRD proceed in the
same manner regardless of what particular assumptions are invoked to interpret them. Estimation
proceeds by simply using local polynomials or difference-in-means to estimate the numerator and
denominator, and taking their ratio, which entails taking the ratio of the estimators defined above,
bτFRD = bτY
bτD
= limx↓c bE[Yi|Xi = x] −limx↑c bE[Yi|Xi = x]
limx↓c bE[Di|Xi = x] −limx↑c bE[Di|Xi = x]
and
bθFRD =
bθY
bθD
=
¯YW,+ −¯YW,−
¯DW,+ −¯DW,−
.
Inference methods are analogous to those used in the Sharp RD design, with some modifications.
In the local randomization approach, inferences in the super-population framework rely on standard
IV large sample approximations (based on the Delta method) to the sampling distribution of the
ratio of the two effects, applied to observations with scores inside W. In the Fisherian framework,
inferences are implemented as before by permuting the vector of treatment assignments Ti according
to the assumed distribution. Under the sharp null hypothesis of no treatment effect for any unit,
no modifications are needed; under the null hypothesis that the effect is the same γ for every unit,
implementation relies on testing the sharp null on the adjusted observed outcomes Yi −Diγ. In all
cases, the implementation permutes the treatment assignment, not the treatment received.
In the continuity-based framework, inferences can be based on robust local polynomial methods.
As discussed in Foundations for the Sharp RD case, these methods use polynomials to approximate
the unknown regression functions in a neighborhood or bandwidth around the cutoff, and in general
43
