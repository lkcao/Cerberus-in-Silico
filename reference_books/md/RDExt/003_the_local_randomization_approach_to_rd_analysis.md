# The Local Randomization Approach to RD Analysis (part 1/3)

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 10-19. Cite as [RDExt/003_the_local_randomization_approach_to_rd_analysis.md p.N].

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

<!-- p.11 -->
2
LOCAL RANDOMIZATION RD APPROACH
approach; in these cases, it is natural to use the continuity-based approach for the main RD analysis,
and to use the local randomization approach as a robustness check. But in settings where the
running variable is discrete or other departures from the canonical RD framework occur, the local
randomization approach no longer imposes the strongest assumptions and can be a natural and
useful method for analysis.
Recall that we are considering an RD design where the (continuous) score is Xi, the treatment
assignment is Ti = 1(Xi ≥c), and Yi is the observed outcome with underlying potential outcomes
Yi(0) and Yi(1) under control and treatment, respectively. Throughout this section, we maintain the
assumption that the RD design is sharp and thus compliance is perfect. We relax this assumption
in Section 3, where we discuss the Fuzzy RD design.
When the RD design is based on a local randomization assumption, instead of assuming that
the unknown regression functions µ1(x) = E[Yi(1)|Xi = x] and µ0(x) = E[Yi(0)|Xi = x] are
continuous at the cutoff, the researcher assumes that there is a small window around the cutoff,
defined as W = [c −w, c + w] for a scalar w > 0, such that for all units whose scores fall in
that window their placement above or below the cutoff is assigned as it would have been assigned
in a randomized experiment—an assumption that is sometimes called as if random assignment.
Formalizing this assumption requires careful consideration of the conditions that are guaranteed to
hold in an actual experimental assignment.
There are important differences between the RD design and an actual randomized experiment.
To discuss such differences, we start by noting that any simple experiment can be recast as an
RD design where the score is a randomly generated number, and the cutoff is chosen to ensure
a certain probability of treatment. For example, consider an experiment in a student population
that randomly assigns a scholarship with probability 1/2. This experiment can be recast as an RD
design where each student is assigned a random number with uniform distribution between 0 and
100, say, and the scholarship is given to students whose number is above 50. We illustrate this
scenario in Figure 2.1(a).
The crucial feature of a randomized experiment recast as an RD design is that the running
variable, by virtue of being a randomly generated number, is unrelated to the potential outcomes.
This is the reason why, in Figure 2.1(a), µ1(x) = E[Yi(1)|Xi = x] and µ0(x) = E[Yi(0)|Xi = x] are
constant for all values of x. Since the regression functions are flat, the vertical distance between them
can be recovered by the difference between the average observed outcomes among all units in the
treatment and control groups, i.e. E[Yi|Xi ≥50] −E[Yi|Xi < 50] = E[Yi(1)|Xi ≥50] −E[Yi(0)|Xi <
50] = E[Yi(1)] −E[Yi(0)].
In contrast, in the standard continuity-based RD design there is no requirement that the po-
tential outcomes be unrelated to the running variable over its support. Figure 2.1(b) illustrates a
continuity-based RD design where the average treatment effect at the cutoff, τSRD, is the same as in
the experimental setting in Figure 2.1(a) but where the average potential outcomes are non-constant
functions of the score. This non-constant relationship between running variable and potential out-
9

