# VII Appendices > Some Useful Lemmas for Simple Random Sampling From a Finite Population > Comments on the literature

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 463-464. Cite as [Ding/213_comments_on_the_literature.md p.N].

<!-- p.463 -->
C.4 Comments on the literature
437
decomposition:
(n1 −1) ˆScd
=
n
X
i=1
Zi(ci −ˆ¯c)(di −ˆ¯d)
=
n
X
i=1
Zi{(ci −¯c) −(ˆ¯c −¯c)}{(di −¯d) −( ˆ¯d −¯d)}
=
n
X
i=1
Zi(ci −¯c)(di −¯d) −n1(ˆ¯c −¯c)( ˆ¯d −¯d).
Taking expectations on both sides, we have
E{(n1 −1) ˆScd}
=
n
X
i=1
E(Zi)(ci −¯c)(di −¯d) −n1E{(ˆ¯c −¯c)( ˆ¯d −¯d)}
=
n1
n
n
X
i=1
(ci −¯c)(di −¯d) −n1
n0
nn1
Scd
=
Scd
n1(n −1)
n
−n0
n

=
(n1 −1)Scd,
and the conclusion follows by dividing both sides by n1 −1.
□
Proof of Lemma C.4: H´ajek (1960) gave a proof of the CLT for simple
random sampling, and Lehmann (1975) gave a more accessible version of the
proof. Li and Ding (2017) modified the CLT as presented in Lemma C.4, and
proved the consistency of the sample variance. Due to the technical complex-
ities, I omit the proof.
□
C.3
Comments on the literature
Survey sampling and experimental design have been deeply connected ever
since Neyman (1934, 1935)’s seminal work. Li and Ding (2017) and Mukerjee
et al. (2018) made many theoretical ties between these two areas.

<!-- p.464 -->
438
C Simple Random Sampling
C.4
Homework Problems
C.1
Sampling without replacement and the Hypergeometric distribution
Consider a special case of Lemma C.2 with ci’s being binary. Assume the
total number of 1’s equals T so the total number of 0’s equals n −T. Let
t = Pn
i=1 Zici denote the total number of 1’s in the sample of size n1.
Find the distribution, mean, and variance of t.
Remark: t follows a Hypergeometric distribution.
C.2
Vector form of Lemma C.2
Assume the ci’s are vectors and define
S2
c = (n −1)−1
n
X
i=1
(ci −¯c)(ci −¯c)T,
ˆS2
c = (n1 −1)−1
n
X
i=1
Zi(ci −ˆ¯c)(ci −ˆ¯c)T.
Show that
E(ˆ¯c) = ¯c,
cov(ˆ¯c) = n0
nn1
S2
c,
E( ˆS2
c) = S2
c.
