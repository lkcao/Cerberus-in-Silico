# III Simple Properties > Random Walks > Non-Backtracking Random Walks

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 167-169. Cite as [Atlas/084_non_backtracking_random_walks.md p.N].

<!-- p.167 -->
random walks
167
2
8
9
1
3
4
5
7
6
Figure 11.3: The result when
calculating the stationary dis-
tribution for an unconnected
graph.
1 Prabhaker Mateti and Narsingh Deo.
On algorithms for enumerating all
circuits of a graph. SIAM Journal on
Computing, 5(1):90–99, 1976
2 Frank Harary. Graphs and matrices.
SIAM Review, 9(1):83–90, 1967
3 Jørn Vatn. Finding minimal cut sets
in a fault tree. Reliability Engineering &
System Safety, 36(1):59–62, 1992
4 Mark EJ Newman. Modularity and
community structure in networks.
Proceedings of the national academy of
sciences, 103(23):8577–8582, 2006b
effectively telling you something about two different networks: one
made by the first component, and the other composed by the second
one.
This makes it clear why the eigenvector contains zeros for the
entries corresponding to the nodes that are not part of the connected
component we’re looking at. The eigenvector contains the probability
of ending up in a node after a random walk of infinite length. The
probability of ending up in those nodes via a random walk – no
matter how long – is zero, because there is no edge that you can use.
11.2
Non-Backtracking Random Walks
This is a good place to mention that there is an almost infinite num-
ber of different matrix representations you can build for a graph.
Each of those representations are useful to describe some sort of
process on the graph. Since we’re in the random walk section, I
will mention another useful matrix representing random walks: the
non-backtracking matrix. However, be aware that this is only one
arbitrary choice about the many possible, you can have: cycle ma-
trices1,2, cut-set matrices3, path and distance matrices, modularity
matrices4, to name a few.
So what’s a non-backtracking matrix? As the name suggests,
it’s a matrix describing non-backtracking walks. A walk is non-
backtracking when we forbid the walker to re-use the same edge
twice in a row in its walk. Figure 11.4 shows an example.
If we want to represent such a process with a matrix, we need
to build it quite differently from an adjacency matrix. Rather than
No backtracking!
Figure 11.4: A non-backtracking
random walk. The green arrows
show the state transitions.

<!-- p.168 -->
168
the atlas for the aspiring network scientist
5 Ki-ichiro Hashimoto. Zeta functions
of finite graphs and representations of
p-adic groups. In Automorphic forms
and geometry of arithmetic varieties, pages
211–280. Elsevier, 1989
6 Travis Martin, Xiao Zhang, and
Mark EJ Newman. Localization and
centrality in networks. Physical review E,
90(5):052808, 2014
7 Florent Krzakala, Cristopher Moore,
Elchanan Mossel, Joe Neeman, Allan
Sly, Lenka Zdeborová, and Pan Zhang.
Spectral redemption in clustering sparse
networks. Proceedings of the National
Academy of Sciences, 110(52):20935–20940,
2013
8 Brian Karrer, Mark EJ Newman, and
Lenka Zdeborová. Percolation on sparse
networks. Physical review letters, 113(20):
208702, 2014
having a row and a column per node, we instead have two rows and
columns per edge5 – or one row/column per edge direction if we
have a directed graph, meaning that we treat an undirected graph
as a directed one with perfect reciprocity. Each cell contains a one if
we can use the edge direction for our non-backtracking walk, zero
otherwise. Formally:
NBuv,vz =



1
if u̸ = z
0
otherwise.
So you see what’s going on here: we can only transition to node
z from v only if we got into v via u and u is not the same node as z.
If you’re a graphical thinker, Figure 11.5 might help you. The non
backtracking matrix is not symmetric: if you go from red to blue (first
column) you can go from blue to purple (first column, seventh row
equals to 1). But if you go from blue to purple (seventh column) you
cannot go from red to blue (seventh column, first row equals to 0).
This breaks the symmetry.
0 0
0 0
0 0
0 0
0 0
0 0
0 0
0 0
0 0
0 0
1
1
0
0
0
0
0
0
0
0
1
0
1
0
0
0
0
0
0
0
0
0
1
0
1
0
1
0
0
0
0
0
0
0
0
0
0
1
1
0
1
0
1
0
0
0
0
0
0
0
0
0
0
1
1
0
0
1
0
0
0
0
0
0
0
0
0
0
0
1
1
0
0
0
0
1
0
0
0
0
Figure 11.5: A non-backtracking
matrix.
As the figure shows, the non backtracking matrix has zero on
the block diagonal, because the block diagonal contains all edges
to themselves. Thus, a one in the diagonal is exactly a backtracking
move: you used the u, v edge to get to v and then you use it again to
get to u. Naughty backtracking walker!
On the other hand, if we go to the blue node from the red node,
the only legal move is to go to the purple node. If we did the oppo-
site move, from blue to red, we could reach either the green or the
purple node. Using these rules, you can figure out each entry in the
matrix. Of course, you can have a directed non-backtracking matrix,
in which you need to respect the direction of the edge as well.
Non-backtracking matrices are useful for a bunch of applications:
fixing eigenvector centrality degeneration6 (Section 14.4); helping
with community detection7 (Part X); describing percolation pro-
cesses8 (Chapter 22); and even helping with counting motifs in