<!-- p.12 -->
2
LOCAL RANDOMIZATION RD APPROACH
Average Treatment Effect
µ1(x)
µ0(x)
c
Score (x)
Outcome
(a) Randomized Experiment
µ1(x)
µ0(x)
τSRD
c
Score (x)
Outcome
(b) RD Design
Figure 2.1: Experiment vs. RD Design
comes is characteristic of most RD designs: the RD score (e.g. poverty index, vote share, or exam
grade) is often strongly related to units’ ability, resources, or performance, so that units with higher
scores are often systematically different from units whose scores are lower. For example, in an RD
design where the score is a party’s vote share in a given election and the outcome of interest is the
party’s vote share in the following election, the relationship between the score and the outcome will
likely exhibit a positive slope, as districts that strongly support a party in one election are likely
to continue to support the same party in the near future.
The crucial difference between the scenarios in Figures 2.1(a) and 2.1(b) is our knowledge of
the functional form of the regression functions. In a continuity-based approach, the RD treatment
effect in 2.1(b) can be estimated by calculating the limit of the conditional average of the observed
outcomes given the score as the score approaches the cutoff for the treatment and control groups
separately, limx↓c E[Yi|Xi = x] −limx↑c E[Yi|Xi = x]. As we discussed extensively in Foundations,
the estimation of these limits requires that the researcher approximate the regression functions, and
this approximation will typically contain an error that may directly affect estimation and inference.
This is in stark contrast to the experiment depicted in Figure 2.1(a), where estimation does not
require functional form assumptions: by construction, the regression functions are constant in the
entire region where the score is randomly assigned. This shows that RD designs are not canonical
randomized experiments but rather natural experiments (Titiunik, 2021), and thus belong to the
toolkit of observational studies methods.
A point often overlooked is that the known functional form of the regression functions in a true
experiment does not follow from the random assignment of the score per se, but rather from the lack
of relationship between the score and the potential outcomes that is assumed to be a consequence
of the randomization. If the value of the score were randomly assigned but had a direct effect on the
average outcomes, the regression functions in Figure 2.1(a) would not necessarily be flat. Such direct
10

<!-- p.13 -->
2
LOCAL RANDOMIZATION RD APPROACH
effects are common and occur in any study where the score affects the outcome directly, separately
from the treatment. For example, if 70 is the passing grade in a 100-point exam, students who receive
a score of 68 or 69 might feel discouraged because they failed to pass by a narrow margin, while
students who scored 70 or 71 would not experience this adverse psychological effect. Imagine that
we send a congratulatory certificate to all students who score 70 and above, and we are interested in
the effect of the certificate on future academic performance. If this discouragement affected future
academic achievement, we might observe a difference in outcomes between students who scored
68-69 and students who scored 70-71, even if the certificate itself had no effect. Importantly, the
spurious effect would occur even if the true grades of students who originally scored between 68
and 71 were randomly shuffled and students were notified of their “randomly selected” grade. This
kind of direct effect is the reason why many medical trials are “double blind” and do not reveal to
patients whether they are treated or control until the end of the experiment.
A local randomization approach to RD analysis must thus be based not only on the assumption
that placement above or below the cutoff is randomly assigned within a window of the cutoff, but
also on the assumption that the value of the score within this window is unrelated to the potential
outcomes—a condition that is not guaranteed by the random assignment of the score Xi (nor by the
random assignment of the treatment Ti). To formalize, let W = [c−w, c+w] for some window length
w > 0, and XW be the vector of scores for all i such that Xi ∈W, with analogous notation for the
vectors of potential outcomes under control and treatment status, YW(0) and YW(1), respectively.
The basic local randomization framework can be summarized by the two following conditions:
(LR1) The joint distribution of the scores is unconfounded and the joint distribution of the treatment
assignments is known within W.
(LR2) The potential outcomes are not affected by the score within W.
The first condition implies that, inside the window, the treatment assignment mechanism is
known and not a function of the potential outcomes, as would happen in a randomized experiment.
Importantly, in the local randomization framework, all probability and moment calculations as well
as all parameter definitions are often done conditionally on those units whose scores fall within the
window W. Define PW[·] to be the probability computed conditionally for units with Xi ∈W. With
these conventions, LR1 requires that PW[XW ≤x|YW(0), YW(1)] = PW[XW ≤x], which is not a
function of the potential outcomes inside the window. The second condition, LR2, is an exclusion
restriction ensuring that the potential outcomes are not a function of the score for those units with
score inside W, as would be expected in a true double-blind randomized experiment. To formalize,
let Yi(0, x) and Yi(1, x) denote the potential outcomes with now explicit dependence on the score
variable only through their second argument. Then, if the potential outcomes are non-random,
LR2 means that Yi(0, x′) = Yi(0, x) and Yi(1, x′) = Yi(1, x), for all x, x′ ∈W and all units such
that Xi ∈W. If the potential outcomes are random, LR2 means PW[Yi(0, x′) = Yi(0, x)] = 1 and
PW[Yi(1, x′) = Yi(1, x)] = 1 for all x, x′ ∈W.
11

