# V Instrumental variables > Application of the Instrumental Variable Method: Mendelian Randomization

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 365-365. Cite as [Ding/160_application_of_the_instrumental_variable_method.md p.N].

<!-- p.365 -->
25
Application of the Instrumental Variable
Method: Mendelian Randomization
Katan (1986) was concerned with the observational studies suggesting that
low serum cholesterol levels were associated with the risk of cancer. As we
have discussed, however, observational studies suffer from unmeasured con-
founding. Consequently, it is difficult to interpret the observed association as
causality. In the particular problem studied by Katan (1986), it is even pos-
sible that early stages of cancer reversely cause low serum cholesterol levels.
Disentangling the causal effect of the serum cholesterol level on cancer seems
a hard problem using standard epidemiologic studies. Katan (1986) argued
that Apolipoprotein E genes are associated with serum cholesterol levels but
do not directly affect the cancer status. So if low serum cholesterol levels cause
cancer, we should observe differences in cancer risks among people with and
without the genotype that leads to different serum cholesterol levels. Using our
language for causal inference, Katan (1986) proposed to use Apolipoprotein
E genes as IVs.
Katan (1986) did not conduct any data analysis but just proposed a con-
ceptual design that could address not only unmeasured confounding but also
reverse causality. Since then, more complicated and sophisticated studies have
been conducted thanks to the modern genome-wide association studies. These
studies used genetic information as IVs for exposures in epidemiologic studies
to estimate the causal effects of exposures on outcomes. They were all moti-
vated by Mendel’s second law, the law of random assortment, which suggests
that the inheritance of one trait is independent of the inheritance of other
traits. Therefore, the method of using genetic information as IV is called
Mendelian Randomization (MR).
25.1
Background and motivation
Graphically, Figure 25.1 shows the causal diagram on the treatment D, out-
come Y , unmeasured confounder U, as well as the genetic IVs G1, . . . , Gp.
In many MR studies, the genetic IVs are single nucleotide polymorphisms
339
