# XIV Useful Resources > Network Science Applications > Human Mobility

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 763-764. Cite as [Atlas/400_human_mobility.md p.N].

<!-- p.763 -->
network science applications
763
35 Jonathan R Cole. Fair science: Women
in the scientific community. 1979
36 Donna K Ginther, Walter T Schaffer,
Joshua Schnell, Beth Masimore, Faye
Liu, Laurel L Haak, and Raynard
Kington. Race, ethnicity, and nih
research awards. Science, 333(6045):
1015–1019, 2011
37 Robert T Blackburn, Charles E
Behymer, and David E Hall. Research
note: Correlates of faculty publications.
Sociology of Education, pages 132–141,
1978
38 Samuel F Way, Allison C Morgan,
Daniel B Larremore, and Aaron Clauset.
Productivity, prominence, and the
effects of academic environment.
Proceedings of the National Academy of
Sciences, 116(22):10729–10733, 2019
39 Marta C Gonzalez, Cesar A Hidalgo,
and Albert-Laszlo Barabasi. Understand-
ing individual human mobility patterns.
nature, 453(7196):779–782, 2008
40 Julián Candia, Marta C González,
Pu Wang, Timothy Schoenharl, Greg
Madey, and Albert-László Barabási.
Uncovering individual and collective
human dynamics from mobile phone
records. Journal of physics A: mathematical
and theoretical, 41(22):224015, 2008
41 Pierre Deville, Dashun Wang, Roberta
Sinatra, Chaoming Song, Vincent D
Blondel, and Albert-László Barabási.
Career on the move: Geography,
stratification, and scientific impact.
Scientific reports, 4:4770, 2014
42 Yves-Alexandre De Montjoye, César A
Hidalgo, Michel Verleysen, and Vin-
cent D Blondel. Unique in the crowd:
The privacy bounds of human mobility.
Scientific reports, 3:1376, 2013
43 Vittoria Colizza, Alain Barrat, Marc
Barthelemy, Alain-Jacques Valleron,
and Alessandro Vespignani. Modeling
the worldwide spread of pandemic in-
fluenza: baseline case and containment
interventions. PLoS medicine, 4(1), 2007
44 Duygu Balcan, Vittoria Colizza, Bruno
Gonçalves, Hao Hu, José J Ramasco,
and Alessandro Vespignani. Multiscale
mobility networks and the spatial
spreading of infectious diseases. PNAS,
106(51):21484–21489, 2009
player at the top of the world ranking the one gathering the most
Wikipedia page views – or news articles about them, for that matter.
In fact, the performance-success disconnect can and should be
applied to science as well. In this section, I equated “success” with
citations: a successful paper gathers tons of citations. But is it the
best (read: highest performing) paper? Not at all! Citations and
grant awards correlate with things that are independent of the sci-
ence/performance itself (e.g., gender35, race36 and how junior a
person is37). The world isn’t a perfect meritocracy. Cumulative
advantage is not just the pretty story of how you model broad de-
gree distributions in networks (Section 17.3): it is the real unfair-
ness in front of everybody who does not start in the advantaged
place/time/gender/race. We should investigate the performance-
success disconnect in order to make the world suck a little less. One
way to do it is to model science as the interaction between individual
characteristics and systemic structures38.
52.5
Human Mobility
A significant portion of network scientists have also worked on issues
of human mobility: describing and predicting how individuals and
collectives move in the urban and global landscape39,40. There are
a few reasons for this. First, there is a strong connection between
human mobility and many networked phenomena that network
scientists investigate. Just to highlight the example from the previous
sections: one can use the “mobility” of scientists between affiliations
to predict their success41. Alternatively, one can use mobility data to
augment the de-anonymization process of people in social settings42,
or to better predict the spread of infectious diseases43,44,45.
Second, complex networks are themselves useful tools to model
and analyze mobility patterns. For instance, one can create a better
synthetic model of human mobility by using an underlying social
network to create realistic motivations for the simulated agents to
move in space46.
Classically, to predict the number of people moving from area
A to area B, one would use a “gravity model”. This works just like
Newton’s gravity law: the mobility relation between two areas is
directly proportional to how many people live in them (their “mass”)
and inversely proportional to their distance47. In other words, there
can be many people moving between New York and Chicago because
they are huge cities, but Boston might attract more Newyorkers
despite being less populous, simply because it’s closer. The gravity
model is overly simplistic: it’s deterministic, it requires previous
mobility data to fit parameters, it lacks theoretical grounding, and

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
