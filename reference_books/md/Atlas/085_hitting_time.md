# III Simple Properties > Random Walks > Hitting Time

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 169-171. Cite as [Atlas/085_hitting_time.md p.N].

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

<!-- p.170 -->
170
the atlas for the aspiring network scientist
λ1 
λ2 
λ3
w1 
w2 
w3
k1 = 1
k2 = 2
k3 = 1
H
1
2
3
Figure 11.6: The elements
needed to calculate the hitting
time of a graph. From left to
right: the graph and its degree
vector, the eigenvalues and
eigenvectors of N, the resulting
hitting time matrix H.
of N are (1, 0, −1) – we know the largest must be one because N is
stochastic. w shows the corresponding eigenvectors. Note how, in
w1, w1,u = (1/
p
2|E|)√
ku, which you can derive following what you
know about the stationary distribution of A and the way we derived
N from A.
If you want to know H1,3, you need to do two things. First, for
n = 2,
1
1 −λ2
= 1 and
0.72
1
−0.7 × −0.7
√
1

= 1. Then, for n = 3,
1
1 −λ3
= 1/2 and
0.52
1
−0.5 × 0.5
√
1

= 0. So, for n = 2 the part on
the right side of the sum evaluates to 1 and for n = 3 it evaluates to
zero. Thus the total sum is one. Multiplied to 2|E| you obtain four.
This is super intuitive. How long does it take to get from node 1 to
node 2? Well, node 1 has only one connection and it goes to node 2,
so it will always take one step. But to get from node 2 to node 1, you
only have a 50% chance of doing it in one step. The other 50% of the
times the random walker will go to node 3. It will always come back
after another step, and then we’ll have another 50% chance to go to
node 1. You sum that to infinity, and you get an expected hitting time
of three.
From the formula and the example it is easy to see that H is
asymmetric, given that one of its parts is dependent on the degree
of the destination kv and not on ku, the degree of the origin. For this
reason, another object of interest is the commute matrix C: the time
it takes to go from u to v and back to u. This is C, and it is simply
defined as: Cu,v = Hu,v + Hv,u, trivially symmetric.
There’s one fun connection with the stationary distribution here.
We call this the “Random Target Lemma”. Suppose you start from
node u and you pick destinations v at random. What’s the expected
hitting time? This is basically averaging Hu,v over all possible destina-
tions v. If you do that, you’ll find out that the result is:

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
