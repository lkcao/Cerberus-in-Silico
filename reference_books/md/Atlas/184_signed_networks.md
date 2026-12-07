# VII Link prediction > For Multilayer Graphs > Signed Networks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 344-349. Cite as [Atlas/184_signed_networks.md p.N].

<!-- p.344 -->
1 Jiliang Tang, Shiyu Chang, Charu
Aggarwal, and Huan Liu. Negative link
prediction in social media. In Proceedings
of the eighth ACM international conference
on web search and data mining, pages
87–96. ACM, 2015b
24
For Multilayer Graphs
Link prediction takes a distinctive new flavor when your input is a
multilayer network. In single layer networks, all you have to do is
asking the question: “who will be the next two people to become
friends with each other?” The question becomes harder and more
interesting in multilayer networks. Here you don’t want to only know
which two people will connect next, but also how. Are they going
to be best buds? Work colleagues? Lovers? Enemies? You see that
this new dimension adds a lot of spice to the problem. You don’t
want to make a friend suggestion on Facebook for two people with
a strong connection prediction if you also knew that the connection
type between the two would be an enmity link – and researchers in
social media studies have looked at this problem1.
Multilayer link prediction is the topic of this chapter. We start
from the simplest case where we have only two layers in the network
with a very precise semantic: link prediction in signed networks (Sec-
tion 24.1). We then move on to the generalized case of an arbitrary
number of layers with no clear semantic relationship with each other
(Section 24.2).
24.1
Signed Networks
Social Balance Theory
There are two reasons why signed networks represent the simplest
case of link prediction when your network has multiple different
types of connections. First, signed networks are a subtype of multi-
layer networks with strong constraints on the edges. You can only
have two edge types: positive and negative. Moreover, these edge
types are exclusive: if you have a positive edge between u and v, you
cannot have also a negative one – unless the network is directed and
the edge direction flows in the opposite way. This reduces the search
space for a link predictor.

<!-- p.345 -->
for multilayer graphs
345
2 Fritz Heider. The psychology of inter-
personal relations. Psychology Press,
2013
3 Tibor Antal, Pavel L Krapivsky, and
Sidney Redner. Dynamics of social
balance on networks. Physical Review E,
72(3):036121, 2005
4 Kai-Yang Chiang, Nagarajan Natara-
jan, Ambuj Tewari, and Inderjit S
Dhillon. Exploiting longer cycles for
link prediction in signed networks. In
Proceedings of the 20th ACM international
conference on Information and knowledge
management, pages 1157–1162. ACM,
2011
5 Frank Harary. On the measurement of
structural balance. Behavioral Science, 4
(4):316–323, 1959
The second reason why signed networks are easier to predict
is because the positive/negative sign of an edge gives it a precise
meaning. We have strong priors as to which structures we can see
in a signed network. These are discussed in what we call “Social
Balance Theory”2,3. According to the theory, positive and negative
relationships are balanced. For instance, if I have two friends, they
are more likely to like each other. On the other hand, if I have an
enemy, I expect my friends to be enemies of them as well.
(a)
(b)
(c)
(d)
Figure 24.1: The four possible
types of triangles when consid-
ering a mutually exclusive pair
of positive (in green) and neg-
ative (in red) relationships. (a)
and (b) are balanced triangles
because they have an odd num-
ber of positive relationships.
(c) and (d) are classically con-
sidered unbalanced, although,
under certain circumstances, (c)
can be considered a balanced or
neutral configuration.
Social balance theory looks predominantly at triangles – although
there are ways to look at longer cycles4. It divides them in two
classes: balanced and unbalanced, see Figure 24.1. Balanced triangles
can be understood with common sense: the friend of my friend
is my friend, the enemy of my friend is my enemy. Unbalanced
triangles are relationships that we expect to change in the future. In
fact, the prediction is that balanced triangles are overexpressed in
real networks over our expectation – and unbalanced triangles are
underexpressed –, and that is generally observed.
One note about the all-negative triangle (Figure 24.1(c)): in some
views it is not considered unbalanced, and it is in fact more com-
monly found in real networks than the other unbalanced triangle
(Figure 24.1(d)). A typical case of balanced all-negative triangle is
campanilism in Tuscany: the worst enemy of a person from Pisa is
a person from Livorno. The second worst enemy for both of them is
a person from Lucca. And people from Lucca hate indiscriminately
both Pisa and Livorno. And this has gone on for centuries. Pretty
balanced.
You can calculate a summary statistics telling how much, on av-
erage, your whole network is balanced. There are many ways to do
this, but I think the most popular one is called frustration5. In frustra-
tion, you count the number of edges whose removal – or negation –
would result in a perfectly balanced network. You can normalize this
over the total number of edges in the network. Figure 24.2 shows an
example network with two unbalanced triangles: (3, 4, 5) and (4, 5, 6).
Both triangles would turn balanced if we were to flip the sign of edge
(4, 5) – or, alternatively, frustration would dissipate if we were to
remove the edge altogether. Thus, the frustration of this graph is 1/9,
since it contains 9 edges.