<!-- p.14 -->
2
LOCAL RANDOMIZATION RD APPROACH
Under LR1 and LR2, for all units with Xi ∈W = [c −w, c + w], placement above or below
the cutoff is unrelated to the potential outcomes, and the potential outcomes are unrelated to
the running variable; therefore, the regression functions are flat inside W. This is illustrated in
Figure 2.2, where for the case of random potential outcomes µ1(x) = E[Yi(1)|Xi = x] and µ0(x) =
E[Yi(0)|Xi = x] are constant for all values of x in W, but can have non-zero slopes outside of W.
µ1(x)
µ0(x)
RD
Effect
c−w
c
c + w
Score (x)
Outcome
Figure 2.2: Local Randomization RD
The contrast between Figures 2.1(a), 2.1(b), and 2.2 illustrates the differences between an actual
randomized experiment, a continuity-based RD design, and a local randomization RD design. In the
actual experiment, the potential outcomes are unrelated to the score for all possible score values,
and the functional forms of E[Yi(1)|Xi = x] and E[Yi(0)|Xi = x] are constant—and therefore known.
In the continuity-based RD design, the potential outcomes can be related to the score everywhere;
the functions E[Yi(1)|Xi = x] and E[Yi(0)|Xi = x] are unknown but assumed to be smooth, and
estimation and inference are based on approximating them near the cutoff. Finally, in the local
randomization RD design, the potential outcomes can be related to the running variable far from
the cutoff, but there is a window around the cutoff where this relationship ceases; the functions
E[Yi(1)|Xi = x] and E[Yi(0)|Xi = x] are unknown over the entire support of the running variable,
but inside the window W they are assumed to be constant functions of x.
In many applications, assuming that the score has no effect on the potential outcomes near
the cutoff may be regarded as unrealistic or too restrictive. However, such an assumption can be
taken as an approximation, at least for the very few units with scores closest to the cutoff. As we
discuss below, a key advantage of the local randomization approach is that it enables finite sample
inference methods, which remain valid and can be used even when only a handful of observations
12

