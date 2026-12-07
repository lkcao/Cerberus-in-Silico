# V Instrumental variables > Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity > Motivating examples

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 355-356. Cite as [Ding/155_motivating_examples.md p.N].

<!-- p.355 -->
24
Application of the Instrumental Variable
Method: Fuzzy Regression Discontinuity
The regression discontinuity method introduced in Chapter 20 and the IV
method introduced in Chapters 21–23 are two important examples of natural
experiments. The study designs are not as ideal as randomized experiments
in Part II, but they have features similar to randomized experiments. That’s
why they are called natural experiments.
Compounding the regression discontinuity method with the IV method
yields the fuzzy regression discontinuity method, another important natural
experiment. I will start with examples and then provide a mathematical for-
mulation.
24.1
Motivating examples
Chapter 20 introduces the regression discontinuity method. The following
three examples are slightly different because the treatments received are not
deterministic functions of the running variables. Rather, the running vari-
ables discontinuously change the probabilities of the treatments received at
the cutoff points.
Example 24.1 In 2000, the Government of India launched the Prime Min-
ister’s Village Road Program, and by 2015, this program had funded the con-
struction of all-weather roads to nearly 200,000 villages. Based on village-level
data, Asher and Novosad (2020) use the regression discontinuity method to
estimate the effect of new feeder roads on various economic variables. The
national program guidelines prioritized larger villages according to arbitrary
thresholds based on the 2001 Population Census. The treatment variable equals
1 if the village received a new road before the year in which the outcomes
were measured. The difference between the population size of a village and the
threshold did not determine the treatment variable but affected its probability
discontinuously at the cutoff point 0.
Example 24.2 Li et al. (2015) used the data on the first-year students en-
rolled in 2004 to 2006 from two Italian universities to evaluate the causal effect
329

<!-- p.356 -->
33024 Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity
of a university grant on the dropout rate. The students were eligible for this
grant if their standardized family income was below 15,000 euros. For sim-
plicity, we use the running variable defined as 15,000 minus the standardized
family income. To receive this grant, the students must apply first. Therefore,
the eligibility and the application status jointly determined the final treatment
status. The running variable alone did not determine the treatment status al-
though it changed the treatment probability at the cutoff point 0.
Example 24.3 Amarante et al. (2016) estimated the impact of in-utero expo-
sure to a social assistance program on children’s birth outcomes. They used a
regression discontinuity induced by the Uruguayan Plan de Atenci´on Nacional
a la Emergencia Social. It was a temporary social assistance program targeted
to the poorest 10 percent of households, implemented between April 2005 and
December 2007. Households with a predicted low-income score below a prede-
termined threshold were assigned to the program. The predicted income score
did not determine whether the mother received at least one program trans-
fer during the pregnancy but it changed the probability of the final treatment
received. The birth outcomes included birth weight, weeks of gestation, etc.
The above examples are called fuzzy regression discontinuity in contrast
to the (sharp) regression discontinuity in Chapter 20. I will analyze the data
in Examples 24.1 and 24.2 in Chapter 24.3 below.
24.2
Mathematical formulation
Let Xi denote the running variable which determines
Zi = I(Xi ≥x0)
with the cutoff point x0. The treatment received Di may not equal Zi, but
pr(Di = 1 | Xi = x) has a jump at x0. Figure 24.1 compares the treatment
received probabilities of the sharp regression discontinuity and fuzzy regression
discontinuity. It shows a special case of fuzzy regression discontinuity with
pr(D = 1 | X < x0) = 0, which is coherent to Example 24.2.
Let Yi denote the outcome of interest. Viewing Zi as the treatment as-
signed, we can define potential outcomes {Di(1), Di(0), Yi(1), Yi(0)}. The
sharp regression discontinuity of Z allows for the identification of
τD(x0)
=
E{D(1) −D(0) | X = x0}
=
lim
ε→0+ E(D | Z = 1, X = x0 + ε) −lim
ε→0+ E(D | Z = 0, X = x0 −ε)
and
τY (x0)
=
E{Y (1) −Y (0) | X = x0}
=
lim
ε→0+ E(Y | Z = 1, X = x0 + ε) −lim
ε→0+ E(Y | Z = 0, X = x0 −ε)
