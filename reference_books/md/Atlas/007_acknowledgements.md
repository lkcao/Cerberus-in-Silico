# Introduction > Acknowledgements

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 19-21. Cite as [Atlas/007_acknowledgements.md p.N].

<!-- p.19 -->
introduction
19
contained some linear algebra and machine learning, but those
concepts were scattered around in an unorganized way. Part I of this
book is a brand new effort to concentrate all that basic knowledge in
the same place, adding some statistics for good measure.
The second major change is the coverage of graph neural networks.
In version one, I only had a single chapter that put together shallow
and deep learning. The explanations were simplistic and obscure, a
necessary evil to convey so much content in so little space. Now that
single chapter has exploded into four chapters, from Chapter 42 to
Chapter 45. Hopefully, now those concepts are explained in a clearer
way and I’m doing them justice.
The final major change is about uncertainty. In the original version
of the book, I had only a brief half page section lamenting the fact
that network scientists don’t really give uncertainty its credit – trust-
ing that their networks are a given truth without measurement error.
I wanted to amend that by giving justice to all the work done han-
dling uncertainty and probabilistic connections in network science.
Chapter 28 is the result.
There are a number or minor additions. The most significant are:
a new discussion of effective resistance (Section 11.4) which then
enables to talk about how it is used for network statistics (Section
47.5) and applications (Section 52.8); an improved overview of sim-
plicial complexes for the high-order chapter (Section 34.1); and some
extensions in the discussion of node similarities (Section 15.2).
There are also a bunch of minor fixes and corrections, some of
them were already made for version one but never appeared in print.
1.6
Acknowledgements
You’d be a complete fool if you trusted me to get this amount of
knowledge correct by myself. Any and all scientific endeavors are
only as good as the attention they receive by their peers, both in
terms of building on top of those results, but also in terms of catch-
ing and correcting mistakes. This is in line with what I’ve been
saying in this introduction: network science is too vast and hard for
me to grasp, so I need to rely on the help of the experts from all of
its subfields. It takes a village – or an extensive social network – to
write a textbook. Here I want to thank all those who helped me in
this journey.
The person who stood up tall above everybody was Aaron Clauset,
who gets my most sincere thanks. Aaron is the only one who re-
viewed almost the whole version one of the book, all the 650 friggin’
pages of it. All while rocking a few months old baby daughter. Aaron
is a superhero and should have everyone’s deep respect.

<!-- p.20 -->
20
the atlas for the aspiring network scientist
47 https://www.techwomen.org/
48 https://www.evidenceaction.org/
49 https://www.doctorswithoutborders.
org/
50 https://www.networkatlas.eu/
Another one who went beyond the call of duty was Andres
Gomez-Lievano. Andres and I shared a desk for years and I cher-
ish those as the most fun I had at work. Andres didn’t stop at the
chapters I asked him to review, but deeply commented on the philos-
ophy and framing of this book. I can see in his comments the spark
of the years we spent together.
My other kind reviewers were, in alphabetical order: Alexey
Medvedev, Andrea Tagarelli, Charlie Brummitt, Ciro Cattuto, Clara
Vandeweerdt, Fred Morstatter, Giulio Rossetti, Gourab Ghoshal,
Isabel Meirelles, Laura Alessandretti, Luca Rossi, Mariano Beguerisse,
Marta Sales-Pardo, Matté Hartog, Petter Holme, Renaud Lambiotte,
Roberta Sinatra, Yong-Yeol Ahn, and Yu-Ru Lin.
For version two, I have recruited the additional help of: Giovanni
Puccetti, Matteo Magnani, Maria Astefanoaei, Daniele Cassese, and
Paul Scherer.
All these people donated hours of their time with no real tangible
reward, just to make sure my book graduated from “incomprehensi-
ble mess” to “almost passable and not misleading”. Thank you.
With their work, some reviewers expressed their intent to support
charitable organizations. Specifically, they mentioned TechWomen47 –
to support the careers of women in STEM fields –, Evidence Action48
– to expand our de-worming efforts and reaping the surprisingly high
societal payoff –, and Doctors without Borders49. You should also
consider donating to them.
If there’s any value in this book, it comes from the hard work of
these people. All the mistakes that remain here are exclusively due to
my ineptitude in properly implementing my reviewers’ valuable com-
ments. I expect there must be many of such mistakes, ranging from
trivial typos and clumsily written sentences, to more fundamental
issues of misrepresentation. If you find some, feel free to drop me an
email to mcos@itu.dk.
If, for some reason, you only have access to a printed version of
this book – or you found the PDF somewhere on the Internet, know
that there is a companion website50 with data for the exercises, their
solutions, and – hopefully in the future – interactive visualizations.

<!-- p.21 -->
Part I
Background Knowledge
