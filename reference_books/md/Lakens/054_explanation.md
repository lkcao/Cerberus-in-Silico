# Asking Statistical Questions > Explanation

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 118-119. Cite as [Lakens/054_explanation.md p.N].

<!-- p.118 -->
Chapter 5. Asking Statistical Questions
An example of a descriptive question is research by Kinsey, who studied the sexual behavior
and experiences of Americans in a time that very little scientific research was available on
this topic. He used interviews that provided the statistical basis to draw conclusions about
sexuality in the United States, which, at the time, challenged conventional beliefs about
sexuality.
Descriptive research questions are answered through estimation statistics. The informa-
tional value of an estimation study is determined by the amount of observations (the more
observations, the higher the precision of the estimates) and the sampling plan (the more
representative the sample, the lower the sample selection bias, which increases the ability
to generalize from the sample to the population), and the reliability of the measure. It is also
important to create reliable and valid measures. For a free open educational resource on psy-
chological measurement, see “Introduction to Educational and Psychological Measurement
Using R”.
Descriptive research questions are sometimes seen as less exciting than explanation or predic-
tion questions (Gerring, 2012), but they are an essential building block of theory formation
(Scheel, Tiokhin, et al., 2021). Although estimation question often focus on the mean score
of a measure, accurate estimates of the variance of a measure are extremely valuable as well.
The variance of a measure is essential information in a well-informed sample size justification,
both when planning for accuracy, as when performing an a-priori power analysis.
5.2 Prediction
The goal in predictive modeling is to apply an algorithm or a statistical model to predict
future observations (Shmueli, 2010). For example, during the COVID-19 pandemic a large
number of models were created that combined variables to estimate the risk that people
would be infected with COVID, or that people who were infected would experience negative
effects on their health (Wynants et al., 2020). Ideally, the goal is to develop a prediction
model that accurately captures the regularities in its training data, and that generalizes
well to unseen data. There is a bias-variance trade off between these two goals, and
researchers need to decide how much bias should be reduced which increases the variance,
or vice-versa (Yarkoni & Westfall, 2017). The goal in prediction is to minimize prediction
error. A common method to evaluate prediction errors is cross-validation, where it is
examined whether a model developed on a training dataset generalizes to a holdout dataset.
The development of prediction models is becoming increasingly popular with the rise of
machine learning approaches.
108

<!-- p.119 -->
5.3. Explanation
5.3 Explanation
The use of statistical models concerns tests of explanatory theories. In this case, statistical
models are used to test causal assumptions, or explanations that we derive from theories.
Meehl (1990a) reminds us of the important distinction between a substantive theory, a
statistical hypothesis, and observations. Statistical inference is only involved in drawing
conclusions about the statistical hypothesis. Observations can lead to the conclusion that the
statisticalhypothesisisconfirmed(ornot), butthisconclusiondoesnotdirectlytranslateinto
corroboration for the theory. Platt (1964) refers to the systematic application of statistical
tests to accumulate knowledge as strong inference. It consists of 1) specifying alternative
hypotheses, 2) designing an experiment that can corroborate one hypothesis and falsify
another, and 3) performing the experiment. This cycle can be repeated to test a number
of hypotheses until one hypothesis that can explain the observed data remains. Platt notes
how entertaining multiple alternative hypotheses prevents researchers from becoming too
attached to a single hypothesis. When designing a new experiment, researchers should ask
themselves what Platt calls ‘The Question’: “But sir, what hypothesis does your experiment
disprove?”.
We never test a theory in isolation, but always include auxiliary hypotheses about the mea-
sures and instruments that are used in a study, the conditions realized in the experiment,
up to the ceteris paribus clause that assumes “all other things are equal”. The best experi-
mental set-up can rarely by ‘deduced’ from theory, and requires premisses that are tacitly
taken for granted. As Hempel (1966) states: “Reliance on auxiliary hypotheses, as we shall
see, is the rule rather than the exception in the testing of scientific hypotheses; and it has an
important consequence for the question whether an unfavorable test finding, i.e., one that
shows I to be false, can be held to disprove the hypothesis under investigation.” Therefore,
it is never clear if a failure to corroborate a theoretical prediction should be blamed on the
theory or the auxiliary hypotheses. To generate reliable explanatory theories, researchers
therefore have to perform lines of research in which auxiliary hypotheses are systematically
tested (Uygun Tunç & Tunç, 2022).
Figure 5.1: Distinction between a theoretical hypothesis, a statistical hypothesis, and obser-
vations. Figure based on Meehl, 1990.
109
