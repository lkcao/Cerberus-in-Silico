# VIII The Hairball > Network Sampling

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 412-414. Cite as [Atlas/219_network_sampling.md p.N].

<!-- p.412 -->
29
Network Sampling
Sometimes, having a good edge induction or network backboning
technique still doesn’t help you. Sometimes you’re observing a
network directly and it’s just a hairball. In these cases, it’s useful to
make a step back and consider that the act of observation in itself is
not neutral. We decide what to focus on, whether we do it because
of our interests, or simply because of data availability. If we could
zoom out, we would see the structure, as Figure 29.1 shows. When
you’re unable or unwilling to look at the entire network you have to
perform network sampling.
(a)
(b)
Figure 29.1: A representation
of the sampling conundrum.
(a) The sample you’re able to
observe looks like a hairball,
with everything connected with
everything else. (b) Zooming
out to the whole structure
shows a different story, with a
clear community structure we
could not observe due to the
improper sample.
“Network sampling” means to extract from your network a
smaller version of it. This smaller version, the sample, should be
a representative subset of the data. By “representative” we mean that
the property you’re interested in studying should be more or less the
same in the sample as in the network at large. For instance, if you’re
interested in estimating the clustering coefficient, extracting the only
triangle from a large network which otherwise has none wouldn’t be
a good sampling. The sample’s clustering is one, while the network
at large has a clustering approaching to zero. Put it in other words, a
proper network sampling will ensure that the tiny sliver you observe
is carrying the properties of the whole structure you’re interested in.
Sampling can be extremely important also in new emerging scenarios,
as it is fundamental for some types of graph neural networks to be
able to deal with gigantic graphs (Section 45.5).

<!-- p.413 -->
network sampling
413
~330M monthly users
~1.1m per user
~21.78B seconds
~690 years
1 year of 
crawling
Figure 29.2: The gray circle
represents the set of users in
Twitter. Given the platform’s
API constraints, a non-stop
one-year crawl of the Twitter
network would yield the set of
nodes encompassed by the red
circle.
1 Minas Gjoka, Maciej Kurant, Carter T
Butts, and Athina Markopoulou.
Walking in facebook: A case study of
unbiased sampling of osns. In 2010
Proceedings IEEE Infocom, pages 1–9.
Ieee, 2010
2 Minas Gjoka, Maciej Kurant, Carter T
Butts, and Athina Markopoulou.
Practical recommendations on crawling
online social networks. IEEE Journal on
Selected Areas in Communications, 29(9):
1872–1892, 2011
3 Anirban Dasgupta, Ravi Kumar, and
D Sivakumar. Social sampling. In
Proceedings of the 18th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 235–243.
ACM, 2012
4 Neli Blagus, Lovro Šubelj, and Marko
Bajec. Empirical comparison of network
sampling techniques. arXiv preprint
arXiv:1506.02449, 2015
5 Daniel Stutzbach, Reza Rejaie, Nick
Duffield, Subhabrata Sen, and Walter
Willinger. Sampling techniques for
large, dynamic graphs. In Proceedings
IEEE INFOCOM 2006. 25TH IEEE
International Conference on Computer
Communications, pages 1–6. IEEE, 2006
6 Amir H Rasti, Mojtaba Torkjazi, Reza
Rejaie, D Stutzbach, N Duffield, and
W Willinger. Evaluating sampling
techniques for large dynamic graphs.
Univ. Oregon, Tech. Rep. CIS-TR-08, 1,
2008
7 Nesreen K Ahmed, Jennifer Neville,
and Ramana Kompella. Network
sampling: From static to streaming
graphs. ACM Transactions on Knowledge
Discovery from Data (TKDD), 8(2):7, 2014
To put in perspective how bad the problem is, consider Twitter. As
of writing this paragraph, Twitter has more than 300 million active
users. According to its API, it takes a bit more than a minute on
average to fully know the connections of a user. This means that it
takes more than 20 billion seconds to crawl the entirety of Twitter,
or just a bit less than 700 years. If you were to crawl constantly for
one year, you’d get a bit more than 0.1% of Twitter. If you’re a visual
thinker, Figure 29.2 shows a depiction of the fact I just narrated. You
can understand that what ends up in your 0.1% has to be the best
possible representation of the whole, and thus it has to be chosen
carefully.
We already saw some ways to explore a graph: BFS and DFS
(Section 13.1). They are reasonable ways to explore a graph, but their
underlying assumption is that, eventually, they will cover the entire
network. Here we focus on a slightly different perspective. We don’t
want the entire network: we want to prevent biases to creep into our
sample.
We can classify network sampling strategies – in the broadest
terms possible – as induced and topological techniques. These are
the focus of the next sections. What I’m writing is based on review
works on network sampling1,2,3,4. I’m going to mostly focus on
the case in which the sampled network is stable, or it is evolving
too slowly to make any significant difference during the sampling
procedure. There are specialized methods to sample graphs when
this assumption is not true. For instance streaming or evolving
graphs, whose properties might significantly change as you explore
them5,6,7.
Nowadays, you rarely want to sample a large graph that you
fully own. We have enough computing and storing capabilities to

