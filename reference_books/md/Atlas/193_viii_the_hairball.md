# VIII The Hairball

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 367-368. Cite as [Atlas/193_viii_the_hairball.md p.N].

<!-- p.367 -->
Part VIII
The Hairball

<!-- p.368 -->
1 Albert-László Barabási and Réka
Albert. Emergence of scaling in random
networks. science, 286(5439):509–512,
1999
2 Albert-László Barabási and Eric
Bonabeau. Scale-free networks. Scientific
american, 288(5):60–69, 2003
3 Reka Albert. Scale-free networks in cell
biology. Journal of cell science, 118(21):
4947–4957, 2005
4 Albert-László Barabási. Scale-free
networks: a decade and beyond. science,
325(5939):412–413, 2009
26
Bipartite Projections
Reality does not usually match expectations. Let’s consider three
examples:
1. Degree distributions;
2. Epidemics spread;
3. Communities.
Many papers have been written on how power law degree distribu-
tions are ubiquitous1,2,3,4. Chances are that any and all the networks
you’ll find on your way as a network analyst do not have even a hint
of a power law degree distribution. In the best case scenario you are
going to have shifted power laws, or exponential cutoffs – if you’re
lucky – (for a refresher on these terms, see Section 9.4).
My second example is epidemics spread – Figure 26.1. As we
saw in Part VI, SIS/SIR models tell us exactly when the next node
is going to be activated. In practice, data about real activation times
has (a) high levels of noise, (b) many exogenous factors that have as
much power in influencing how the infection spreads as the network
connections have.
Third, and more famously, communities. We are not going to dive
deeply into the topic only until Part X. But, very superficially, when
(a)
(b)
Figure 26.1: (a) Theory-driven
mechanically explained acti-
vation times, represented by
the node color (from dark to
bright). (b) Real data swamped
with noise, which only mildly
conforms to the network topol-
ogy.
