# IV Difficulties and challenges of observational studies > Overlap in Observational Studies: Difficulties and Opportunities > Homework Problems

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 303-305. Cite as [Ding/130_homework_problems.md p.N].

<!-- p.303 -->
20.3 Homework Problems
277
20.3
Homework Problems
20.1
A theorem for the role of outcome modeling in the presence of limited
overlap
This problem extends the discussion in Section 20.1.2. I state a formal theorem
below.
Theorem 20.3 Assume
Z
Y (z) | X,
(z = 0, 1)
and
E{Y (z) | X} = fz(r(X)),
(z = 0, 1)
for some function r(X). The average causal effect τ = E{Y (1) −Y (0)} can
be identified by
τ = E{E(Y | Z = 1, r(X)) −E(Y | Z = 0, r(X))}
or
τ = E

ZY
e(r(X))

−E
 (1 −Z)Y
1 −e(r(X))

where e(r(X)) = pr{Z = 1 | r(X)}.
Prove Theorem 20.3.
Remark: When r(X) = X, Theorem 20.3 reduces to the standard IPW
formula for the average causal effect. When r(X) has a lower dimension than
X, Theorem 20.3 has broader applicability if the overlap condition on e(X)
fails whereas the overlap condition on e(r(X)) may still hold.
20.2
Linear potential outcome models
This problem gives more details for the numerical equivalence in Section
20.2.3.
Show that ˆτ(x0) equals the coefficients of Zi in OLS fits (20.5) and (20.5).
Remark: It is helpful to start with the figures of Zi(Xi −x0), Li, and Ri
with Xi on the x-axis. The conclusion holds by a reparametrization of the
OLS regressions.
20.3
Simulation for regression discontinuity
In Figure 20.3, the potential outcomes are simulated from linear models.
Change them to nonlinear models, and compare different point estimators
and confidence intervals, including the biases and variances of the point esti-
mators, and the coverage properties of confidence intervals.

<!-- p.304 -->
278
20 Overlap in Observational Studies: Difficulties and Opportunities
20.4
Re-analysis of the data on the minimum legal drinking age
Figure 20.2 shows the jumps at the cutoff point. Analyze the data mlda.csv
of Carpenter and Dobkin (2009).
20.5
Re-analysis of Lee (2008)’s data
Figure 20.5 plots the confidence intervals based on the standard errors assum-
ing homoskedasticity. Generate a figure with confidence intervals based on the
EHW standard errors in OLS.
20.6
Recommended reading
D’Amour et al. (2021) discussed the implications of overlap with high dimen-
sional covariates.
Thistlethwaite and Campbell (1960)’s original paper on regression dis-
continuity was re-printed as Thistlewaite and Campbell (2016) with many
insightful comments. Coincidentally, Thistlethwaite and Campbell (1960) and
Rubin (1974) were both published in the Journal of Educational Psychology.

<!-- p.305 -->
Part V
Instrumental variables
