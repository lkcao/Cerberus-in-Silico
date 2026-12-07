# XIV Useful Resources > Network Science Applications > Human Connectome

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 760-761. Cite as [Atlas/398_human_connectome.md p.N].

<!-- p.760 -->
760
the atlas for the aspiring network scientist
4
2
3
5
1
Figure 52.3: A network in
which I label the identified
nodes.
13 Arvind Narayanan and Vitaly
Shmatikov. De-anonymizing social
networks. In 2009 30th IEEE symposium
on security and privacy, pages 173–187.
IEEE, 2009
14 Kun Liu and Evimaria Terzi. Towards
identity anonymization on graphs. In
Proceedings of the 2008 ACM SIGMOD
international conference on Management of
data, pages 93–106, 2008
15 Elena Zheleva and Lise Getoor.
Preserving the privacy of sensitive rela-
tionships in graph data. In International
Workshop on Privacy, Security, and Trust
in KDD, pages 153–171. Springer, 2007
16 JW Scannell, GAPC Burns, CC Hilge-
tag, MA O’Neil, and Malcolm P Young.
The connectional organization of the
cortico-thalamic system of the cat.
Cerebral Cortex, 9(3):277–299, 1999
17 Quanxin Wang, Olaf Sporns, and
Andreas Burkhalter. Network analysis
of corticocortical connections reveals
ventral and dorsal processing streams
in mouse visual cortex. Journal of
Neuroscience, 32(13):4386–4399, 2012b
18 Siming Li, Christopher M Armstrong,
Nicolas Bertin, Hui Ge, Stuart Milstein,
Mike Boxem, Pierre-Olivier Vidalain,
Jing-Dong J Han, Alban Chesneau,
Tong Hao, et al. A map of the inter-
actome network of the metazoan c.
elegans. Science, 303(5657):540–543, 2004
19 Olaf Sporns, Giulio Tononi, and Rolf
Kötter. The human connectome: a
structural description of the human
brain. PLoS computational biology, 1(4),
2005
20 Ed Bullmore and Olaf Sporns. Com-
plex brain networks: graph theoretical
analysis of structural and functional
systems. Nature reviews neuroscience, 10
(3):186–198, 2009
De-anonymizing social networks13 is feasible, under a wide array
of different scenarios – whether the attacker is a government agency,
a marketing campaign, or an individual stalker. This is usually done
by creating a certain amount of auxiliary information that can then
be used to recursively de-anonymize more and more nodes in the
network. Counter-measures usually adopt the k-anonymity style:
making sure that no individual can be identified by obfuscating
enough data to make at least k −1 other individuals identical to her in
some respect. For instance, a network is k-degree anonymous if there
are at least k nodes with any given degree value14.
Sometimes, the focus is preventing the disclosure of information
about a relationship, i.e. to combat link re-identification15. You might
not want Facebook to know you are friend with someone, which
they could do by performing some relatively trivial link prediction
– see Part VII. In those cases, you might want to hide some of your
relationships, and/or add a few fake connections, to throw off the
score function of the link you want to hide.
52.3
Human Connectome
Quite likely, the most famous and studied network in human history
is the brain. We have been studying neural networks of many ani-
mals, due to their limited size and ease of analysis: cats16, mices17,
and, of course, the superstar C. Elegans worm18. However, most of
this is done with the big prize as the ultimate objective: the human
brain. You might have heard of the Human Connectome Project. Pro-
posed in 200519, its objective was to create a low-level network map
of the human brain: a network where nodes are individual neurons
and connections are the synapses between them.
The idea was that applying all the network science artillery to
such a network would help us understanding better how our brains
work20 – or don’t, sometimes. In fact, one of the major lines of re-
search is comparing the brain connection patterns between healthy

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