<!-- p.169 -->
random walks
169
9 Leo Torres, Pablo Suárez-Serrato, and
Tina Eliassi-Rad. Non-backtracking
cycles: length spectrum theory and
graph mining applications. Applied
Network Science, 4(1):41, 2019
10 László Lovász et al. Random walks on
graphs: A survey. Combinatorics, Paul
erdos is eighty, 2(1):1–46, 1993
11 So, here we go. The main formula
can be rewritten in matrix form: H =
J + AH −F, with J being the matrix of
ones, and A the stochastic adjacency.
What’s that F, though? It’s a diagonal
matrix we have to remove from H
because, by definition, the diagonal
of H must be zero: the hitting time of
the origin from the origin is zero, it
is not the time it takes for a random
walker to go somewhere and coming
back, which is what you’d get if you
didn’t take F out. So did we just make
it worse by adding something more
we don’t know? Actually, we can
derive F. Let’s rewrite the equation as
F = J + AH −H. Let’s multiply the
stationary distribution to both sides:
Fπ = Jπ + H(A −I)π (I grouped
the H terms). Note that Aπ = π by
definition of a stationary distribution
and that Iπ = π by definition of an
identity matrix. So the whole H(A −I)π
term disappears, leaving Fπ = Jπ.
Again by definition of π, a matrix of
ones times π equals the scalar one,
giving us Fπ = 1. So F is a diagonal
matrix with 1/πu = 2|E|/ku on
its uth diagonal entry. We use D to
specify the diagonal matrix with the
degree on the diagonal, giving us the
equation H(I −A) = J −2|E|D−1.
So we can derive H easily now, right?
Ahahah. Wrong. (I −A) is singular,
thus non-invertible: you can’t calculate
(I −A)−1. So we need to multiply the
left and the right side by something
that will make (I −A) disappear.
That something is the special matrix
Z = (I −A + A∞)−1. This gives us
H = (I −A + A∞)−1(J −2|E|D−1).
To cut a long story short, we can
decompose A using its eigenvectors,
obtaining the formula in the main
text. It took me one day to write this
footnote. I’m not paid nearly enough
for this.
graphs9 (Chapter 41).
11.3
Hitting Time
The stationary distribution allows you to calculate the probability
of visiting a node given an infinite length random walk. Another
important thing you might be interested in discovering is how long
you have to wait before a node gets visited by a random walker. Of
course you have an intuition: if it is very likely to visit the node –
high value in the stationary distribution – then probably it won’t take
long before we “hit” that node. But the two quantities, probability
and average hitting time, are not the same. Especially since the
hitting time of node v depends from the starting point u.
We use Hu,v to indicate the expected hitting time of v for a random
walk starting in u. How can we calculate Hu,v? Well, if we want to
reach v from u, first we have to go to a neighbor of u. Let’s call it z.
Once we are in z, it will take us Hz,v steps to reach v, by definition.
The probability of ending up in z from u is one over u’s degree (ku)
since we picked it at random. Thus the formula expands to:
Hu,v = 1 + 1
ku ∑
z∈Nu
Hz,v.
Applying this formula naively wouldn’t lead you very far, as
you’ll find yourself needing to calculate Hu,v in order to find out
Hu,v’s value. There is a way to find Hu,v using – what else? – the
eigenvectors and eigenvalues of the adjacency matrix10. The exact
mathematical derivation is not for the faint of heart and can be ap-
preciated by the brave readers who will dare to look at this obscene
footnote11, and ends with the following formula:
Hu,v = 2|E|
|V|
∑
n=2
1
1 −λn
 
w2
n,v
kv
−wn,uwn,v
√
kukv
!
,
where |V| and |E| are the number of nodes and edges. λ and w
are eigenvalues and eigenvectors of a special decomposition of A,
namely N = ∆1/2A∆1/2. ∆= D−1 is the diagonal matrix with the
inverse of the degree on the diagonal – much like D is the diagonal
matrix with the degree on the diagonal, we met it when calculating
the graph Laplacian. λn is the nth eigenvalue – sorted in descending
order –; wn,u is the uth entry of the nth eigenvector. Finally, ku is the
degree of node u.
The formula looks threatening, but it ought not to be. Let’s look
at the stupidest example possible, in Figure 11.6. Here we have a
simple chain graph. Its degrees k are (1, 2, 1), as the second node has
two neighbors and the other nodes have only one. The eigenvalues
