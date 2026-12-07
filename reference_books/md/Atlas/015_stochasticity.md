# I Background Knowledge > Probability Theory > Stochasticity

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 29-30. Cite as [Atlas/015_stochasticity.md p.N].

<!-- p.29 -->
probability theory
29
5 Of course, in the real world, if you
took the test it means you thought you
might have cancer. Thus you were not
drawn randomly from the population,
meaning that you have a higher prior
that you had cancer. Therefore, the test
is more likely right than not. Bayes’
theorem doesn’t endorse carelessness
when receiving a bad news from a very
accurate medical test.
6 Albert Einstein. Über die von der
molekularkinetischen theorie der
wärme geforderte bewegung von in
ruhenden flüssigkeiten suspendierten
teilchen. Annalen der physik, 4, 1905
7 Louis Bachelier. Théorie de la spécu-
lation. In Annales scientifiques de l’École
normale supérieure, volume 17, pages
21–86, 1900
A couple of interesting things happened here. First, since the event
went in my favor, your prior about me possibly cheating got updated.
Specifically, the event became more likely: from 0.3 to 0.43. Second,
even if my success probability after cheating is very high, it is still
more likely that I didn’t cheat, because your prior about my lack of
integrity was low to begin with.
This second aspect is absolutely crucial and it’s easy to get it
wrong in everyday reasoning. The textbook example is the cancer
diagnosing machine. Let’s say that 0.1% of people develop a cancer,
and we have this fantastic diagnostic machine with an accuracy of
99.9%: the vast majority of people will be diagnosed correctly (posi-
tive result for people with cancer and negative for people without).
You test yourself and the test is positive. What’s your chance of hav-
ing cancer? 99.9% accuracy is pretty damning, but before working on
your last will, you apply Bayes’ Theorem:
P(C|+) =
0.999 × 0.001
0.999 × 0.001 + 0.001 × 0.999 = 0.5.
The probability you have cancer is not 99.9%: it’s a coin toss! (Still
bad, but not that bad).5
The real world is a large and scary environment. Many different
things can alter your priors and have different effects on differ-
ent events. The way a Bayesian models the world is by means of a
Bayesian network: a special type of network connecting events that
influence each other. Exploring a Bayesian network allows you to
make your inferences by moving from event to event. I talk more
about Bayesian networks in Section 6.4.
2.6
Stochasticity
Colloquially, a stochastic process is one or more random variables
that change their values over time. The quintessential stochastic pro-
cess is Brownian motion. Brown observed very light pollen particles
on water changing directions, following a stochastic path that seemed
governed purely by randomness. Interestingly, this problem was later
solved by Einstein in one of his first contributions to science6, work-
ing off important prior work7. He explained the seemingly random
changes of direction as the result of collision between the pollen and
water molecules jiggling in the liquid.
When you have a stochastic process, there is an almost infinite set
of results. The pollen can follow potentially infinite different paths.
When you observe an actual grain, you obtain only one of those
paths. The observed path is called a realization of the process. Figure
2.5 shows three of such realizations, which should help you visualize

<!-- p.30 -->
30
the atlas for the aspiring network scientist
(a)
(b)
(c)
Figure 2.5: Three realizations of
a Brownian stochastic motion
on a two dimensional plane.
8 Specifically, it is a right stochastic
matrix: the rows sum to one, although
there’s a bit of rounding going on. In a
left stochastic matrix, the columns sum
to one.
the intrinsic randomness of the change of direction.
Whenever you encounter the word “stochastic” in this book or in a
paper, we’re referring to a process governed by these dynamics. For
instance, a stochastic matrix is a matrix whose rows and/or columns
sum up to one. We call it stochastic, because such matrices are rou-
tinely used to describe stochastic processes. By having their rows to
sum to one, you can interpret each entry of the row as the probability
of its corresponding event. The row in which you are tells you the
current state of the process, the column tells you the next possible
state, and the cell value tells you the probability of transitioning to
each of the next possible states (column) given the current state (row).
In other words, it is the probability of one possible realization of a
single step in a stochastic process. In network science, you normally
have stochastic adjacency matrices, which are the topic of Section 8.2.
Figure 2.6: A right stochastic
matrix.
Figure 2.6 is a stochastic matrix8. The rows tell you your current
state and the columns tell you your next state. If you are in the first
row, you have a 30% probability of remaining in that state (the value
of the cell in the first row and first column is 0.3). You have a 20%
probability of transitioning to state two (first row, second column), 8%
probability of transitioning to state three, and so on.
2.7
Markov Processes
It should be clear now that, even if the next state is decided by a
random draw, a stochastic process isn’t necessarily uniformly ran-
dom. In Brownian motion, the next position is determined by your
