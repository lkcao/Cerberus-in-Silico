# XIV Useful Resources > Network Science Applications > Anonymity in the Age of Social Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 759-760. Cite as [Atlas/397_anonymity_in_the_age_of_social_networks.md p.N].

<!-- p.759 -->
network science applications
759
u
(a)
v
u
(b)
Figure 52.2: An explanation
of non-linear node addition
contribution. The node color
encodes the reachability of a
node from u: red = unreachable,
green = reachable.
7 Hyejin Youn, Deborah Strumsky,
Luis MA Bettencourt, and José Lobo.
Invention as a combinatorial process:
evidence from us patents. Journal of The
Royal Society Interface, 12(106):20150272,
2015
8 Lars Backstrom, Cynthia Dwork,
and Jon Kleinberg. Wherefore art
thou r3579x?: anonymized social net-
works, hidden patterns, and structural
steganography. In Proceedings of the 16th
international conference on World Wide
Web, pages 181–190. ACM, 2007
9 Latanya Sweeney. k-anonymity: A
model for protecting privacy. Interna-
tional Journal of Uncertainty, Fuzziness
and Knowledge-Based Systems, 10(05):
557–570, 2002
10 Shirin Nilizadeh, Apu Kapadia, and
Yong-Yeol Ahn. Community-enhanced
de-anonymization of online social
networks. In Proceedings of the 2014
acm sigsac conference on computer and
communications security, pages 537–548,
2014
11 Elena Zheleva and Lise Getoor. To join
or not to join: the illusion of privacy in
social networks with mixed public and
private user profiles. In Proceedings of
the 18th international conference on World
wide web, pages 531–540, 2009
12 David Garcia. Leaking privacy
and shadow profiles in online social
networks. Science advances, 3(8):e1701172,
2017
new factor you can use and recombine with all the factors that were
already present so far. This is easy to see especially in patents data7.
Every time someone makes a new invention, that new invention
can be combined with all the previous inventions to create a new
one, and so on at infinity. Thus, the knowledge added by a new
invention potentially multiplies itself with the previously accumulated
knowledge, rather than just adding to it.
52.2
Anonymity in the Age of Social Networks
We live in troubling times when it comes to our privacy. Large or-
ganizations have an interest in gathering information about each
individual, whether they do it for surveillance – as highlighted by
Snowden’s leaks –, or for profit – Facebook tracking is ubiquitous,
but by no mean the exception in the private sector. The problem
is that the simple usage of technology spreads an uncontrollable
amount of information about us: the simple sequences of queries
you ask a search engine might be enough to identify you8, and the
combination of few elementary demographic pieces of data can
de-anonymize 80% of people9.
If that worries you, consider that queries and demographics are
simple unconnected data. When you talk about interconnected
information, the problem is much worse. Consider what you see
in Figure 52.3. The node 1 in the center of this network might be
you. If an attacker has identified some of your connections, they
can say a lot about you10: the only node in this network that has
exactly {2, 3, 4, 5} as the set of their friends. They might not be able to
know your name, but under the assumption of homophily (Chapter
30) they could infer what you like, your sexual orientation, and
maybe even health issues. This is not solved by making your profile
private11. Even not having a profile at all on social media won’t make
you safe: a platform can create a shadow profile of you12.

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