<!-- p.346 -->
346
the atlas for the aspiring network scientist
5
4
1
2
6
3
Figure 24.2: A graph with two
unbalanced triangles, the ones
including edge (4, 5).
6 Samin Aref and Mark C Wilson.
Balance and frustration in signed
networks. Journal of Complex Networks, 7
(2):163–189, 2019
7 Francesco Belardo. Balancedness
and the least eigenvalue of laplacian of
signed graphs. Linear Algebra and its
Applications, 446:133–147, 2014
Frustration is a bit computational complex to calculate, but there
are heuristics you can use to speed up your calculations6. One rel-
atively simple check you can do to figure out whether your signed
network is balanced is by looking at the smallest eigenvector of its
signed Laplacian – I told you how to calculate the signed Laplacian
in Section 8.4. The smallest eigenvector of a balanced graph will be
zero. If your signed graph is not balanced, the smallest eigenvector
of its signed Laplacian will be higher than zero. In fact, how much
higher than zero it is puts an upper bound to the frustration value7 –
that is to say, frustration can only be lower than or equal to the small-
est eigenvector of the signed Laplacian. Figure 24.3 shows you an
example of balanced and an example of unbalanced graph with their
eigenvectors.
5
4
1
2
6
3
(a)
5
4
1
2
6
3
(b)
Figure 24.3: From top to bot-
tom: signed graph, its signed
Laplacian, the sorted eigenval-
ues of the signed Laplacian. (a)
Unbalanced graph. (b) Balanced
graph.
This relates to link prediction when we consider evolving signed
networks. If we find a configuration with three nodes connected
by two positive edges, it is overwhelmingly more likely that, in the
future, the triangle will close with a positive relationship (Figure
24.1(a)) rather than with a negative one (Figure 24.1(d)). On the other
hand, if we find a positive and a negative relationship, we expect the

<!-- p.347 -->
for multilayer graphs
347
8 Jure Leskovec, Daniel Huttenlocher,
and Jon Kleinberg. Signed networks
in social media. In Proceedings of the
SIGCHI conference on human factors in
computing systems, pages 1361–1370.
ACM, 2010a
triangle to close with a negative edge (Figure 24.1(b)). The case with
an initial condition of two negative edges is more difficult to close,
but we prefer to close it with a positive edge (Figure 24.1(b)) than
with a negative one (Figure 24.1(c)).
So you see that you can perform signed link prediction by first
predicting the pair of nodes that will connect, calculating a score(u, v)
with any of the methods presented in the previous chapter. Then you
will decide the sign of the link, by using social balance theory.
Social Status Theory
There is a competing theory to social balance, which is the status
theory8. This arises from a different interpretation of the sign. A
positive sign in a social setting might mean that the user originating
the link feels to be lower status than – and thus giving social credit
to – whomever receives the link. Conversely, a negative link is a way
for a higher status node to shoot down a lower status one. Note that
here we started talking about the direction of an edge, meaning that
we have more than four types of triangles. In fact, we have 32.
v
u
z
(a)
v
z
u
(b)
z
v
u
(c)
u
v
z
(d)
v
z
u
(e)
u
v
z
(f)
u
v
z
(g)
z
v
u
(h)
v
z
u
(i)
u
v
z
(j)
v
u
z
(k)
v
z
u
(l)
v
u
z
(m)
v
z
u
(n)
z
v
u
(o)
u
v
z
(p)
Figure 24.4: The 16 templates
of directed signed triangles
in social status networks. The
color of the edge determines
its status: green = positive, red
= negative, blue = the edge we
are trying to predict – can be
either positive or negative.
Figure 24.4 shows the 16 main configurations of these triangles.
The closing edge connecting u to v can be either positive or negative,
generating 32 final possible configurations. Status theory generates
predictions that are more sophisticated and – sometimes – less imme-
diately obvious. Some cases are easy to parse. For instance, consider

