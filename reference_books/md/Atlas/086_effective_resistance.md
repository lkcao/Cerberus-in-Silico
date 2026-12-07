# III Simple Properties > Random Walks > Effective Resistance

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 171-173. Cite as [Atlas/086_effective_resistance.md p.N].

<!-- p.171 -->
random walks
171
12 D Babi´c, Douglas J Klein, István
Lukovits, Sonja Nikoli´c, and N Trina-
jsti´c. Resistance-distance matrix: a
computational algorithm and its appli-
cation. International Journal of Quantum
Chemistry, 90(1):166–176, 2002
13 Wenjun Xiao and Ivan Gutman.
Resistance distance and laplacian
spectrum. Theoretical chemistry accounts,
110:284–289, 2003
∑
v∈V
πvHu,v =
|V|
∑
n=2
1
1 −λn
.
Noticing something weird? The right hand side has no trace of u.
This means that the average time to hit something doesn’t depend on
your starting point u, exactly like, in the stationary distribution, the
probability of ending your random walk somewhere didn’t depend
on from where you started.
Note that this is a very short and incomplete treatment of the
subject, just to let you know how to calculate hitting and commute
times. You really should check out Lovász’s paper (footnote 10) for a
full treatment of the subject.
11.4
Effective Resistance
The hitting time matrix H is useful specifically when you want to
exploit its asymmetry: you want to start from u and know when
you will hit v. However, if you’re only interested in the symmetric
commute time, then there is an easier way to calculate the commute
matrix C. This calculation involves the effective resistance matrix Ω–
which is one of the awesomest matrices in network science and that’s
why you should know about it.
3
4
5
6
1
2
(a)
(b)
Figure 11.7: (a) A ring graph,
(b) its effective resistance ma-
trix.
Mathematically, C = 2|E|Ω, which means that Ωis a sort of
normalized commute time. It is the commute time, ignoring the
overall size of the graph – which is given by the 2|E| factor. You can
see an example graph and its effective resistance matrix in Figure
11.7. The original definition of Ωis physical: you assume G is an
electrical network and each edge is a resistor of one Ohm. Then the
effective resistance between nodes u and v Ωu,v is the literal electric
resistance you’d measure. If you remember, when I introduced the
Laplacian (Section 8.4) I said that it was originally used to describe
electric circuits, so you might expect it to pop up here. In fact, here’s
the formula to calculate effective resistance12,13: Ωu,v = Γu,u + Γv,v −
2Γu,v, where:

<!-- p.172 -->
172
the atlas for the aspiring network scientist
14 Eliakim H Moore. On the reciprocal
of the general algebraic matrix. Bulletin
of the american mathematical society, 26:
294–295, 1920
15 Arne Bjerhammar. Application
of calculus of matrices to method of
least squares: with special reference to
geodetic calculations. (No Title), 1951
16 Roger Penrose. A generalized inverse
for matrices. In Mathematical proceedings
of the Cambridge philosophical society,
volume 51, pages 406–413. Cambridge
University Press, 1955
17 Karel Devriendt. Effective resistance
is more than distance: Laplacians,
simplices and the schur complement.
Linear Algebra and its Applications, 639:
24–49, 2022
Γ =

L + 1
|V|1
†
.
Here, L is the Laplacian, |V| is the number of nodes, and 1 is a
|V| × |V| matrix filled with ones. In practice, inside the parentheses
we have a matrix that is L plus 1/|V| in all its entries. The † symbol
means that we want to invert this matrix. If you remember, the Lapla-
cian tells you how electricity flows in the network, so we need to
invert it to estimate the resistances. The problem is that the Laplacian
is a singular matrix, which means it cannot be inverted.
This is why we use † instead of −1: rather than inverting we take
the Moore-Penrose pseudoinverse14,15,16, which is basically the
inverse, but shhh don’t tell the Laplacian or it will get mad. To get
the Moore-Penrose pseudoinverse, the first step is to perform the
singular value decomposition (SVD) of L. SVD is one of the many
ways to perform matrix factorization (Section 5.6). In SVD, we want
to find the elements for which this equation holds: Q1ΣQT
2 = L. The
important part here is Σ, which is a diagonal matrix containing L’s
singular values. We can easily build a Σ−1 matrix, containing in its
diagonal the reciprocals of L’s singular values. Then Q2Σ−1QT
1 = L†
is L’s Moore-Penrose pseudoinverse. It holds that LL†L = L and that
L†LL† = L†.
What makes effective resistance so awesome is that it defines a
proper analogue to the Euclidean distance in a graph17. By far the
most popular alternative is using shortest path distances – we’ll see
how to calculate this distance in Chapter 13. However, differently
from shortest paths, Ωis a proper metric, which means you can
do a bunch of things (most of which we’ll see in Chapter 47 when
we’ll talk about network distances) that would lead to mathematical
nonsense if you were to use shortest paths instead.
3
4
5
6
1
2
(a)
(b)
Figure 11.8: (a) A graph, (b) its
effective resistance matrix.
Moreover, by being the result of a process of diffusion through the
entirety of the graph – current flows as it was presented – Ωis also
more resistant to random fluctuations. The removal or introduction
of a single edge can radically change the shortest path distance
between two nodes, but Ωwill change less abruptly. Figure 11.8

<!-- p.173 -->
random walks
173
18 Miroslav Fiedler. Laplacian of graphs
and algebraic connectivity. Banach Center
Publications, 25(1):57–70, 1989
shows an example where I added an edge between nodes 1 and 6
to the graph in Figure 11.7. The shortest path distance reduces by
a factor of three by adding a single edge, while effective resistance
changes from 1.5 to 0.6 – a factor of 2.5.
The difference here is small because this is a tiny toy didactic ex-
ample, but it can get quite significant. For instance, via a simulation,
for a graph with |V| = 1, 000 and |E| = 3, 000 I could find nodes
connected by a shortest path of length 7. When connecting them, the
shortest path decreases by a factor of 7, but their effective resistance
went down by a factor of less than 3 (from 1.9 to 0.65). This is impor-
tant, because network data is noisy and contains errors (Chapter 28)
and you don’t want a small chance fluctuation to dramatically change
your results.
11.5
Mincut Problem
I already said in Section 10.4 that the smallest eigenvector of L isn’t
so special after all. It plays the very same role as the largest eigenvec-
tor of A: it is a vector of constant, telling us to which component the
node belongs. The reason why L is interesting lies with the second
smallest eigenvector (or the eigenvector associated to the smallest
non-zero eigenvalue, if the graph has multiple components).
+
-
(a)
v2
.37
.37
.28
.28
.12
-.23
-.38
-.38
-.43
(b)
9
6
5
2
4
8
3
7
1
(c)
Figure 11.9: (a) The Laplacian
matrix of a graph. I show the 2-
cut solution for this graph with
the red and blue blocks. (b) The
second smallest eigenvector of
(a). (c) The graph view of (a) – I
color the nodes according to the
value attached to them in the
(b) vector.
One classical problem in graph theory is to find the minimum
(or normalized) cut of a graph: how to divide nodes in two disjoint
groups such that the number of edges running across groups is
minimized. Turns out that the second smallest eigenvector of the
Laplacian is a very good approximation to solve this problem18.
How? Consider Figure 11.9. In Figure 11.9(a) I show the Laplacian
matrix of a graph. I arranged the rows and columns of the matrix
so that the 2-cut solution is evident: by dividing the matrix in two
diagonal blocks there is only one edge outside our block structure
that needs to be cut.
