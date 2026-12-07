# XIV Useful Resources > Network Science Applications > Digital Humanities

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 766-768. Cite as [Atlas/402_digital_humanities.md p.N].

<!-- p.766 -->
766
the atlas for the aspiring network scientist
61 Kristina Lerman and Rumi Ghosh.
Information contagion: An empirical
study of the spread of news on digg
and twitter social networks. In ICWSM,
2010
62 Soroush Vosoughi, Deb Roy, and
Sinan Aral. The spread of true and
false news online. Science, 359(6380):
1146–1151, 2018
63 Meeyoung Cha, Haewoon Kwak,
Pablo Rodriguez, Yong-Yeol Ahn, and
Sue Moon. I tube, you tube, everybody
tubes: analyzing the world’s largest
user generated content video system. In
SIGCOMM, pages 1–14, 2007
64 Meeyoung Cha, Haewoon Kwak,
Pablo Rodriguez, Yong-Yeol Ahn,
and Sue Moon. Analyzing the video
popularity characteristics of large-
scale user generated content systems.
IEEE/ACM Transactions on networking, 17
(5):1357–1370, 2009a
65 Meeyoung Cha, Alan Mislove, Ben
Adams, and Krishna P Gummadi.
Characterizing social cascades in flickr.
In Proceedings of the first workshop on
Online social networks, pages 13–18, 2008
66 Meeyoung Cha, Alan Mislove, and
Krishna P Gummadi. A measurement-
driven analysis of information propa-
gation in the flickr social network. In
WWW, pages 721–730, 2009b
67 Meeyoung Cha, Hamed Haddadi,
Fabricio Benevenuto, and Krishna P
Gummadi. Measuring user influence in
twitter: The million follower fallacy. In
ICWSM, 2010
68 Jonah Berger and Katherine L Milk-
man. What makes online content
viral? Journal of marketing research, 49(2):
192–205, 2012
69 Michele Coscia. Average is boring:
How similarity kills a meme’s success.
Scientific reports, 4:6477, 2014
content creator on social media67. The common sense thing is that
the more people are following you – say on Twitter – the better it is.
You can be more influential if more people listen to you. However,
experiments show that this is true only to a certain point. What
matters most is the engagement of the followers. Just increasing
the count is doing you no good if the people clicking on the Follow
button actually don’t read what you produce. Your voice is diluted
on the platform and you have less reach if you inflate those numbers.
The structure of the social network is not, however, the only thing
that matters. I already mentioned elsewhere in the book (in Section
21.2) that an important factor is also timing: when and how fast you
get your appreciation matters a lot in determining whether you are
going viral. Alternatively, one could look at the content itself of the
meme: the specific image or text associated to it. Studies show how
positive valence – a happy meme – are useful for propagation68. In
my own research, I instead show how innovation is the key: you
want to do something that is dissimilar from everything that has been
done before69,70.
52.7
Digital Humanities
Digital humanities is an umbrella term, covering a vast set of appli-
cations of computational tools to disciplines in the humanities. As
a trained digital humanist myself, I cannot end this book without
taking a closer look at this field. And, in a sense, I wasn’t, because
one could argue that the entire network analysis field is one of the
largest subfield of digital humanities. In network analysis we have
mathematical and computational models – graphs and networks –
which are primarily applied to understand social systems. However,
among the gigantic bazaar of network science applications, some
stand out as poster children of digital humanities.
One is for sure the study of the birth-death network across cultural
history71. Figure 52.8 shows an interesting historical pattern: each
100
101
102
103
104
100
101
102
103
Total Deaths + 1
Total Births + 1
Figure 52.8: The number of
famous people who were born
(x axis) and died (y axis) in a
city. The identity line is in gray.
Red points above the identity
line and blue points below.

