# Using p-values to test a hypothesis > Philosophical approaches to p-values

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 14-16. Cite as [Lakens/003_philosophical_approaches_to_p_values.md p.N].

<!-- p.14 -->
Chapter 1. Using p-values to test a hypothesis
he is likely to be biassed. Hence it has been proposed to adopt a criterion
depending on the probability of such a wide error occurring in the given
number of observations.
Depending on their desires, scientists might be tempted to interpret data as support for
their hypothesis, even when it is not. As Benjamini (2016) notes, a p-value “offers a first line
of defense against being fooled by randomness, separating signal from noise”. There are
indications that banning the use of p-values increases the ability of researchers to present
erroneous claims. Based on qualitative analyses of scientific articles published after the null
hypothesis significance ban in the journal Basic and Applied Social Psychology, Fricker
et al. (2019) conclude: “When researchers only employ descriptive statistics we found
that they are likely to overinterpret and/or overstate their results compared to a researcher
who uses hypothesis testing with the p < 0.05 threshold”. A hypothesis test, when used
correctly, controls the amount of time researchers will fool themselves when they make
ordinal claims.
1.1 Philosophical approaches to p-values
Before we look at how p-values are computed, it is important to examine how they are
supposed to help us make ordinal claims when testing hypotheses. The definition of a
p-value is the probability of observing the sample data, or more extreme data, assuming
the null hypothesis is true. But this definition does not tell us much about how we should
interpret a p-value.
The interpretation of a p-value depends on the statistical philosophy one subscribes to.
Ronald Fisher published ‘Statistical Methods for Research Workers’ in 1925 which popu-
larized the use of p-values. In a Fisherian framework a p-value is interpreted as a descriptive
continuous measure of compatibility between the observed data and the null hypothesis (or
the null model). The null hypothesis is a model of the data that is expected if there is no
effect. For example, if we assume scores from two groups of students are the same, and an
intervention in one of the two groups has no effect on the scores, the null model is that the
difference between the scores is distributed around zero with a certain standard deviation.
In a statistical test a researcher would examine if this null hypothesis can be rejected based
on the observed data, or not.
According to Fisher (1956), p-values “do not generally lead to any probability statement
abouttherealworld, but“arationalandwell-definedmeasureofreluctancetotheacceptance
ofthehypothesestheytest”(p.44). Thelowerthep-value, thegreaterthereluctancetoaccept
the null hypothesis. Spanos (1999) refers to the Fisherian approach as misspecification
testing,asusedwhentestingmodelassumptions. Inamisspecificationtest(suchasmeasures
of goodness of fit) the null hypothesis is tested against any unspecified alternative hypothesis.
4

<!-- p.15 -->
1.1. Philosophical approaches to p-values
Without a specified alternative hypothesis, the p value can only be used to describe the
probability of the observed or more extreme data under the null model.
Fisher tried to formalize his philosophy in an approach called ‘fiducial inference’, but this
has not received the same widespread adoption of other approaches, such as decision theory,
likelihoods, and Bayesian inference. Indeed, Zabell (1992) writes “The fiducial argument
stands as Fisher’s one great failure”, although others have expressed the hope that it might
be developed into a useful approach in the future (Schweder & Hjort, 2016). A Fisherian
p-value describes the incompatibility of the data with a single hypothesis, and is known
as significance testing. The main reason a significance test is limited is because researchers
only specify a null hypothesis (𝐻0), but not the alternative hypothesis (𝐻1). According to
Spanos (1999), after the model assumptions have been checked, when “testing theoretical
restrictions within a statistically adequate model, however, the Neyman–Pearson approach
becomes the procedure of choice” (p. xxiii).
Neyman and Pearson (1933) built on insights about p-values by Gosset and Fisher, and
developed an approach called statistical hypothesis testing. The main difference with the
significance testing approach developed by Fisher is that in a statistical hypothesis test both a
null hypothesis and an alternative hypothesis are specified. In a Neyman-Pearson framework,
the goal of statistical tests is to guide the behavior of researchers with respect to these two
hypotheses. Based on the results of a statistical test, and without ever knowing whether the
hypothesis is true or not, researchers choose to tentatively act as if the null hypothesis or
the alternative hypothesis is true. In psychology, researchers often use an imperfect hybrid
of the Fisherian and Neyman-Pearson frameworks, but the Neyman-Pearson approach is,
according to Dienes (2008), “the logic underlying all the statistics you see in the professional
journals of psychology”.
When a Neyman-Pearson hypothesis test is performed, the observed p-value is only used to
check if it is smaller than the chosen alpha level, but it does not matter how much smaller it
is. For example, if an alpha level of 0.01 is used, both a p = 0.006 and a p = 0.000001 will
lead researchers to decide to act as if the state of the world is best described by the alternative
hypothesis. This differs from a Fisherian approach to p-values, where the lower the p-value,
the greater the psychological reluctance of a researcher to accept the null hypothesis they
are testing. A Neyman-Pearson hypothesis test does not see the goal of an inference as
quantifying a continuous measure of compatibility or evidence. Instead, as Neyman (1957)
writes:
The content of the concept of inductive behavior is the recognition that
the purpose of every piece of serious research is to provide grounds for the
selection of one of several contemplated courses of action.
Intuitively, one might feel that decisions about how to act should not be based on the results
of a single statistical test, and this point is often raised as a criticism of the Neyman-Pearson
approach to statistical inferences. However, such criticisms rarely use the same definition
5

<!-- p.16 -->
Chapter 1. Using p-values to test a hypothesis
of an ‘act’ as Neyman used. It is true that, for example, the decision to implement a new
government policy should not be based on a single study result. However, Neyman consid-
ered making a scientific claim an ‘act’ as well, and wrote (1957, p. 10) that the concluding
phase of a study involves: “an act of will or a decision to take a particular action, perhaps to
assume a particular attitude towards the various sets of hypotheses”.
Cox (1958) writes:
[I]t might be argued that in making an inference we are ‘deciding’ to
make a statement of a certain type about the populations and that there-
fore, provided that the word decision is not interpreted too narrowly, the
study of statistical decisions embraces that of inference. The point here is
that one of the main general problems of statistical inference consists in
deciding what types of statement can usefully be made and exactly what
they mean.
Thus, in a Neyman-Pearson approach, p-values form the basis of decisions about which
claims to make. In science, such claims underlie most novel experiments in the form of
auxiliary hypotheses, or the assumptions about underlying hypotheses that are assumed
to be accurate in order for a test to work as planned (Hempel, 1966). For example, if it is
important that participants can see color in a planned experiment, we assume it is true that
the Ishihara test successfully identifies which participants are colorblind.
1.2 Creating a null model
Assume I ask two groups of 10 people how much they liked the extended director’s cut
of the Lord of the Rings (LOTR) trilogy (see Table 1.1). This means our total sample
size (N) is 20, and the sample size in each group (n) is 10. The first group consists of my
friends, and the second groups consists of friends of my wife. Our friends rate the trilogy on
a score from 1 to 10. We can calculate the average rating by my friends, which is 8.7, and the
average rating by my wife’s friends, which is 7.7. We can compare the scores in both groups
by looking at the raw data, and by plotting the data.
Table 1.1: Ratings for the Lord of the Rings extended trilogy by two groups of friends.
Friends of Daniel
Friends of Kyra
friend_1
9
9
friend_2
7
6
friend_3
8
7
6
