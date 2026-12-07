# V Instrumental variables > Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity > Mathematical formulation

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 356-358. Cite as [Ding/156_mathematical_formulation.md p.N].

<!-- p.356 -->
33024 Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity
of a university grant on the dropout rate. The students were eligible for this
grant if their standardized family income was below 15,000 euros. For sim-
plicity, we use the running variable defined as 15,000 minus the standardized
family income. To receive this grant, the students must apply first. Therefore,
the eligibility and the application status jointly determined the final treatment
status. The running variable alone did not determine the treatment status al-
though it changed the treatment probability at the cutoff point 0.
Example 24.3 Amarante et al. (2016) estimated the impact of in-utero expo-
sure to a social assistance program on children’s birth outcomes. They used a
regression discontinuity induced by the Uruguayan Plan de Atenci´on Nacional
a la Emergencia Social. It was a temporary social assistance program targeted
to the poorest 10 percent of households, implemented between April 2005 and
December 2007. Households with a predicted low-income score below a prede-
termined threshold were assigned to the program. The predicted income score
did not determine whether the mother received at least one program trans-
fer during the pregnancy but it changed the probability of the final treatment
received. The birth outcomes included birth weight, weeks of gestation, etc.
The above examples are called fuzzy regression discontinuity in contrast
to the (sharp) regression discontinuity in Chapter 20. I will analyze the data
in Examples 24.1 and 24.2 in Chapter 24.3 below.
24.2
Mathematical formulation
Let Xi denote the running variable which determines
Zi = I(Xi ≥x0)
with the cutoff point x0. The treatment received Di may not equal Zi, but
pr(Di = 1 | Xi = x) has a jump at x0. Figure 24.1 compares the treatment
received probabilities of the sharp regression discontinuity and fuzzy regression
discontinuity. It shows a special case of fuzzy regression discontinuity with
pr(D = 1 | X < x0) = 0, which is coherent to Example 24.2.
Let Yi denote the outcome of interest. Viewing Zi as the treatment as-
signed, we can define potential outcomes {Di(1), Di(0), Yi(1), Yi(0)}. The
sharp regression discontinuity of Z allows for the identification of
τD(x0)
=
E{D(1) −D(0) | X = x0}
=
lim
ε→0+ E(D | Z = 1, X = x0 + ε) −lim
ε→0+ E(D | Z = 0, X = x0 −ε)
and
τY (x0)
=
E{Y (1) −Y (0) | X = x0}
=
lim
ε→0+ E(Y | Z = 1, X = x0 + ε) −lim
ε→0+ E(Y | Z = 0, X = x0 −ε)

<!-- p.357 -->
24.2 Mathematical formulation
331
FIGURE 24.1: The treatment assignments of sharp regression discontinuity
(left) and fuzzy regression discontinuity (right)
based on Theorem 20.2. Using Z as an IV for D and imposing the IV assump-
tions at X = x0, we can identify the local complier average causal effect by
applying Theorem 21.1.
Theorem 24.1 Assume that the treatment is determined by Z = I(X ≥x0)
where x0 is a predetermined threshold. Assume monotonicity
Di(1) ≥Di(0)
and exclusion restriction
Di(1) = Di(0) =⇒Yi(1) = Yi(0)
in the infinitesimal neighborhood of x0. The local complier average causal ef-
fect, defined as
τc(x0) = E{Y (1) −Y (0) | D(1) > D(0), X = x0},
can be identified by
τc(x0) = E{Y (1) −Y (0) | X = x0}
E{D(1) −D(0) | X = x0}.
Further assume that E{D(1) | X = x} and E{Y (1) | X = x} are continuous
from the right at x = x0, and E{D(0) | X = x} and E{Y (0) | X = x} are
continuous from the left at x = x0. The local complier average causal effect
can be identified by
τc(x0) = limε→0+ E(Y | Z = 1, X = x0 + ε) −limε→0+ E(Y | Z = 0, X = x0 −ε)
limε→0+ E(D | Z = 1, X = x0 + ε) −limε→0+ E(D | Z = 0, X = x0 −ε)
if E(D | X = x) has a non-zero jump at x = x0.
Theorem 24.1 is a superposition of Theorems 20.2 and 21.1. I leave its
proof as Problem 24.1.

<!-- p.358 -->
33224 Application of the Instrumental Variable Method: Fuzzy Regression Discontinuity
In both sharp and fuzzy regression discontinuity, the key is to specify the
neighborhood around the cutoff point. Practically, a smaller neighborhood
leads to a smaller bias but a larger variance, while a larger neighborhood
leads to a larger bias but a smaller variance. That is, we face a bias-variance
trade-off. Some automatic procedures exist based on some statistical criteria,
which rely on some strong conditions. It seems wiser to conduct sensitivity
analysis over a range of the choice of the neighborhood.
Assume that we have specified the neighborhood of x0 determined by a
bandwidth h. For data with Xi ∈[x0 −h, x0 + h], we can estimate τD(x0) by
ˆτD(x0) = the coefficient of Zi in the OLS fit of Di on {1, Zi, Ri, Li},
and estimate τY (x0)
ˆτY (x0) = the coefficient of Zi in the OLS fit of Yi on {1, Zi, Ri, Li},
recalling the definitions Ri = max(Xi −x0, 0) and Li = min(Xi −x0, 0). Then
we can estimate the local complier average causal effect by
ˆτc(x0) = ˆτY (x0)/ˆτD(x0).
This is an indirect least squares estimator. By Theorem 23.1, it is numerically
identical to
the coefficient of Di in the TSLS fit of Yi on {1, Di, Ri, Li}
with Di instrumented by Zi. In sum, after specifying h, the estimation of
τc(x0) reduces to a TSLS procedure with the local data around the cutoff
point.
24.3
Application
24.3.1
Re-analyzing Asher and Novosad (2020)’s data
Revisit Example 24.1. We can compute the point estimates and standard
errors for a sequence of h based on the outcome occupation_index_andrsn.
library("car")
road_dat = read.csv("indianroad.csv")
table(road_dat$t, road_dat$r2012)
road_dat$runv = road_dat$left + road_dat$right
## sensitivity
analysis
seq.h
= seq(10, 80, 1)
frd_sa = lapply(seq.h, function(h){
road_sub = subset(road_dat , abs(runv)<=h)
road_sub$r2012hat = lm(r2012 ~ t + left + right ,
