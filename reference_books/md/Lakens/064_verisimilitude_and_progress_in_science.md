# Asking Statistical Questions > Verisimilitude and Progress in Science

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 141-145. Cite as [Lakens/064_verisimilitude_and_progress_in_science.md p.N].

<!-- p.141 -->
5.13. Verisimilitude and Progress in Science
one culture might not replicate in different cultures. This is an age-old problem, already
identified by Galileo in The Assayer, one of the first books on the scientific method. In this
book, Galileo discusses the claim that Babylonians cooked eggs by whirling them in a sling,
which is impossible to replicate, and writes:
‘If we do not achieve an effect which others formerly achieved, it must be
that we lack something in our operation which was the cause of this effect
succeeding, and if we lack one thing only, then this alone can be the true
cause. Now we do not lack eggs, or slings, or sturdy fellows to whirl them,
and still they do not cook, but rather cool down faster if hot. And since
we lack nothing except being Babylonians, then being Babylonian is the
cause of the egg hardening.’
Resolving inconsistencies in science is an effortful process that can be facilitated by engaging
in an adversarial collaboration, where two teams join forces to resolve inconsistencies
(Mellers et al., 2001). It requires first establishing a reliable empirical basis by reducing the
probability of Type 1 and Type 2 errors and bias, and then systematically testing hypotheses
that are proposed to explain inconsistencies (Uygun Tunç & Tunç, 2022).
5.13 Verisimilitude and Progress in Science
It makes a fellow cheery To be cooking up a theory; And it needn’t make
him blue That it’s not exactly true If at least it’s getting neary. Verisimil-
itude — Meehl, 11/7/1988
Does science offer a way to learn what is true about our world? According to the perspective
in philosophy of science known as scientific realism, the answer is ‘yes’. Scientific realism
is the idea that successful scientific theories that have made novel predictions give us a
good reason to believe these theories make statements about the world that are at least
partially true. Known as the no miracle argument, only realism can explain the success of
science, which consists of repeatedly making successful predictions (Duhem, 1954), without
requiring us to believe in miracles.
Not everyone thinks that it matters whether scientific theories make true statements about
the world, as scientific realists do. Laudan (1981) argues against scientific realism based on a
pessimistic meta-induction: If theories that were deemed successful in the past turn out to be
false, then we can reasonably expect all our current successful theories to be false as well. Van
Fraassen (1980) believes it is sufficient for a theory to be ‘empirically adequate’, and make
131

<!-- p.142 -->
Chapter 5. Asking Statistical Questions
true predictions about things we can observe, irrespective of whether these predictions are
derived from a theory that describes how the unobservable world is in reality. This viewpoint
is known as constructive empiricism. As Van Fraassen summarizes the constructive empiricist
perspective (1980, p.12): “Science aims to give us theories which are empirically adequate;
and acceptance of a theory involves as belief only that it is empirically adequate”.
The idea that we should ‘believe’ scientific hypotheses is not something scientific realists
can get behind. Either they think theories make true statements about things in the world,
but we will have to remain completely agnostic about when they do (Feyerabend, 1993),
or they think that corroborating novel and risky predictions makes it reasonable to believe
that a theory has some ‘truth-likeness’, or verisimilitude. The concept of verisimilitude is
based on the intuition that a theory is closer to a true statement when the theory allows us to
make more true predictions, and less false predictions. When data is in line with predictions,
a theory gains verisimilitude, when data are not in line with predictions, a theory loses
verisimilitude (Meehl, 1978). Popper clearly intended verisimilitude to be different from
belief (Niiniluoto, 1998). Importantly, verisimilitude refers to how close a theory is to the
truth, which makes it an ontological, not epistemological question. That is, verisimilitude
is a function of the degree to which a theory is similar to the truth, but it is not a function
of the degree of belief in, or the evidence for, a theory (Meehl, 1978, 1990a). It is also
not necessary for a scientific realist that we ever know what is true – we just need to be of
the opinion that we can move closer to the truth (known as comparative scientific realism,
Kuipers (2016)).
Attempts to formalize verisimilitude have been a challenge, and from the perspective of
an empirical scientist, the abstract nature of this ongoing discussion does not really make
me optimistic it will be extremely useful in everyday practice. On a more intuitive level,
verisimilitude can be regarded as the extent to which a theory makes the most correct (and
least incorrect) statements about specific features in the world. One way to think about this
is using the ‘possible worlds’ approach (Niiniluoto, 1999), where for each basic state of the
world one can predict, there is a possible world that contains each unique combination of
states.
For example, consider the experiments by Stroop (1935), where color related words (e.g.,
RED, BLUE) are printed either in congruent colors (i.e., the word RED in red ink) or
incongruent colors (i.e., the word RED in blue ink). We might have a very simple theory
predicting that people automatically process irrelevant information in a task. When we do
two versions of a Stroop experiment, one where people are asked to read the words, and one
where people are asked to name the colors, this simple theory would predict slower responses
on incongruent trials, compared to congruent trials. A slightly more advanced theory
predicts that congruency effects are dependent upon the salience of the word dimension
and color dimension (Melara & Algom, 2003). Because in the standard Stroop experiment
the word dimension is much more salient in both tasks than the color dimension, this theory
predicts slower responses on incongruent trials, but only in the color naming condition.
We have four possible worlds, two of which represent predictions from either of the two
theories, and two that are not in line with either theory.
132

