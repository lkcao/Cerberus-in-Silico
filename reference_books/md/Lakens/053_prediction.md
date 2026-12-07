# Asking Statistical Questions > Prediction

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 118-118. Cite as [Lakens/053_prediction.md p.N].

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
