# XII Holistic Network Analysis > Node Vector Distance > Graph Fourier Transform

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 692-693. Cite as [Atlas/363_graph_fourier_transform.md p.N].

<!-- p.692 -->
692
the atlas for the aspiring network scientist
39 Minghua Liu, Hang Ma, Jiaoyang
Li, and Sven Koenig. Task and path
planning for multi-agent pickup and
delivery. In Int Conf on Autonomous
Agents and MultiAgent Systems, pages
1152–1160. IFAAMAS, 2019
40 Torrence D Parsons. Pursuit-evasion
in a graph. In Theory and applications of
graphs, pages 426–441. Springer, 1978
41 Saeed Akhoondian Amiri, Lukasz
Kaiser, Stephan Kreutzer, Roman Rabi-
novich, and Sebastian Siebertz. Graph
searching games and width measures
for directed graphs. In LIPIcs-Leibniz
International Proceedings in Informatics,
volume 30. Schloss Dagstuhl-Leibniz-
Zentrum fuer Informatik, 2015
42 Brian Alspach. Searching and
sweeping graphs: a brief survey. Le
matematiche, 59(1, 2):5–37, 2006
43 Fedor V Fomin and Dimitrios M
Thilikos. An annotated bibliography on
guaranteed graph searching. Theoretical
computer science, 399(3):236–245, 2008
44 Flaminia L Luccio. Intruder capture
in sierpinski graphs. In FUN, pages
249–261. Springer, 2007
45 Victor Gabriel Lopez Mejia, Frank L
Lewis, Yan Wan, Edgar N Sanchez,
and Lingling Fan. Solutions for
multiagent pursuit-evasion games on
communication graphs: Finite-time
capture and asymptotic behaviors. IEEE
Transactions on Automatic Control, 2019
46 Nicholas M Stiffler and Jason M
O’Kane. Pursuit-evasion with fixed
beams. In 2016 IEEE International
Conference on Robotics and Automation
(ICRA), pages 4251–4258. IEEE, 2016
47 David K Hammond, Pierre Van-
dergheynst, and Rémi Gribonval.
Wavelets on graphs via spectral graph
theory. Applied and Computational
Harmonic Analysis, 30(2):129–150, 2011
48 David I Shuman, Benjamin Ricaud,
and Pierre Vandergheynst. Vertex-
frequency analysis on graphs. Applied
and Computational Harmonic Analysis, 40
(2):260–291, 2016
49 Patric Hagmann, Leila Cammoun,
Xavier Gigandet, Reto Meuli, Christo-
pher J Honey, Van J Wedeen, and Olaf
Sporns. Mapping the structural core of
human cerebral cortex. PLoS biology, 6(7):
e159, 2008
50 Aliaksei Sandryhaila and Jose MF
Moura. Discrete signal processing on
graphs: Frequency analysis. IEEE Trans.
Signal Processing, 62(12):3042–3054, 2014
47.4
Graph Fourier Transform
There are other ways to solve the node vector distance problem in
networks that do not start either from shortest paths nor from a
generalization of Euclidean distances. They are generally linked to
the spectrum of the graph, since the spectrum can be used to describe
diffusion processes on the network, and the node vector distance is a
type of diffusion process.
In the signal processing literature, a common scenario is one
where the analyst has a battery of sensors, whose readings are corre-
lated with each other. In order to extract the actual signal ˆs from the
noisy and correlated signal data s, these relationships between sensor
outputs have to be taken into account. The relationships can be mod-
eled with a network G connecting related sensors. Then, the outputs
are smoothed using the Graph Fourier Transform ˆs = ΦTs47,48.
I explained what the Graph Fourier Transform is in Section 44.4.
For the purposes of this section, suppose that our signal – the vector
assigning each node to a value – is p. Then the corrected signal is
equal to: bp = ΦTp – remember that Φ is the matrix of L’s eigen-
vectors. With this transformation, bp tells us how much each of the
eigenvectors contributes to p. In other words, we are changing our
representation from the “spatial nodes” (p) to the “frequency modes”
(bp). We can now weight the modes so that we take into account the
topology of the graph. This is usually achieved by filtering the signal
in the spectral domain, multiplying it with the diagonal matrix of the
Laplacian’s eigenvectors Λ.
Once we apply this transformation to both p and q, we have
encoded G’s topology in the vectors. The Euclidean distance between
them is the node vector distance that we are looking for:
δp,q,G = Euclidean(pΛΦT, qΛΦT).
Note that this is not one, but a family of measures. One could
replace the Euclidean distance with any other off-the-shelf measure
(cosine, correlation, etc) to estimate the distance between the filtered
p and q, because they already contain G’s topology in their values.
These approaches can be used to establish the distance between
two different signals on a graph. However, this is but one of the ap-
plications of graph signal processing. Other scenarios include signal
cleaning49, frequency analysis50, sampling51, interpolation52, and
trend filtering53, to cite a few. This also means that the transforma-
tion proposed here might not be the optimal one, and it is for sure
not the only one.