<!-- p.348 -->
348
the atlas for the aspiring network scientist
9 Giacomo Bachi, Michele Coscia, Anna
Monreale, and Fosca Giannotti. Clas-
sifying trust/distrust relationships in
online social networks. In 2012 Inter-
national Conference on Privacy, Security,
Risk and Trust and 2012 International
Confernece on Social Computing, pages
552–557. IEEE, 2012
Figure 24.4(a). The objective is to predict the sign of the (u, v) edge.
In the example, u endorses z as higher status. z endorses v. If v is on
a higher level than z, and z is on a higher level than u, then it’s easy
to see how v is also on a higher level than u. Thus the edge will be
of a positive sign. In fact, this specific configuration is grossly over
represented in real world data.
The situation is not as obvious for other triangles. For instance,
the one in Figure 24.4(i). Here we have the z node endorsing both u
and v. We don’t really know anything about their relative level, only
that they are both on a higher standing with respect to z. The paper
presenting the theory makes a subtle case. The edge connecting u to
v is more likely to be positive than the generative baseline on u, but
less likely to be positive than the receiving baseline of v. So, suppose
that 50% of edges originating from u are positive, while 80% of the
links v receives are positive. The presence of a triangle like the one in
Figure 24.4(i) would tell us that the probability of connecting u to v
with a positive link is higher than 50%, but lower than 80%.
Given this sophistication, and the fact that social status works with
more information than social balance – namely the edge’s direction
–, it is no wonder that there are cases in which social status vastly
outperforms social balance. For instance, the original authors apply
social status to a network of votes in Wikipedia. Here the nodes
are users, who are connected during voting sessions to elect a new
admin. The admin receives the links, positive if the originating
user voted in favor, negative if they voted against. Triangles in this
network connect with the patterns predicted by social status theory.
Atheoretical Sign Prediction
Of course, calling onto us the powers we unlocked in Section 23.6,
we can apply a strategy similar to GERM to extract graph association
rules also in this scenario9. Figure 24.5 shows two possible associa-
tion rules extracted from two different datasets. Looking at the figure,
two advantages for this strategy emerge.
First, using a variation of GERM we free ourselves from the
tyranny of the triangles. We can look at an arbitrary set of rules,
not necessarily involving three nodes and triadic closure, which may
not apply for all networks.
Second, what social balance and status have in common is that
they will make the same prediction no matter the network you’re
going to have as input. They establish universal laws that might
apply in general, but overlook specific laws that might apply for
the phenomenon we’re observing right now. For instance, voting in
Wikipedia might be very different from trusting someone’s opinion in

<!-- p.349 -->
for multilayer graphs
349
Figure 24.5: Two possible graph
association rules extracted from
a directed signed network.
a product review database. Consider the rule on the right in Figure
24.5. That is a voting pattern in Wikipedia. It makes sense from a
social status point of view: the node receiving the last negative link
should expect to receive it, because it already received one, so it
received a signal of being of low status.
But that rule makes little sense when moving to the scenario of
trusting reviews. What the negative link means here is that the origi-
nator of the edge doesn’t trust the recipient of the edge. However, we
already know that the node originating the last link disagrees with
the bottom two nodes, who trust each other. So we would expect it
to trust – to send a positive rather than a negative link – to the node
in the top right. In fact, while the pattern is widely popular in the
Wikipedia network, it doesn’t appear in the social review dataset.
24.2
Generalized Multilayer Link Prediction
So far we have only considered the case of two possible edge types.
Moreover, these two types have a clear semantic: one type is positive,
the other is negative. Both assumptions make the link prediction
problem easier: there are few degrees of freedom and we move in
a space constrained by strong priors. It is now time to drop these
assumptions and face the full problem of multilayer link prediction
as the big boys we are.
Generalized multilayer link prediction is the task of estimating
the likelihood of observing a new link in the network, given the
two nodes we want to connect and the layer we want to connect
them through. Nodes u and v might be very likely to connect in the
immediate future, but they might do so in any, some, or even just a
single layer. Thus, we extend our score function to take the layer as
an input: from score(u, v) to score(u, v, l).
Layer Independence
As you might expect, there are tons of ways to face this problem.
The most trivial way to go about it is to apply any of the single layer
