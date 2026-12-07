# XIV Useful Resources > Network Science Applications > Science of Science and of Success

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 761-763. Cite as [Atlas/399_science_of_science_and_of_success.md p.N].

<!-- p.761 -->
network science applications
761
21 Danielle S Bassett and Edward T
Bullmore. Human brain networks in
health and disease. Current opinion in
neurology, 22(4):340, 2009
22 Danielle S Bassett, Nicholas F Wymbs,
Mason A Porter, Peter J Mucha, Jean M
Carlson, and Scott T Grafton. Dynamic
reconfiguration of human brain net-
works during learning. Proceedings of
the National Academy of Sciences, 108(18):
7641–7646, 2011
23 According to the brain.
24 Richard F Betzel and Danielle S
Bassett. Multi-scale brain networks.
Neuroimage, 160:73–83, 2017
25 Paolo Bonifazi, Miri Goldin, Michel A
Picardo, Isabel Jorquera, A Cattani,
Gregory Bianconi, Alfonso Represa,
Yehezkel Ben-Ari, and Rosa Cossart.
Gabaergic hub neurons orchestrate
synchrony in developing hippocampal
networks. Science, 326(5958):1419–1424,
2009
26 Manlio De Domenico. Multilayer
modeling and analysis of human brain
networks. Giga Science, 6(5):gix004, 2017
27 According to scientists.
and unhealthy individuals, because network analysis should be
able to easily allow the identification of significant differences in
the structures21. For instance, as Figure 52.4 shows, a simple edge
betweenness centrality analysis could identify the overload on some
synapses caused by structural differences.
(a)
(b)
Figure 52.4: The comparison
between (a) a healthy brain and
(b) an unhealthy brain. Nodes
are neurons, edges are synapses
and their thickness is propor-
tional to their edge betweenness
centrality.
There have been many studies of the human brain before the
Human Connectome started. For instance, researchers have studied
the effect of learning on the connections between brain areas22.
The reason why the Human Connectome is so revolutionary is the
granularity of the data. Most brain network studies look at brain
activity patterns: the high level difference in electrical potential of
brain areas. In this case, the nodes are not individual neurons, but
larger modules of the brain.
To be clear, one does not exclude the value of the other. In fact, the
brain is an extremely complex organ: it is the most important organ
of your body23. This means that it operates at multiple scales24, in
a hierarchical fashion: neurons are part of modules25, and there are
modules of modules, and so on – check out Chapters 33 and 37 for
a few refreshers on hierarchies. In fact, one of the most appropriate
models of the brain is multilayer networks26.
52.4
Science of Science and of Success
Unsurprisingly, one of the things that interests scientists the most
is... scientists. Network scientists are no exception to this rule. There
is a large and healthy literature in analyzing networks of scientists.
We already saw many examples of two types of science networks:
co-authorship networks, where scientists are connected to each other
if they collaborate on the same paper/project; and citation networks,
connecting papers if one cites another.
The two can be combined to try and gather a general picture of
how science gets done. Science is one of the most important human
activities27, because we rely on it to develop new and better ways to
improve our everyday life. It’s better to understand how it works, so
that we can do it better. This is fundamentally the mission statement

<!-- p.762 -->
762
the atlas for the aspiring network scientist
28 Albert-László Barabási, Chaoming
Song, and Dashun Wang. Publishing:
Handful of papers dominates citation.
Nature, 491(7422):40, 2012
29 Dashun Wang, Chaoming Song, and
Albert-László Barabási. Quantifying
long-term scientific impact. Science, 342
(6154):127–132, 2013
30 Santo Fortunato, Carl T Bergstrom,
Katy Börner, James A Evans, Dirk
Helbing, Staša Milojevi´c, Alexander M
Petersen, Filippo Radicchi, Roberta
Sinatra, Brian Uzzi, et al. Science of
science. Science, 359(6379):eaao0185, 2018
31 Roberta Sinatra, Dashun Wang,
Pierre Deville, Chaoming Song, and
Albert-László Barabási. Quantifying the
evolution of individual scientific impact.
Science, 354(6312):aaf5239, 2016
32 Samuel P Fraiberger, Roberta Sinatra,
Magnus Resch, Christoph Riedl, and
Albert-László Barabási. Quantifying
reputation and success in art. Science,
362(6416):825–829, 2018
33 Lu Liu, Yang Wang, Roberta Sinatra,
C Lee Giles, Chaoming Song, and
Dashun Wang. Hot streaks in artistic,
cultural, and scientific careers. Nature,
559(7714):396, 2018a
34 Burcu Yucesoy and Albert-László
Barabási. Untangling performance from
success. EPJ Data Science, 5(1):17, 2016
of the science of science field28,29,30, kickstarted by network scientists
and making extensive use of network analysis tools.
One of the most peculiar findings is that the occurrence of the
highest impact work of a scientist’s career will happen at a random
point in time31. In other words, there is no way to predict which of
your papers will earn you a Nobel prize: it could be your first, it
could be your last, or any in between. This is bad news if we want
to predict the success of some research, but it’s great news for me.
The fact that I haven’t come even close to making a groundbreaking
discovery doesn’t mean it won’t happen eventually. I simply won’t
see coming if it does (it won’t).
Figure 52.5 shows an example of this concept. In both cases, the
breakout paper arrived early, but there is no pattern in how citations
come. Moreover, the red scientist (Figure 52.5(a)) is a better scientist
on average than the blue one (Figure 52.5(b)), having 23.5 citations
per paper against blue’s 16.2. They’re also more productive (24
vs 18 papers). And yet, it is the blue scientists who published the
best paper – with 223 citations, while red’s best paper only has 115
citations. Life is unfair this way.
100
101
102
103
 0
 5
 10
 15
 20
 25
 30
 35
# Citations
Year
(a)
100
101
102
103
 0
 5
 10
 15
 20
 25
 30
 35
# Citations
Year
(b)
Figure 52.5: Two examples of
career paths of scientists, show-
ing the number of citations
(y axis) gathered from papers
published in a given year (x
axis).
Science of science ended up being a specialized niche of the more
broad field of the science of success: the systematic investigation
of the gap between one’s performance and their success32,33. It is
not always the best work of a person that ends up being the most
successful. For instance, the Mona Lisa, the most famous painting
of the world, is a masterpiece from one of the greatest intellectuals
of all time – Leonardo da Vinci – but, among its other breathtaking
creations, it is rather unremarkable. So unremarkable, in fact, that
it was completely ignored and not even exposed until interest in it
exploded after its theft.
This disconnect between performance and success is not an ex-
clusive domain of art. It is a much more universal phenomenon.
Another studied example is tennis34: it is not necessarily the tennis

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
