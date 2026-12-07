# XIV Useful Resources > Network Science Applications > Political Polarization

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 768-770. Cite as [Atlas/403_political_polarization.md p.N].

<!-- p.768 -->
768
the atlas for the aspiring network scientist
82 Yelena Mejova, Amy X Zhang,
Nicholas Diakopoulos, and Carlos
Castillo. Controversy and senti-
ment in online news. arXiv preprint
arXiv:1409.8152, 2014
83 Michael Conover, Jacob Ratkiewicz,
Matthew Francisco, Bruno Gonçalves,
Filippo Menczer, and Alessandro
Flammini. Political polarization on
twitter. In Proceedings of the international
aaai conference on web and social media,
volume 5, pages 89–96, 2011
84 Walter Quattrociocchi, Antonio Scala,
and Cass R Sunstein. Echo chambers
on facebook. Available at SSRN 2795110,
2016
85 Eli Pariser. The filter bubble: What the
Internet is hiding from you. penguin UK,
2011
86 Federico Cinus, Marco Minici, Cor-
rado Monti, and Francesco Bonchi. The
effect of people recommenders on echo
chambers and polarization. In Proceed-
ings of the International AAAI Conference
on Web and Social Media, volume 16,
pages 90–101, 2022
87 Alan I Abramowitz and Kyle L
Saunders. Is polarization a myth? The
Journal of Politics, 70(2):542–555, 2008
88 Levi Boxell, Matthew Gentzkow, and
Jesse M Shapiro. Greater internet use
is not associated with faster growth
in political polarization among us
demographic groups. Proceedings of the
National Academy of Sciences, 114(40):
10612–10617, 2017
89 Emily Kubin and Christian von
Sikorski. The role of (social) media
in political polarization: a systematic
review. Annals of the International
Communication Association, 45(3):188–
206, 2021
90 Wesley Cota, Silvio C Ferreira,
Romualdo Pastor-Satorras, and Michele
Starnini. Quantifying echo chamber
effects in information spreading over
political communication networks. EPJ
Data Science, 8(1):35, 2019
91 Matteo Cinelli, Gianmarco De Fran-
cisci Morales, Alessandro Galeazzi,
Walter Quattrociocchi, and Michele
Starnini. The echo chamber effect on
social media. Proceedings of the National
Academy of Sciences, 118(9):e2023301118,
2021
92 Bjarke Mønsted and Sune Lehmann.
Characterizing polarization in online
vaccine discourse—a large-scale study.
PloS one, 17(2):e0263746, 2022
editions of Wikipedia. However, it is the way women are portrayed
that is the problem. Women on Wikipedia tend to be more linked to
men than vice versa. Moreover, romantic relationships and family-
related issues are much more frequently discussed on Wikipedia
articles about women than men.
52.8
Political Polarization
Many researchers have used network analysis to study social aspects
related to politics. Here I focus specifically on political polarization.
Polarization is a complex phenomenon, which can be dissected in
different ways from different perspectives. In general, one can say
that polarization grows when people get more and more extreme
in the political positions or ideologies they subscribe to. If everyone
is a centrist, there is no polarization, but splitting camps in extreme
left and extreme right indicates high polarization. Then there is the
aspect of how you relate to people with different opinions than yours:
are you civil, or is a disagreement enough to cause you to use toxic or
aggressive language82? Finally, you could consider the polarization of
the population at large as different from the one of elites.
It doesn’t seem immediately obvious how this relates to networks.
After all we’re talking about opinions and how people use language.
However, networks can be a powerful tool to study polarization. In
fact, in the early times of the application of networks to polarization,
researchers were mostly making a structural argument83: homophily
plays a strong role, people would connect only with people they
agree, so we could identify echo chambers84,85,86. We’ve seen this
argument in Section 30.4. It should be noted that the existence and
the strength of echo chambers is a far from established fact, there are
still questions to be answered87,88,89.
To sum it up, looking at Figure 52.9 one could think of polar-
ization as being three things: more extreme opinions, isolation in
homogeneous groups known as echo chambers, and the tendency of
those groups not to interact with groups that are too dissimilar from
them. You could also add attributes on the edges recording the toxic-
ity of the language used and correlate it with the opinion difference
between the two people interacting. If you get more toxicity with a
higher opinion difference, then you get higher polarization.
From there, researchers developed a few different ways to quantify
how much it is difficult for people with a given opinion to reach peo-
ple with a different opinion in a social network90,91,92. The harder it
is, the more society is polarized. Some popular approaches are based
on partitioning the networks into two groups of opposite opinions
and see how easy it is for random walks to cross the boundaries of

<!-- p.769 -->
network science applications
769
Polarization
Low 
High
Opinion
0
200
400
600
800
1000
1200
-1
-0.5
0
0.5
1
# Users
-1
-0.5
0
0.5
1
Figure 52.9: The three factors
we can consider for ideolog-
ical polarization. From top
to bottom: opinion extremity,
echo chambers, and opinion ho-
mophily across echo chambers.
93 Kiran Garimella, Gianmarco De Fran-
cisci Morales, Aristides Gionis, and
Michael Mathioudakis. Quantifying
controversy on social media. ACM
Transactions on Social Computing, 1(1):
1–27, 2018
94 Marilena Hohmann, Karel Devriendt,
and Michele Coscia. Quantifying
ideological polarization on a network
using generalized euclidean distance.
Science Advances, 9(9):eabq2044, 2023
95 Henrique Ferraz de Arruda, Fe-
lipe Maciel Cardoso, Guilherme Ferraz
de Arruda, Alexis R Hernández, Lu-
ciano da Fontoura Costa, and Yamir
Moreno. Modelling how social network
algorithms can influence opinion polar-
ization. Information Sciences, 588:265–278,
2022
this partition93. I personally like to calculate the network distance be-
tween differing opinions94 using the Generalized Euclidean measure
I described in Section 47.2.
Finally, researchers have also created agent based models to see
how polarization could arise – and be counteracted by good poli-
cies95.

<!-- p.770 -->
53
Data & Tools
A professional worker is only as good as the tools they have and
their mastery of them. Thus, knowing where to find the best tools is
the first necessary step for being a good network scientist. The tools
aren’t going to do the job for you, but without them you’re just a
person armed with lots of good intentions. The aim of this chapter is
to kickstart you to your career. I will give you a brief overview of the
software libraries and programs one can use to analyze and visualize
networks, point you to useful online resources – especially to find
new data sources –, and briefly discuss some of the most famous
graph data you will find in the literature.
You might have already seen some of these resources here and
there mentioned throughout the book. For instance, the vast majority
of the exercises rely on you using Networkx, while in Part XIII I
heavily relied on the knowledge of what Cytoscape and Gephi can do
for network visualization.
53.1
Libraries
It might be my bias as a computer scientist showing, but my opin-
ion is that, if you want to have a career in network science, the first
thing you have to look at is libraries that help you programming your
custom network analyses. There are many fully fledged software pro-
grams, with their graphical interfaces and ready-to-use implemented
analyses, but I don’t think you’re really going to be a complete net-
work scientist if you only rely on them. At some point, you will find
out something you cannot do with them, and you’ll need to roll up
your sleeves and get your hands dirty with programming. If you start
by learning the libraries, instead, you can always have the option of
lazily use another software for all the trivial tasks that don’t need any
specific customized contribution.