<!-- p.15 -->
2
LOCAL RANDOMIZATION RD APPROACH
very close to the cutoff are included in the analysis. Furthermore, the restriction that the score
cannot directly affect the (average) potential outcomes near the cutoff could be relaxed under
additional assumptions (Cattaneo, Titiunik, and Vazquez-Bare, 2017).
2.1
The Effect of Winning Elections on Future Vote Shares
We illustrate the local randomization methods with the study originally conducted by Cattaneo,
Frandsen, and Titiunik (2015), which uses a Sharp RD design in the United States to study the effect
of the electoral advantages of incumbent political parties in U.S. Senate elections between 1914 and
2010. In winner-takes-all elections, there is a discontinuous relationship between the incumbency
status of a political party and the vote share that the party obtains in an election: if there are only
two parties competing for a seat, the party that gets just above 50% of the vote wins the election
and becomes the incumbent, while the opponent loses. Thus, party incumbency advantages can be
studied with an RD design.
In the U.S., there are two U.S. Senate seats in each of the 50 states, for a total of 100 seats.
Each seat is up for election every six years, but the seats are staggered so that one-third of seats
are up for election every two years, and the two seats in the same state are never up for election
simultaneously. We estimate the RD effect of the Democratic party winning a Senate seat on its
vote share in the following election for that seat. In this RD design, the unit of analysis is the
U.S. state, and the score is the Democratic party’s margin of victory at election t—defined as the
difference between the vote share obtained by the Democratic party minus the vote share obtained
by its strongest opponent. The outcome of interest is the vote share of the Democratic party in the
following election for that same seat; we denote this election t+2 because the election immediately
following election t, which we denote t + 1, is for the other Senate seat in the same state.
The Democratic margin of victory can be positive or negative, and the cutoff that determines
a Democratic party victory is located at zero. The treatment indicator is equal to one when the
Democratic margin of victory at t is zero or above. Thus, the treatment group is the set of states
that elect a U.S. Senator from the Democratic party at t, and the control group is the set of states
that elect a U.S. Senator from another party (the Republican party in most cases). The index t
covers every even year between 1914 and 2010, inclusive. In all our codes, we rename the score,
outcome, and treatment variables to X, Y, and T, respectively.
The dataset also contains several predetermined covariates: the Democratic vote share obtained
(i) in the previous presidential election in that state, (ii) in the Senate election immediately prior
to election t (which we denote t −1 and is for the other seat in the state), and (iii) in the prior
Senate election for the same seat (which we denote t −2); and indicators for Democratic Party
victory at the t −1 and t −2 Senate elections, for midterm election year, and for no incumbent
candidate running at t.
Figure 2.3 presents an RD plot of the outcome Y against the score X that illustrates the
13

<!-- p.16 -->
2
LOCAL RANDOMIZATION RD APPROACH
40
60
80
100
−100
−50
0
50
100
Democratic vote share at t
Democratic vote share at t+2
Figure 2.3: RD Plot (p = 3)—U.S. Senate Data
continuity-based average treatment effect at the cutoff. The solid line is a third-order global poly-
nomial fit and the dots represent local means—see Section 3 in Foundations for details. The ob-
servations above the cutoff correspond to elections where the Democratic party won at t, while
observations below the cutoff are elections where the Democratic party lost. At the cutoff, the
average Democratic vote share is lower for states where the Democratic party loses than for states
where the Democratic party wins. Employing the continuity-based analysis discussed in Section 4
in Foundations, we use rdrobust to fit a local linear polynomial on each side of the cutoff within
a mean-squared-error (MSE) optimal bandwidth and find that this effect is large and positive:
states where the Democratic party barely wins the U.S. Senate election at t receive on average
7.4 additional percentage points in their vote share in the following election for the same seat at
t + 2—compared to states where the Democratic party barely loses at t. (We show an abbreviated
output for future comparisons with the local randomization results.)
R Snippet 2.1
> out <- rdrobust(Y, X, kernel = "triangular", p = 1, bwselect = "mserd")
> summary(out)
Method
Coef. Std. Err.
z
P>|z|
[ 95% C.I. ]
=============================================================================
Conventional
7.414
1.459
5.083
0.000
[4.555 , 10.273]
Robust
-
-
4.311
0.000
[4.094 , 10.919]
=============================================================================
14

