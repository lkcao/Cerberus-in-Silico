# Asking Statistical Questions > Three Statistical Philosophies

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 121-123. Cite as [Lakens/056_three_statistical_philosophies.md p.N].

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

<!-- p.122 -->
Chapter 5. Asking Statistical Questions
of error in the long run. Likelihood approaches focus on quantifying the evidential value
in the observed data. When used knowledgeably, these approaches often yield very similar
inferences (Dongen et al., 2019; Lakens et al., 2020; Tendeiro & Kiers, 2019). Jeffreys
(1939), who developed a Bayesian hypothesis test, noted the following when comparing his
Bayesian hypothesis test against frequentist methods proposed by Fisher:
I have in fact been struck repeatedly in my own work, after being led
on general principles to a solution of a problem, to find that Fisher had
already grasped the essentials by some brilliant piece of common sense,
and that his results would be either identical with mine or would differ
only in cases where we should both be very doubtful. As a matter of fact
I have applied my significance tests to numerous applications that have
also been worked out by Fisher’s, and have not yet found a disagreement
in the actual decisions reached.
At the same time, each approach is based on different principles, and allows for specific
inferences. For example, a Neyman-Pearson approach does not quantify evidence, and a
Bayesian approach can lead conclusions about the relative support for one over another
hypothesis, given specified priors, while ignoring the rate at which such a conclusion would
be misleading. Understanding these basic principles is useful, as criticisms on statistical
practices (e.g., computing p-values) always boil down to a disagreement about the principles
that different statistical philosophies are built on. However, when we survey the literature,
we rarely see the viewpoint that all approaches to statistical inferences, including p values,
provide answers to specific questions a researcher might want to ask. Instead, statisticians
often engage in what I call the statistician’s fallacy — a declaration of what they believe re-
searchers really “want to know” without limiting the usefulness of their preferred statistical
question to a specific context (Lakens, 2021). The most well-known example of the statis-
tician’s fallacy is provided by Cohen (1994) when discussing null-hypothesis significance
testing:
What’s wrong with NHST? Well, among many other things, it does not
tell us what we want to know, and we so much want to know what we
want to know that, out of desperation, we nevertheless believe that it does!
What we want to know is ‘Given these data, what is the probability that
H0 is true?’
Different statisticians will argue what you actually “want to know” is the posterior proba-
bility of a hypothesis, the false-positive risk, the effect size and its confidence interval, the
likelihood, the Bayes factor, or the severity with which a hypothesis has been tested. How-
112

<!-- p.123 -->
5.6. Falsification
ever, it is up to you to choose a statistical strategy that matches the question you want the
ask (Hand, 1994).
5.6 Falsification
As we have seen above scientists can adopt a Bayesian perspective, and try to quantify their
beliefintheprobabilitythatahypothesisistrue, ortheycanmakeclaimsbasedonfrequentist
long run probabilities that have a low probability of being an error. The falsificationist
philosophy of Karl Popper is built on this second approach:
Instead of discussing the ‘probability’ of a hypothesis we should try to assess
what tests, what trials, it has withstood; that is, we should try to assess
how far it has been able to prove its fitness to survive by standing up to
tests. In brief, we should try to assess how far it has been ‘corroborated’.
Itisimportanttodistinguishdogmaticfalsificationism-whichKarlPopperandImreLakatos
criticized in their philosophical work - from naïve falsificationism and sophisticated method-
ological falsificationism. Dogmatic falsificationism proposes a clear distinction between
theory and facts, and argues that facts (observations) can falsify theories. Lakatos (1978)
(p. 13) summarizes this view as: “the theoretician proposes, the experimenter - in the name
of Nature - disposes”. Lakatos argues against this idea, because “there are and can be no sen-
sations unimpregnated by expectation and therefore there is no natural (i.e. psychological)
demarcation between observational and theoretical propositions.” The facts we observe are
themselves influenced, at least to some extent, by our theories. Dogmatic falsificationism
also argues that the truth-value of observational statements can be derived from facts alone.
Popper (2002) criticized this view, and argued that our direct experiences can not logically
justify statements (p. 87): “Experiences can motivate a decision, and hence an acceptance or
a rejection of a statement, but a basic statement cannot be justified by them — no more than
by thumping the table.” Finally, Lakatos criticizes the demarcation criterion of dogmatic
falsificationists, that “only those theories are ‘scientific’ which forbid certain observable
states of affairs and therefore are factually disprovable”. Instead, he argues “exactly the most
admired scientific theories simply fail to forbid any observable state of affairs.” The reason
for this is that theories often only make predictions in combination with a ceteris paribus
clause (as discussed above), and one therefore has to decide if failed predictions should be
relegated to the theory, or the ceteris paribus clause.
What is the difference between dogmatic falsificationism and naïve or methodological falsifi-
cationism as proposed by Popper? First, Popper accepts there is never a strict distinction
between theories and facts, but relegates the influence of theories to “unproblematic back-
ground knowledge” that is (tentatively) accepted while testing a theory. These are ‘auxiliary
hypotheses’ that, according to Popper, should be used as sparingly as possible. Second,
113
