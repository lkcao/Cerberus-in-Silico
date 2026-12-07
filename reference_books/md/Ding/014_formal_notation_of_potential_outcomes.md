# I Introduction > Potential Outcomes > Formal notation of potential outcomes

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 42-45. Cite as [Ding/014_formal_notation_of_potential_outcomes.md p.N].

<!-- p.42 -->
16
2 Potential Outcomes
can imagine different versions of BMI reduction: healthier diet, more physical
exercise, bariatric surgery, etc. These different versions of the intervention
can have quite different effects on the outcome. In this book, we will view the
intervention in Example 2.5 as ill-defined without further clarifications.
Another ill-defined intervention is race. Racial discrimination is an impor-
tant issue in the labor market, but it is not easy to imagine an experiment to
change the race of any experimental unit. Bertrand and Mullainathan (2004)
give an interesting experiment that partially answers the question.
Example 2.6 Recall Example 1.1. Bertrand and Mullainathan (2004) ran-
domly change the names on the resumes, and compare the callback rates of
resumes with African-American- or White-sounding names. For each resume,
the intervention is the binary indicator of a Black-sounding or White-sounding
name, and the outcome is the binary indicator of callback. I analyzed the fol-
lowing two-by-two table in Section 1.2.2:
callback
no callback
Black
157
2278
White
235
2200
From the above, we can compare the probabilities of being called back among
Black-sounding and White-sounding names:
157
2278 + 157 −
235
2200 + 235 = 6.45% −9.65% = −3.20% < 0
with p-value from the Fisher exact test being much smaller than 0.001.
In Bertrand and Mullainathan (2004)’s experiment, the treatment is the
perceived race which can be manipulated by experimenters. They design an
experiment to answer a well-defined causal question. However, critics may
raise the concern that the causal effect of the perceived race may differ from
the causal effect of the actual race.
2.2
Formal notation of potential outcomes
Consider a study with n experimental units indexed by i = 1, . . . , n. As a
starting point, we focus on a treatment with two levels: 1 for the treatment
and 0 for the control. For each unit i, the outcome of interest Y has two
versions:
Yi(1) and Yi(0),
which are potential outcomes under the hypothetical interventions 1 and 0.
Neyman (1923) first used this notation. It seems intuitive but has some hidden
assumptions. Rubin (1980) made the following clarifications on the hidden
assumptions.

<!-- p.43 -->
2.2 Formal notation of potential outcomes
17
Assumption 2.1 (no interference) Unit i’s potential outcomes do not de-
pend on other units’ treatments. This is sometimes called the no-interference
assumption.
Assumption 2.2 (consistency) There are no other versions of the treat-
ment. Equivalently, we require that the treatment levels be well-defined, or
have no ambiguity at least for the outcome of interest. This is sometimes
called the consistency assumption.1
Assumption 2.1 can be violated in infectious diseases or network exper-
iments. For instance, if some of my friends receive flu shots, my chance of
getting the flu decreases even if I do not receive the flu shot; if my friends see
an advertisement on Facebook, my chance of buying that product increases
even if I do not see the advertisement directly. It is an active research area to
study situations with interfering units in modern causal inference literature
(e.g., Hudgens and Halloran, 2008).
Assumption 2.2 can be violated for treatments with complex components.
For instance, when studying the effect of cigarette smoking on lung cancer, the
type of cigarettes may matter; when studying the effect of college education
on income, the type and major of college education may matter.
Rubin (1980) called the Assumptions 2.1 and 2.2 above together the Stable
Unit Treatment Value Assumption (SUTVA).
Assumption 2.3 (SUTVA) Both Assumptions 2.1 and 2.2 hold.
Under SUTVA, Rubin (2005) called the n×2 matrix of potential outcomes
the Science Table:
i
Yi(1)
Yi(0)
1
Y1(1)
Y1(0)
2
Y2(1)
Y2(0)
...
...
...
n
Yn(1)
Yn(0)
Due to the fundamental contributions of Neyman and Rubin to statistical
causal inference, the potential outcomes framework is sometimes referred to as
the Neyman Model, the Neyman–Rubin Model, or the Rubin Causal Model.
I prefer using “the potential outcomes framework” in this book and my other
scientific writings.
Causal effects are functions of the Science Table. Inferring individual causal
effects
τi = Yi(1) −Yi(0),
(i = 1, . . . , n)
is fundamentally challenging because we can only observe either Yi(1) or Yi(0)
1This notion of consistency is totally different from the one in Definition A.4 in Chapter
A.