<!-- p.414 -->
414
the atlas for the aspiring network scientist
8 Fred Morstatter, Jürgen Pfeffer, Huan
Liu, and Kathleen M Carley. Is the
sample good enough? comparing data
from twitter’s streaming api with
twitter’s firehose. In Seventh international
AAAI conference on weblogs and social
media, 2013
9 Fred Morstatter, Jürgen Pfeffer, and
Huan Liu. When is it biased?: assessing
the representativeness of twitter’s
streaming api. In Proceedings of the 23rd
international conference on world wide web,
pages 555–556. ACM, 2014
10 Jure Leskovec and Christos Faloutsos.
Sampling from large graphs. In
Proceedings of the 12th ACM SIGKDD
international conference on Knowledge
discovery and data mining, pages 631–636.
ACM, 2006
process humongous structures. The case is different when you rely
on an external data source. Most of the times, such data source will
be a large social media platform. In this scenario, one has to apply
double carefulness. API-based sampling is affected by fundamental
issues. Works in the past have shown that one has to be careful when
working with data sources that potentially yield non-representative
samples of the phenomenon at large8,9.
Note that you are not the only person in the world performing
network sampling. In most cases, you’re going to work with data
that has already been sampled by somebody else and you have no
control over how they extracted that sample from reality. This is true
also if you’re convinced that you are at the data source itself, for
instance the API of the social media platform. But then you should
ask yourself a few questions. Who has decided to use the platform?
Who is active and who is present but inactive? What data does the
provider make available? In such cases, you might need to carefully
consider what you do with the data and/or decide to perform a
network completion process (Section 29.5) – if it is possible at all.
29.1
Induced
Induced sampling works with a guiding principle. You specify a
set of elements that must be in your sample. Then, you collect all
information that is connected to the elements you selected10.
This is related, but not the same thing as, the concept of induced
subgraph, a graph formed from a subset of the vertices of the graph
and all of the edges connecting pairs of vertices in that subset – see
Section 27.4. When performing an induced subgraph, you only focus
on nodes, and you won’t obtain new nodes from your induction
procedure. When performing induced samples, instead, you usually
want to add nodes to your sample as well, besides edges.
Differently from simply making an induced graph, you can do
induced sampling in two ways: by focusing on nodes or by focusing
on edges.
Node Induced
If you focus on nodes, it means that you are specifying the IDs of a
set of nodes that must be in your sample. Then, usually, what you do
is collecting all their immediate neighbors. The issue here is clearly
deciding the best set of node IDs from which to start your sampling.
There are a few alternatives you could consider.
The first, obvious, one is to choose your node IDs completely
at random. Random sampling is a standard procedure in many
