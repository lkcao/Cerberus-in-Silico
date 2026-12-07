# VI Causal Mechanisms with Post-Treatment Variables > Mediation Analysis: Natural Direct and Indirect Effects > Sensitivity analysis

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 403-403. Cite as [Ding/180_sensitivity_analysis.md p.N].

<!-- p.403 -->
27.6 Sensitivity analysis
377
27.5
Sensitivity analysis
Mediation analysis relies on strong and untestable assumptions. One crucial
assumption is that there is no unmeasured confounding among the treatment,
mediator, and outcome. Various sensitivity analysis methods appeared in the
literature. In particular, Ding and Vanderweele (2016) proposed Cornfield-
type sensitivity bounds, and Zhang and Ding (2022) proposed a sensitivity
analysis method tailored to the Baron–Kenny method based on linear struc-
tural equation models. These are beyond the scope of this book.
27.6
Homework problems
27.1
Robins and Greenland (1992)’s clarification of the units based on nested
potential outcomes
Assume (Z, M, Y ) are all binary. Based on the joint value of
M(1), M(0), Y (1, M1), Y (1, M0), Y (0, M1), Y (0, M0),
how many types of units do we have?
If we assume monotonicity of Z on M, that is,
M(1) ≥M(0),
then how many types of units do we have?
If we further assume monotonicity of Z and M on Y , that is,
Y (1, m) ≥Y (0, m),
Y (z, 1) ≥Y (z, 0)
for all z and m, then how many types of units do we have?
27.2
Sequential randomization and joint randomization
Show (27.1) is equivalent to Assumptions 27.2 and 27.3.
27.3
Verifying the assumptions for mediation analysis
Show that Assumptions 27.2–27.5 hold under the data generating process in
Example 27.4. Also show that if we allow εM and εY to be εM(z) and εY (z, m),
then Assumptions 27.2–27.5 can fail.
27.4
Another set of assumptions for the mediation formula
Imai et al. (2010) invoked the following set of assumptions to derive the me-
diation formula.
