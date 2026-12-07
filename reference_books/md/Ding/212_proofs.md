# VII Appendices > Some Useful Lemmas for Simple Random Sampling From a Finite Population > Proofs

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 461-463. Cite as [Ding/212_proofs.md p.N].

<!-- p.461 -->
C.2 Proofs
435
An important practical question is to make inference about ¯c based on the
simple random sample. This requires a more precise characterization of the
distribution of its unbiased estimator ˆ¯c. The finite-sample exact distribution
of ˆ¯c depends on the whole finite population {c1, . . . , cn}, which is unknown.
The following finite population CLT characterizes the asymptotic distribution
of ˆ¯c based on its first two moments.
Lemma C.4 (finite population CLT) Under Under simple random sam-
pling, as n →∞, if
max1≤i≤n(ci −¯c)2
min(n1, n0)S2c
→0,
then
ˆ¯c −¯c
q
n0
nn1 S2c
→N(0, 1)
in distribution, and ˆS2
c/S2
c →1 in probability.
Lemma C.4 justifies the Wald-type 1 −α confidence interval for ¯c:
ˆ¯c ± z1−α/2
r n0
nn1
ˆS2c
where z1−α/2 is the 1 −α/2 upper quantile of the standard Normal random
variable.
C.2
Proofs
Proof of Lemma C.1: By symmetry, the Zi’s have the same mean, so
n1 =
n
X
i=1
Zi = E
 n
X
i=1
Zi
!
= nE(Zi) =⇒E(Zi) = n1/n.
Because Zi is a Bernoulli random variable, its variance is
var(Zi) = n1
n

1 −n1
n

= n1n0
n2 .
By symmetry again, the Zi’s have the same variance and the pairs (Zi, Zj)’s
have the same covariance, so
0 = var
 n
X
i=1
Zi
!
= nvar(Zi) + n(n −1)cov(Zi, Zj)

<!-- p.462 -->
436
C Simple Random Sampling
which implies that
cov(Zi, Zj) = −
n1n0
n2(n −1)
(i ̸= j).
□
Proof of Lemma C.2: The unbiasedness of the sample mean follows from
linearity. For example,
E(ˆ¯c) = E
 
1
n1
n
X
i=1
Zici
!
= 1
n1
n
X
i=1
E(Zi)ci = ¯c.
The covariance of the sample means is
cov(ˆ¯c, ˆ¯d)
=
cov
(
1
n1
n
X
i=1
Zi(ci −¯c), 1
n1
n
X
i=1
Zi(di −¯d)
)
=
1
n2
1


n
X
i=1
var(Zi)(ci −¯c)(di −¯d) +
X
i̸=j
cov(Zi, Zj)(ci −¯c)(dj −¯d)


=
1
n2
1

n1n0
n2
n
X
i=1
(ci −¯c)(di −¯d) −
n1n0
n2(n −1)
X
i̸=j
(ci −¯c)(dj −¯d)

.
Because
0 =
n
X
i=1
(ci −¯c)
n
X
i=1
(di −¯d) =
n
X
i=1
(ci −¯c)(di −¯d) +
X
i̸=j
(ci −¯c)(dj −¯d),
the covariance of the sample means reduces to
cov(ˆ¯c, ˆ¯d)
=
1
n2
1
"
n1n0
n2
n
X
i=1
(ci −¯c)(di −¯d) +
n1n0
n2(n −1)
n
X
i=1
(ci −¯c)(di −¯d)
#
=
n0
nn1
Scd.
The variance formulas are just special cases with ˆ¯c = ˆ¯d.
□
Proof of Lemma C.3: We prove only the sample covariance term because
the formulas for sample variances are special cases. We have the following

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
