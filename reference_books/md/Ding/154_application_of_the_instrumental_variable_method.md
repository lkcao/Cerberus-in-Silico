# V Instrumental variables > Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 355-355. Cite as [Ding/154_application_of_the_instrumental_variable_method.md p.N].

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