<!-- p.143 -->
5.13. Verisimilitude and Progress in Science
Responses Color Naming
Responses Word Naming
World 1
Slower
Slower
World 2
Slower
Not Slower
World 3
Not Slower
Slower
World 4
Not Slower
Not Slower
Meehl (1990b) discusses a ‘box score’ of the number of successfully predicted features, which
he acknowledges is too simplistic. No widely accepted formalized measure of verisimilitude
is available to express the similarity between the successfully predicted features by a theory,
although several proposals have been put forward (Cevolani et al., 2011; Niiniluoto, 1998;
Oddie, 2013). However, evenifformalmeasuresofverisimilitudearenotavailable, itremains
a useful concept to describe theories that are assumed to be closer to the truth because they
make novel predictions (Psillos, 1999).
133

<!-- p.144 -->

<!-- p.145 -->
6
Effect Sizes
Effect sizes are an important statistical outcome in most empirical studies. Researchers want
to know whether an intervention or experimental manipulation has an effect greater than
zero, or (when it is obvious that an effect exists) how big the effect is. Researchers are often
reminded to report effect sizes, because they are useful for three reasons. First, they allow you
to present the magnitude of the reported effects, which in turn allows you to reflect on the
practical significance of the effects, in addition to the statistical significance. Second, effect
sizes allow researchers to draw meta-analytic conclusions by comparing standardized effect
sizes across studies. Third, effect sizes from previous studies can be used when planning a
new study in an a-priori power analysis.
A measure of effect size is a quantitative description of the strength of a phenomenon. It is
expressed as a number on a scale. For unstandardized effect sizes, the effect size is expressed
on the scale that the measure was collected on. This is useful whenever people are able to
intuitively interpret differences on a measurement scale. For example, children grow on
average 6 centimeters a year between the age of 2 and puberty. We can interpret 6 centimeters
a year as an effect size, and many people in the world have an intuitive understanding of
how large 6 cm is. Whereas a p-value is used to make a claim about whether there is an
effect, or whether we might just be looking at random variation in the data, an effect size
is used to answer the question of how large the effect is. This makes an effect size estimate
an important complement to p-values in most studies. A p-value tells us that we can claim
that children grow as they age; effect sizes tell us what size clothes we can expect children to
wear when they are a certain age, and how long it will take before their new clothes are too
small.
For people in parts of the world that do not use the metric system, it might be difficult to
understand what a difference of 6 cm is. Similarly, a psychologist who is used to seeing
scores of 0–20 on their preferred measure of depression might not be able to grasp what a
change of 3 points means on a different measure, which could have a scale of 0–10 or 0–50.
To facilitate a comparison of effect sizes across situations where different measurement
scales are used, researchers can report standardized effect sizes. A standardized effect
135