<!-- p.693 -->
node vector distance
693
51 Aamir Anis, Akshay Gadde, and
Antonio Ortega. Towards a sampling
theorem for signals on arbitrary graphs.
In Acoustics, Speech and Signal Processing
(ICASSP), 2014 IEEE International
Conference on, pages 3864–3868. IEEE,
2014
52 Sunil K Narang, Akshay Gadde,
Eduard Sanou, and Antonio Ortega.
Localized iterative methods for interpo-
lation in graph structured data. In Global
Conference on Signal and Information
Processing (GlobalSIP), 2013 IEEE, pages
491–494. IEEE, 2013
53 Yu-Xiang Wang, James Sharpnack,
Alex Smola, and Ryan J Tibshirani.
Trend filtering on graphs. Journal of
Machine Learning Research, 17(105):1–41,
2016b
54 Karel Devriendt, Samuel Martin-
Gutierrez, and Renaud Lambiotte.
Variance and covariance of distributions
on graphs. SIAM Review, 64(2):343–359,
2022
47.5
Statistics on a Network Space
While reading this chapter, you might have been wondering some-
thing. If we have defined an analogue to the Euclidean distance when
the network represents the space in which our observations live,
can we do the same thing for other statistical measures? The answer
turns out to be yes. I know of two works in this direction. One rede-
fines the concept of variance for node vectors, while the other works
with a generalization of normalized co-variance – also known as the
Pearson linear correlation.
Network Variance
We introduced the concept of variance all the way back in Section 3.1.
We said it quantifies how much we expect any random observation to
differ from the average (squared). One way to write this formula is54:
var(x) = 1
2 ∑
u,v
xuxvd2
uv,
assuming u and v are all possible pairs of observations in our
distribution x – and so xu is the value of x for observation u. Here,
duv is the Euclidean distance between observations u and v. But what
if u and v are nodes in a graph G? Then their distance should not be
the Euclidean distance, but a graph distance. So, if for duv we take a
graph distance, we have just defined a notion of network variance.
Luckily, it is very easy to define a graph distance: duv could simply
be the shortest path between u and v. A better option, though, is
to use the effective resistance between the two nodes (Section 11.4).
This is because the effective resistance is a proper metric and it uses
random walks rather than shortest paths. The latter is desirable,
because it makes effective resistance less sensitive to small changes
in the structure – such as the addition or the removal of an edge –
which can dramatically change the shortest path distance.
(a) var(x) = 2.92
(b) var(x) = 0.08
Figure 47.12: Two different
attributes on the same network.
The darker the node, the higher
the value on that node for a
given attribute.
Figure 47.12 shows an example, which should help you have a
visual understanding of what it means to calculate a network vari-
ance. We have the same graph, but two different variables defined
on its nodes. Intuitively, the variable I show in Figure 47.12(a) has
