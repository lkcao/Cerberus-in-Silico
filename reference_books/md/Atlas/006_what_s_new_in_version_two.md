# Introduction > What's New in Version Two

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 18-19. Cite as [Atlas/006_what_s_new_in_version_two.md p.N].

<!-- p.18 -->
18
the atlas for the aspiring network scientist
discover patterns in your graph structure, even if you are not sure
about what these patterns might look like or hint at. It is what we
would call “bottom-up” discovery. This is where you’ll find a deep
dive on graph neural networks, which is one of the fastest moving
subfields of network science at the moment.
Part XII comprises a branch of network science that deals with
analyzing the network structure as a whole. This is not simply
providing summary statistics about the entire network like you’d
find in Part III, but trying to embed the entire structure into a
more advanced analysis. For instance, you’d deal with networks
defining a complex non-Euclidean space.
Part XIII includes a few tips and tricks for an aspect of network sci-
ence that is rarely covered in other books: how to browse/explore
your network data and how to communicate your results. Specifi-
cally, I will show you some best practices in visualizing networks.
I am a visual thinker and, sometimes, patterns and ideas about
those patterns emerge much more clearly when you see them,
rather than scouting through summary statistics. Moreover, net-
work science papers thrive on visual communication and a good
looking network has an amazing chance of ending up in the cover
of the journal you’re publishing on. It is a mystery to me why you
would not spend some time in making sure that your network
figures are at least of passable quality. Moreover, even if we are
all primed to think dots and lines when it comes to visualizing a
graph, you should be aware of the situations in which there are
different ways to show your network.
Part XIV is a final collection of miscellanea that can help you to
venture out in the real world of network analysis. It contains a
quick discussion of the applications of network science I find most
interesting, and a repository of tools you might need to kickstart
your career.
1.5
What’s New in Version Two
This is the second edition of the book. I decided to update the book
because there were many things I found unsatisfactory with the
first edition. Here I’m letting you know what’s new besides making
the introduction slightly less tongue-in-cheek – so that, if you al-
ready read version one, you know where to check for what you have
missed.
The first thing I greatly expanded was the introductory part. In
version one, I only had a chapter on probability theory. The book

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