<!-- p.17 -->
2
LOCAL RANDOMIZATION RD APPROACH
2.2
Local Randomization Estimation and Inference
The practical implementation of the local randomization approach to RD analysis requires knowl-
edge or estimation of two ingredients: (i) the window W where the local randomization assumption
is invoked; and (ii) the randomization mechanism that is needed to approximate the assignment
of units within W to treatment or control. In applications, W is often unknown and must be se-
lected by the researcher. (Hyytinen, Meril¨ainen, Saarimaa, Toivanen, and Tukiainen (2018) discuss
an interesting empirical example where W is known.) Once W has been chosen, the choice of the
randomization mechanism can be guided by the structure of the data generating process.
Given a choice of W and assignment mechanism, under a local randomization RD approach,
we can analyze the data as we would analyze a randomized experiment. If the number of observa-
tions inside W is large, researchers can use the full menu of standard methods for the analysis of
experiments, which are often based on large sample approximations for point estimators and test
statistics. These methods may or may not involve the assumption of random sampling, and may
or may not require LR2 per se (though removing LR2 will change the interpretation of the RD
parameter in general). In contrast, if the number of observations inside W is small, as is the case in
many RD applications, estimation and inference based on large sample approximations may be in-
valid; in this case, under appropriate assumptions, researchers can still employ randomization-based
inference methods that are exact in finite samples and do not require large sample approximations
for their validity. We review both types of approaches below, assuming for simplicity that W is
known. We discuss a data-driven method to choose W in Section 2.2.4.
Throughout, we assume that there are NW total units with Xi ∈W, of which NW,+ are assigned
to the treatment condition and NW,−= NW −NW,+ are assigned to the control condition.
2.2.1
Finite Sample Methods: Fisherian Inference
In many RD applications, a local randomization assumption will only be plausible in a very small
window around the cutoff, and by implication, this small window will likely contain very few
observations. In this case, it is natural to employ a Fisherian inference approach, which is valid in
any finite sample and thus leads to correct inferences even when the sample size in W is small.
The Fisherian approach sees the potential outcomes as fixed or non-stochastic. (This stands in
contrast to the approach in the continuity-based RD framework, where the potential outcomes are
random variables as a consequence of random sampling.) The hypothesis of interest is the so-called
sharp null hypothesis that the treatment has no effect for any unit:
HF
0 : Yi(0) = Yi(1) for all i such that Xi ∈W.
The combination of non-stochastic potential outcomes and the sharp null hypothesis leads to
inferences that are (type-I error) correct for any sample size because, under HF
0, the observed
15

<!-- p.18 -->
2
LOCAL RANDOMIZATION RD APPROACH
outcome of each unit is equal to the unit’s two potential outcomes, Yi = Yi(1) = Yi(0). When
the assignment mechanism is known, the full knowledge of all potential outcomes under the null
hypothesis allows us to derive the null distribution of any test statistic from the randomization
distribution of the treatment assignment alone. Since the latter distribution is known exactly in
finite samples, the Fisherian framework allows researchers to make inferences without relying on
large sample approximations.
The implementation of the local randomization approach requires specifying a particular win-
dow W and the particular way in which the treatment assignment is “randomized” within W.
Naturally, the distribution of the treatment assignment within W is unknown; in practice, it has to
be approximated by assuming a particular assignment mechanism within W. Implementation also
requires choosing a particular test statistic.
We define the assignment mechanism within W as PW[TW = t], where TW denotes the vector
of treatment assignment for all units with Xi ∈W, and t ∈TW, with TW collecting all possible
treatment assignment vectors. A common choice of assignment mechanism is to assume that NW,+
units are assigned to treatment and NW −NW,+ units are assigned to control within W, where
each treatment assignment vector has probability PW[TW = t] =
  NW
NW,+
−1 of being chosen for
t ∈TW, where TW now collects all vectors of length NW with NW,+ ones and NW,−zeros. This is
commonly known as a complete or fixed-margins randomization mechanism. Under this mechanism,
the numbers of units assigned to treatment and control are always fixed to NW,+ and NW−,
respectively. For example, if there are 5 units in W of which 3 are treated and 2 are control, under
complete randomization the number of elements in TW is
 5
3

= 10 and PW[TW = t] = 1/10.
We collect in YW the NW observed outcomes for units with Xi ∈W. We also need to choose
a test statistic, which we denote S = S(TW, YW), a function of TW and YW. Of all the possible
values of the treatment vector TW that can occur, only one will have occurred; we call this value
the observed treatment assignment, tobs
W , and we denote Sobs the observed value of the test-statistic
associated with it, i.e. Sobs = S(tobs
W , YW). Then, the finite-sample exact p-value associated with a
test of the sharp null hypothesis HF
0 is the probability that the test-statistic is larger than or equal
to the observed value:
pF = PW(S(TW, YW) ≥Sobs) =
X
tW∈TW
1(S(tW, YW) ≥Sobs) · PW(TW = tW).
Under HF
0, all potential outcomes are known and can be imputed, YW = YW(1) = YW(0), so that
S(TW, YW) can be computed for all treatment assignments. Thus, under HF
0, the only randomness
in S(TW, YW) comes from the random assignment of the treatment, which is assumed to be known.
In practice, it often occurs that the total number of different treatment vectors tW that can
occur inside the window W is too large, and enumerating them exhaustively is unfeasible. For
example, assuming a fixed-margins randomization inside W with 15 observations on each side of
the cutoff, there are
  NW