<!-- p.767 -->
network science applications
767
70 Michele Coscia. Popularity spikes hurt
future chances for viral propagation of
protomemes. Communications of the ACM,
61(1):70–77, 2017
71 Maximilian Schich, Chaoming Song,
Yong-Yeol Ahn, Alexander Mirsky,
Mauro Martino, Albert-László Barabási,
and Dirk Helbing. A network framework
of cultural history. science, 345(6196):
558–562, 2014
72 Amy Zhao Yu, Shahar Ronen, Kevin
Hu, Tiffany Lu, and César A Hidalgo.
Pantheon 1.0, a manually verified
dataset of globally famous biographies.
Scientific data, 3:150075, 2016
73 https://pantheon.world/
74 Tom Brughmans. Thinking through
networks: a review of formal network
methods in archaeology. Journal of
Archaeological Method and Theory, 20(4):
623–662, 2013
75 Tom Brughmans. Connecting the
dots: towards archaeological network
analysis. Oxford Journal of Archaeology, 29
(3):277–303, 2010
76 Barbara J Mills, Jeffery J Clark,
Matthew A Peeples, W Randall Haas,
John M Roberts, J Brett Hill, Deborah L
Huntley, Lewis Borck, Ronald L Breiger,
Aaron Clauset, et al. Transformation of
social networks in the late pre-hispanic
us southwest. Proceedings of the National
Academy of Sciences, 110(15):5785–5790,
2013
77 Claire Lemercier. Formal network
methods in history: why and how? In
Social networks, political institutions, and
rural societies, pages 281–310. 2015
78 Eleanor A Power. Discerning devotion:
Testing the signaling theory of religion.
Evolution and Human Behavior, 38(1):
82–91, 2017
79 Jessica C Flack, Michelle Girvan,
Frans BM De Waal, and David C
Krakauer. Policing stabilizes construc-
tion of social niches in primates. Nature,
439(7075):426–429, 2006
80 Claudia Wagner, David Garcia,
Mohsen Jadidi, and Markus Strohmaier.
It’s a man’s wikipedia? assessing
gender inequality in an online ency-
clopedia. In Ninth international AAAI
conference on web and social media, 2015
81 Claudia Wagner, Eduardo Graells-
Garrido, David Garcia, and Filippo
Menczer. Women through the glass ceil-
ing: gender asymmetries in wikipedia.
EPJ Data Science, 5(1):5, 2016
point is a city, and for each city we count the number of famous peo-
ple who were born and who died in that city. In red we can see death
attractors: cities who had more famous deaths than births. In blue
we have the emitting cities. By analyzing the historical trajectories of
cities, we can see how the cultural center of the world moved from
Rome to Paris and then to New York, because more and more people
die in the city where they work – and notable people work where
most notable people are. There are other interesting patterns, for in-
stance the fact that the median distance between the birth and death
place is increasing, reflecting technological advancements.
With a similar dataset, researchers built the “notable people portfo-
lio” of cities and nations72. The idea is to classify all famous people
in the area they contributed the most to humanity. Then, one can
visualize in which areas places specialize73. For instance, the largest
profession represented in the United States is actors, while it is
politicians for Greece. But one could explore other dimensions. For
instance, professions that are over-expressed in a country against the
rest of the world, like chess players in Armenia (6% of all famous
people!). Or explore gender divide: in Canada 27.4% of male famous
people were actors against 55.4% female famous people. Finally, you
can explore time as well. Before 1700 AD, the most common way
to become famous in Italy was to have a career in politics (30.7% of
famous people did). Afterward? You’re better off trying as a soccer
player (21.6%).
Other digital humanities applications of network science involve
archaeology. This mostly involves the use of network visualization
techniques to make sense of a complex, interconnected, and often
largely incomplete set of evidence74. However, it is not necessary
to limit ourselves to this: network analysis can be used as a tool to
explore evidence. For instance, there are studies of social networks
in classical Rome75. Other examples of prehistoric social network
archaeology focus on pre-hispanic North America76. Departing
from archaeology, the field of social network analysis in a historic77,
religious78, or anthropological79 setting is alive and well.
And since network analysis endows us with powerful tools to
study hidden preferences – such as homophily and segregation, see
Chapter 30 – it is a natural instrument to use in other humanities
fields, such as gender studies. In particular, there are studies showing
unequal gender dynamics when it comes to power relations in online
collaborative tools such as, e.g., Wikipedia. As you might expect, the
majority of Wikipedia contributors are white men.
When it comes to female representation in the content80,81, this
gender gap shows. The researchers find that women are equally
represented in article numbers – at least in the main six language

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
