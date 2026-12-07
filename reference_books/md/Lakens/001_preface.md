# Preface

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 11-13. Cite as [Lakens/001_preface.md p.N].

<!-- p.11 -->
Preface
“No book can ever be finished. While working on it we learn just enough
to find it immature the moment we turn away from it.” Karl Popper,
The Open Society and its Enemies
This open educational resource integrates information from my blog, my MOOCs Improv-
ing Your Statistical Inferences and Improving Your Statistical Questions, and my scientific
work. The goal is to make the information more accessible, and easier to update in the
future.
I have re-used and adapted (parts of) my own open access articles, without adding quotation
marks. Immense gratitude to my collaborators Casper Albers, Farid Anvari, Aaron Caldwell,
Harlan Cambell, Nicholas Coles, Lisa DeBruine, Marie Delacre, Zoltan Dienes, Noah van
Dongen, Alexander Etz, Ellen Evers, Jaroslav Gottfriend, Seth Green, Christopher Harms,
Arianne Herrera-Bennett, Joe Hilgard, Peder Isager, Maximilian Maier, Neil McLatchie,
Brian Nosek, Friedrich Pahlke, Pepijn Obels, Amy Orben, Anne Scheel, Janneke Staaks, Leo
Tiokhin, Mehmet Tunç, Duygu Uygun Tunç, and Gernot Wassmer, who have contributed
substantially to the ideas in this open educational resource. I would also like to thank Zeki
Akyol, Emrah Er, Max Ditroilo, Lewis Halsey, Kyle Hamilton, David Lane, Elen LeFoll,
Jeremiah Lewis, Mike Smith, and Leong Utek who gave comments on GitHub or Twitter
to improve this textbook. The first version of this textbook was created during a sabbatical
at Padova University, with thanks to the Advanced Data Analysis for Psychological Science
students, and Gianmarco Altoè and Ughetta Moscardino for their hospitality.
Thanks to Dale Barr and Lisa DeBruine for the webexercises package that is used to create
the interactive questions at the end of each chapter. Thanks to Nick Brown for his editing
service.
If you find any mistakes, or have suggestions for improvement, you can submit an issue on
the GitHub page of this open educational resource. You can also download a pdf or epub
version (click the download button in the menu on the top left). This work is shared under
a CC-BY-NC-SA License. You can cite this resource as:
Lakens, D. (2022). Improving Your Statistical Inferences. Retrieved from https://lak-
ens.github.io/statistical_inferences/. https://doi.org/10.5281/zenodo.6409077
1

<!-- p.12 -->
Preface
You can check the Change Log at the end of this book to track updates over time, or to
find the version number if you prefer to cite a specific version of this regularly updated
textbook.
This work is dedicated to Kyra, the love of my life.
Daniël Lakens
Eindhoven University of Technology
2

<!-- p.13 -->
1
Using p-values to test a hypothesis
Scientists can attempt to answer a wide range of questions by collecting data. One question
that interests scientists is whether measurements that have been collected under different
conditions differ, or not. The answer to such a question is an ordinal claim, where a
researcher states the average of the measurements is larger, or smaller, or the same, when
comparing conditions. For example, a researcher might be interested in the hypothesis that
students learn better if they do tests, during which they need to retrieve information they
have learned (condition A), compared to not doing tests, but spending all of their time
studying (condition B). After collecting data, and observing that the mean grade is higher
for students who spent part of their time doing tests, the researcher can make the ordinal
claim that student performance was better in condition A compared to condition B. Ordinal
claims can only be used to state that there is a difference between conditions. They do not
quantify the size of the effect.
To make ordinal claims, researchers typically rely on a methodological procedure known
as a hypothesis test. One part of a hypothesis test consists of computing a p-value and
examining whether there is a statistically significant difference. ‘Significant’ means that
something is worthy of attention. A hypothesis test is used to distinguish a signal (that is
worth paying attention to) from random noise in empirical data. It is worth distinguishing
statistical significance, which is only used to claim whether an observed effect is a signal
or noise, from practical significance, which depends on whether the size of the effect is
large enough to have any worthwhile consequences in real life. Researchers use a method-
ological procedure to decide whether to make an ordinal claim or not as a safeguard against
confirmation bias. In an internal report for Guinness brewery on the use of statistical tests
in an applied setting, William Gosset (or ‘Student’, who developed the t-test) already wrote
(1904):
On the other hand, it is generally agreed that to leave the rejection of
experiments entirely to the discretion of the experimenter is dangerous, as
3