NW,+

=
 30
15

= 155, 117, 520 possible treatment assignments. When exhaustive
16

<!-- p.19 -->
2
LOCAL RANDOMIZATION RD APPROACH
enumeration is unfeasible, we can approximate pF using simulations by randomly sampling different
vectors of treatment assignment.
Fisherian confidence intervals can be obtained by specifying sharp null hypotheses about treat-
ment effects and then inverting these tests. This requires specifying a treatment effect model and
testing hypotheses about the specified parameters. A simple choice is a constant treatment effect
model, Yi(1) = Yi(0) + τ, which leads to the null hypothesis HF
τ0 : τ = τ0. (Note that HF
0 is a special
case of HF
τ0 when τ0 = 0.) Under this model, a 1 −α confidence interval for τ can be obtained by
collecting the set of all the values τ0 that fail to be rejected when we test HF
τ0 : τ = τ0 with an
α-level test.
To test HF
τ0, we build test statistics based on an adjustment to the potential outcomes that
renders them constant under this null hypothesis. Under HF
τ0, the observed outcome is Yi = Ti ·
τ0 + Yi(0) and the adjusted outcome ¨Yi ≡Yi −Tiτ0 = Yi(0) is constant. A randomization-based
test of HF
τ0 proceeds by first calculating the adjusted outcomes ¨Yi for all the units in the window,
and then computing the test statistic using the adjusted outcomes instead of the raw outcomes,
i.e. computing S(TW, ¨YW). Once the adjusted outcomes are used to calculate the test statistic for
all possible treatment assignments, a test of HF
τ0 : τ = τ0 can be implemented as a test of the sharp
null hypothesis HF
0, using S(TW, ¨YW) instead of S(TW, YW). We use pF
τ0 to refer to the p-value
associated with a randomization-based test of HF
τ0.
In practice, assuming that τ takes values in [τmin, τmax], computing these confidence intervals
requires building a grid Gτ0 =

τ 1
0 , τ 2
0 , . . . , τ G
0
	
, with τ 1
0 ≥τmin and τ G
0 ≤τmax, and collecting all
τ0 ∈Gτ0 that fail to be rejected with an α-level test of HF
τ0. Thus, the Fisherian (1 −α) × 100%
confidence intervals is
CILRF =

τ0 ∈Gτ0 : pF
τ0 > α
	
.
Although it is common to implement the approach with a difference-in-means test statistic
and a fixed-margins mechanism, the general principle of Fisherian inference works for any appro-
priate choice of test statistic and randomization mechanism. Other possible test statistics include
the Kolmogorov-Smirnov (KS) statistic and the Wilcoxon rank sum statistic. Other randomiza-
tion mechanisms include the Bernoulli assignment, where each unit is assigned independently to
treatment with the same probability—for implementation, it is common to choose either 1/2 or the
proportion of treated units in W. Complete randomization and Bernoulli randomization often lead
to similar conclusions, and they are the most commonly used.
Finally, while the main goal of Fisherian methods is inference and not point estimation, it is
possible to define parameters of interest and point estimate them. However, any point estimator
based on the Fisherian framework requires assuming a sharp treatment effect model that allows
full imputation of all potential outcomes under the null hypothesis, as we did to build confidence
intervals by test inversion. In particular, because the average treatment effect is not sharp, Fisherian
methods do not provide a general way to estimate this parameter. This is sometimes seen as a
17
