# Asking Statistical Questions > Loosening and Tightening

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 119-121. Cite as [Lakens/055_loosening_and_tightening.md p.N].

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

<!-- p.120 -->
Chapter 5. Asking Statistical Questions
5.4 Loosening and Tightening
For each of the three questions above, we can ask questions about description, prediction,
and explanation during a loosening phase when doing research, or during a tightening
phase (Fiedler, 2004). The distinction is relative. During the loosening stage, the focus is
on creating variation that provides the source for new ideas. During the tightening stage,
selection takes place with the goal to distinguish useful variants from less useful variants. In
descriptive research, an unstructured interview is more aligned with the loosening phase,
while a structured interview is more aligned with the tightening phase. In prediction, build-
ing a prediction model based on the training set is the loosening phase, while evaluation the
prediction error in the holdout dataset is the tightening phase. In explanation, exploratory
experimentation functions to generate hypotheses, while hypothesis tests function to dis-
tinguish theories that make predictions that are corroborated from those theories which
predictions are not corroborated.
It is important to realize whether your goal is to generate new ideas, or to test new ideas.
Researchers are often not explicit about the stage their research is in, which runs the risk of
trying to test hypotheses prematurely (Scheel, Tiokhin, et al., 2021). Exploratory research
is often not transparently reported in scientific articles (Ditroilo et al., 2025). Exploratory
research consists of the flexible examination of a dataset, without controlling the error rate
of statistical tests, with the goal to detect effects that are used to generate new hypotheses
(Höfler et al., 2022). Clinical trials research is more explicit about the different phases
of research, and distinguishes Phase 1, Phase 2, Phase 3, and Phase 4 trials. In a Phase 1
trial researchers evaluate the safety of a new drug or intervention in a small group of non-
randomized (often healthy) volunteers, by examining how much of a drug is safe to give,
while monitoring a range of possible side effects. A phase 2 trial is often performed with
patients as participants, and can focus in more detail on finding the definite dose. The goal
is to systematically explore a range of parameters (e.g., the intensity of a stimulus) to identify
boundary conditions (Dubin, 1969). A phase 3 trial is a large randomized controlled trial
with the goal to test the effectiveness of the new intervention in practice. Phase 3 trials
require a prespecified statistical analysis plan that strictly controls error rates. Finally, a Phase
4 trial examines long term safety and generalizability. Compared to a Phase 3 trial, there is
more loosening, as researchers explore the possibility of interactions with other drugs, or
moderating effects in certain subgroups of the population. In clinical trials, a Phase 3 trial
requires a huge amount of preparation, and is not undertaken lightly.
110

<!-- p.121 -->
5.5. Three Statistical Philosophies
Figure 5.2: Four phases of clinical research. Source.
5.5 Three Statistical Philosophies
Royall (1997) distinguishes three questions one can ask:
1. What do I believe, now that I have this observation?
2. What should I do, now that I have this observation?
3. What does this observation tell me about A versus B? (How should I interpret this
observation as evidence regarding A versus B?)
One useful metaphor for thinking about these differences is if we look at Hinduism, where
there are three ways to reach enlightenment: The Bhakti yoga, or the Path of Devotion,
the Karma yoga, or the Path of Action, the Jnana yoga, or the Path of Knowledge. The
three corresponding statistical paths are Bayesian statistics, which focuses on updating
beliefs, Neyman-Pearson statistics, which focuses on making decisions about how to act,
and likelihood approaches, which focus on quantifying the evidence or knowledge gained
from the data. Just like in Hinduism the different paths are not mutually exclusive, and the
emphasis on these three yoga’s differs between individuals, so will scientists differ in their
emphasis of their preferred approach to statistics.
The three approaches to statistical modelling (description, prediction, and explanation)
can be examined from each the three statistical philosophies (e.g., frequentist estimation,
maximum likelihood estimation, and Bayesian estimation, or Neyman-Pearson hypothesis
tests, likelihood ratio tests, and Bayes factors). Bayesian approaches start from a specified
prior belief, and use the data to update their belief. Frequentist procedures focus on method-
ological procedures that allow researchers to make inferences that control the probability
111