<!-- p.44 -->
18
2 Potential Outcomes
for each unit i, that is, we can observe only half of the Science Table. As a
starting point, most parts of the book focus on the average causal effect (ACE):
τ
=
n−1
n
X
i=1
{Yi(1) −Yi(0)}
=
n−1
n
X
i=1
Yi(1) −n−1
n
X
i=1
Yi(0).
But we can extend our discussion to many other parameters (also called esti-
mands). Problem 2.2 gives some examples.
2.2.1
Causal effects, subgroups, and the non-existence of
Yule–Simpson Paradox
If we have two subgroups defined by a binary variable Xi, we can define the
subgroup causal effects as
τx =
Pn
i=1 I(Xi = x){Yi(1) −Yi(0)}
Pn
i=1 I(Xi = x)
,
(x = 0, 1)
where I(·) is the indicator function. A simple identity is that
τ = π1τ1 + π0τ0
where πx = Pn
i=1 I(Xi = x)/n is the proportion of units with Xi = x (x =
0, 1). Therefore, if τ1 > 0 and τ0 > 0, we must have τ > 0. The Yule–Simpson
Paradox thus cannot happen to causal effects.
2.2.2
Subtlety of the definition of the experimental unit
I now discuss a subtlety related to the definition of the experimental unit.
Simply speaking, the experimental unit can be different from the physical
unit. For example, if I did not take aspirin before and my headache did not
go away, but I take aspirin now and my headache goes away, then you might
think that we can observe my potential outcomes under both control and
treatment. Let i index myself, and let Y = 1 denote the indicator of no
headache. Then, the above heuristic suggests that Yi(0) = 0 and Yi(1) = 1, so
it seems that aspirin kills my headache. But this logic is very wrong because of
the misunderstanding of the definition of the experimental unit. At different
time points, I, the same physical person, become two distinct experimental
units, indexed by “i, before” and “i, after”. Therefore, we have four potential
outcomes
Yi,before(0) = 0,
Yi,before(1) =?,
Yi,after(0) =?,
Yi,after(1) = 1,

<!-- p.45 -->
2.3 Treatment assignment mechanism
19
with two of them observed and two of them missing. The individual causal
effects
Yi,before(1) −Yi,before(0) =? −0 and Yi,after(1) −Yi,after(0) = 1−?
are unknown. It is possible that my headache goes away even if I do not take
aspirin:
Yi,after(0) = 1,
Yi,after(1) = 1
which implies zero effect; it is also possible that my headache does not go
away if I do not take aspirin:
Yi,after(0) = 0,
Yi,after(1) = 1
which implies a positive effect of aspirin.
The wrong heuristic argument might get the right answer if the control
potential outcomes are stable at the before and after periods:
Yi,before(0) = Yi,after(0) = 0.
But this assumption is rather strong and fundamentally untestable. Rubin
(2001) offered a related discussion in the context of self-experimentation for
causal effects.
2.3
Treatment assignment mechanism
Let Zi be the binary treatment indicator for unit i, vectorized as Z =
(Z1, . . . , Zn). The observed outcome of unit i is a function of the potential
outcomes and the treatment indicator:
Yi
=
(
Yi(1),
if Zi = 1
Yi(0),
if Zi = 0
(2.1)
=
ZiYi(1) + (1 −Zi)Yi(0)
(2.2)
=
Yi(0) + Zi{Yi(1) −Yi(0)}
(2.3)
=
Yi(0) + Ziτi.
(2.4)
Equation (2.1) is the definition of the observed outcome. Equation (2.2) is
equivalent to (2.1). It is a trivial fact, but Pearl (2010b) viewed it as the fun-
damental bridge between the potential outcomes and the observed outcome.
Equations (2.3) and (2.4) highlight the fact that the individual causal effect
τi = Yi(1) −Yi(0) can be heterogeneous across units.
The experiment reveals only one of unit i’s potential outcomes with the
