# XIV Useful Resources > Network Science Applications > Memetics

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 764-766. Cite as [Atlas/401_memetics.md p.N].

<!-- p.764 -->
764
the atlas for the aspiring network scientist
45 Michele Tizzoni, Paolo Bajardi,
Adeline Decuyper, Guillaume Kon Kam
King, Christian M Schneider, Vincent
Blondel, Zbigniew Smoreda, Marta C
González, and Vittoria Colizza. On
the use of human mobility proxies for
modeling epidemics. PLoS computational
biology, 10(7), 2014
46 Mirco Musolesi and Cecilia Mascolo.
A community based mobility model for
ad hoc network research. In MOBIHOC,
pages 31–38, 2006
47 Dirk Brockmann, Lars Hufnagel, and
Theo Geisel. The scaling laws of human
travel. Nature, 439(7075):462–465, 2006
48 Filippo Simini, Marta C González,
Amos Maritan, and Albert-László
Barabási. A universal model for mobility
and migration patterns. Nature, 484
(7392):96–100, 2012
49 Anastasios Noulas, Salvatore Scellato,
Renaud Lambiotte, Massimiliano Pontil,
and Cecilia Mascolo. A tale of many
cities: universal patterns in human
urban mobility. PloS one, 7(5), 2012
50 Md Shahadat Iqbal, Charisma F
Choudhury, Pu Wang, and Marta C
González. Development of origin–
destination matrices using mobile
phone call data. Transportation Research
Part C, 40:63–74, 2014
51 Lauren Alexander, Shan Jiang, Mikel
Murga, and Marta C González. Origin–
destination trips by purpose and time
of day inferred from mobile phone data.
Transportation research part c, 58:240–250,
2015
52 Chaoming Song, Zehui Qu, Nicholas
Blumm, and Albert-László Barabási.
Limits of predictability in human
mobility. Science, 327(5968):1018–1021,
2010
53 Luca Pappalardo, Filippo Simini,
Salvatore Rinzivillo, Dino Pedreschi,
Fosca Giannotti, and Albert-László
Barabási. Returners and explorers
dichotomy in human mobility. Nature
communications, 6:8166, 2015
it simply doesn’t predict observations that well. Network scientists
have then developed a radiance model to fix these shortcomings48.
What do we find? At a collective level, human mobility patterns
are surprisingly universal, but not when it comes to the covered
distance49. Figure 52.6(a) shows that the probability of making a
trip is only mildly related to distance: there is no function properly
approximating the likelihood of you visiting a place given its distance
to you, and different cities have different scaling and cutoffs. In other
words, it is not true that the farther apart a pizza place is, the least
you go to eat there.
Distance
PDF
(a)
Rank
PDF
(b)
Figure 52.6: (a) Probability of
a trip (y axis) as a function of
the distance to the destination
(x axis). (b) Probability of a
trip (y axis) as a function of
the destination’s rank (x axis).
In both cases, different colors
report data from different cities.
It is rather that how frequently you go to eat there is connected to
the number – and quality – of the alternatives in between you and
the pizza place. This is only correlated with, rather than being caused
by, distance. What matters most, is the rank of the place in your
preferences. Figure 52.6(b) shows that there is a clear and universal
function predicting a trip’s probability given the popularity rank of
the destination – e.g. no matter the city, 20% of trips go to the most
popular destination.
The predictability of the collective dynamics, however, does not
trickle down to predictability of individuals. Yes, we’re animals of
habit: we often commute between the same two places – a property
one can exploit to infer home and work locations by looking at in-
complete mobility data50,51. On average, one can confidently predict
93% of individual mobility52. However, there is a large variation be-
tween individuals: for some you could predict even better than that,
while others are fundamentally unpredictable53.
52.6
Memetics
Who around here doesn’t like Internet memes? Cute and funny little
pictures, perfect to waste time at work. Of course network scientists
love them. However, we need to maintain appearances and pretend
that the penguin image we have on our screens is there really for

<!-- p.765 -->
network science applications
765
54 Maziar Nekovee, Yamir Moreno,
Ginestra Bianconi, and Matteo Marsili.
Theory of rumour spreading in complex
social networks. Physica A: Statistical
Mechanics and its Applications, 374(1):
457–470, 2007
55 Nathan Oken Hodas and Kristina
Lerman. How visibility and divided
attention constrain social contagion. In
SocialCom, pages 249–257. IEEE, 2012
56 Lilian Weng, Alessandro Flammini,
Alessandro Vespignani, and Fillipo
Menczer. Competition among memes in
a world with limited attention. Scientific
reports, 2:335, 2012
57 James P Gleeson, Jonathan A Ward,
Kevin P O’sullivan, and William T Lee.
Competition-induced criticality in a
model of meme popularity. Physical
review letters, 112(4):048701, 2014
58 Bjarke Mønsted, Piotr Sapie˙zy´nski,
Emilio Ferrara, and Sune Lehmann.
Evidence of complex contagion of infor-
mation in social media: An experiment
using twitter bots. PloS one, 12(9), 2017
59 Lilian Weng, Filippo Menczer, and
Yong-Yeol Ahn. Virality prediction and
community structure in social networks.
Scientific reports, 3:2522, 2013
60 Lilian Weng, Filippo Menczer, and
Yong-Yeol Ahn. Predicting successful
memes using network and community
structure. In ICWSM, 2014
work. We’re studying memes, you know? This is for science. There
are a few angles with which network scientists attack the study of
memes. Some of those already found space elsewhere in the book –
e.g. in Section 21.2.
The first is the relationship between the network structure and
the probability of a rumor to spread – or the fraction of nodes who
will end up hearing a rumor. Theoretical calculations54 show the
impact of the network’s topology: in a random graph, initial spread
is slow but it will relentlessly cover the entire network; while for
scale free networks the initial speed is fast but, in presence of degree
correlations, it might fail to cover the entire network. All of this is
very similar to simulations of diseases spreading on a network (see
Chapter 20).
Other studies show how the large diversity in the meme success
distribution – few memes spread globally while most are immedi-
ately forgot – are due to the limited capacity of brains to process
information55,56,57. Another key question is whether memes spread
following simple or complex contagion: is a single exposure sufficient
or does reinforcement play a significant role? It seems that memes
indeed obey the complex contagion rules58. For a refresher on the
concepts, see Chapter 21.
More complex topological features, such as communities, are
difficult to treat mathematically, but their impact can be studied
using real world data. Figure 52.7 shows a toy example of the role of
communities in meme propagation. Memes originating in the overlap
between different communities – in red in Figure 52.7 – have a better
chance to go viral59,60. Being born well embedded in a community
– blue in Figure 52.7 – is bad for propagation, because there are not
many paths leading the meme outside of the community.
In general, there are many empirical studies investigating how
information propagates through a social network61, be it memes,
rumors, news62, videos63,64, or photographs65,66.
Specifically, one study focuses on the dynamics of “following” a
Figure 52.7: A social network.
The red and blue nodes are the
origin points of two memes.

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
