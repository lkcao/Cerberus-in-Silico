# Replication Studies > When replication studies yield conflicting results

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 521-526. Cite as [Lakens/227_when_replication_studies_yield_conflicting_resul.md p.N].

<!-- p.521 -->
17.5. When replication studies yield conflicting results
1.0
1.1
1.2
0
1
2
3
Effect size (d)
Ratio 0.05 to 0.0025
power
70
80
90
95
Figure 17.5: Ratio of the sample size required to run one study at an alpha of 0.0025 or two
studies at an alpha of 0.05 for a one-sided independent t-test.
The statistical power in these calculations is identical for both scenarios, but one needs to
reflect on how the two studies at an alpha of 0.05 will be analyzed. If the two studies are
direct replications, a fixed effect meta-analysis of both effect sizes has the same power as
a single study with twice the sample size, and therefore a meta-analysis at an alpha level
of 0.0025 would be identical to a single study with an alpha of 0.0025. Altogether, the
choice of whether to perform two studies at an alpha of 0.05 or a single study at 0.0025
depends on the directionality of the test and the desired power. There is no clear-cut
advantage of a single study at an alpha level of 0.0025, and given the non-statistical benefits
of independent replication studies, and the fact that replication studies should arguably
always be directional tests, a case can be made to prefer the two study approach. This does
require that scientists collaborate, and that all studies are shared regardless of the outcome
(for example as Registered Reports).
17.5 When replication studies yield conflicting results
As mentioned above, there are three possible reasons for a non-replication: The replication
has yielded a Type 1 error, the original study was a Type 1 error, or there is a difference
between the two studies. The probability of a Type 2 error can be reduced by performing
an a-priori power analysis, or even better, by performing a power analysis for an equivalence
test against a smallest effect size of interest. Even then, there is always a probability that the
result in a replication study is a false negative.
Some researchers strongly believe failures to replicate published findings can be explained
by the presence of hitherto unidentified, or ‘hidden’, moderators (Stroebe & Strack, 2014).
511

<!-- p.522 -->
Chapter 17. Replication Studies
There has been at least one example of researchers who were able to provide modest support
for the idea that a previous failure to replicate a finding was due to how personally relevant
a message in the study was (Luttrell et al., 2017). It is difficult to reliably identify moderator
variables that explain failures to replicate published findings, but easy to raise them as an
explanation when replication studies do not observe the same effect as the original study.
Especially in the social sciences some of these potential moderators are practically impossible
to test, such as the fact that society has changed over time. This is an age-old problem,
already identified by Galileo in The Assayer, one of the first books on the scientific method.
In this book, Galileo discusses the claim that Babylonians cooked eggs by whirling them in a
sling, which turned out to be impossible to replicate, and writes:
‘If we do not achieve an effect which others formerly achieved, it must be
that we lack something in our operation which was the cause of this effect
succeeding, and if we lack one thing only, then this alone can be the true
cause. Now we do not lack eggs, or slings, or sturdy fellows to whirl them,
and still they do not cook, but rather cool down faster if hot. And since
we lack nothing except being Babylonians, then being Babylonian is the
cause of the egg hardening.’
At the same time, some failures to replicate are due to a difference in auxiliary hypotheses.
In the most interesting study examining whether failures to replicate are due to differences
in auxiliary assumptions, Ebersole and colleagues (2020) performed additional replications
of 10 studies that were replicated in the Reproducibility Project: Psychology (RP:P, Open
Science Collaboration (2015)). When the replication studies were designed the authors of
original studies were approached for feedback on the design of the replication study. For each
of these 10 studies the original authors had raised concerns, but these were not incorporated
in the replication study. For example, authors raised the concern that the replication study
included participants who had taken prior psychology or economics courses, or who had
participated in prior psychology studies. The authors predicted that the effects should be
larger in ‘naive’ participants. Other authors pointed out the possibility that the stimuli
were not sufficiently pilot tested, the fact that data was collected in a different country,
differences in the materials or stimuli, or they pointed out differences in screen resolution of
the computer set-up. All these concerns involve predictions about the effects of auxiliary
hypotheses, and a team of 172 researchers collaborated with original authors to examine
these auxiliary hypotheses in Many Labs 5 (Ebersole et al., 2020). What makes this project
especially interesting is that large replication studies were performed both of the RP:P
version of the study, and of the revised protocol that addressed the concerns raised by the
researchers.
The results of this project provide a nice illustration of how difficult it is to predict whether
findings will replicate, until you try to replicate them (Miller, 2009). Two of the studies that
512

<!-- p.523 -->
17.5. When replication studies yield conflicting results
did not replicate in the RP:P also did not replicate when a larger new sample was collected,
but did replicate with the revised protocol. However, these replication effect sizes were
arguably trivially small (Albarracin et al., Study 5 and Shnabel & Nadler in Figure 17.6). A
third study (Van Dijk et al) showed a similar pattern but only just failed to show a significant
effect in the revised protocol. A fourth study (Albarracin et al., Study 7) was just significant
in the original study, and the RP:P study found a very similar effect size which was just
non-significant. A meta-analysis pooling these two studies would have yielded a significant
meta-analytic effect. And yet, surprisingly, both the replication of the RP:P and the revised
protocol based on feedback by the original authors yielded clear null results. A fifth study
(Crosby et al) found the same pattern in the original and RP:P study as the second study.
Neither the much larger RP:P replication, nor the replication based on the revised protocol
yielded a significant result. And yet, the pattern of effect sizes is extremely similar in all four
studies, and a meta-analysis across all studies reveals a small but statistically significant effect.
In total six of the studies can clearly be regarded as a non-replication where the original
authors’ concerns did not matter, as only the original study showed a significant effect, and
none of the replication studies yielded a significant result.
513

<!-- p.524 -->
Chapter 17. Replication Studies
Figure 17.6: Forest plot for the original study, RP:P replication study, the larger replication
of the RP:P replication study, and the revised protocol based on author feed-
back, and a meta-analysis of all data, for all 10 studies in Many Labs 5
Note that we can not conclude that the concerns the authors raised in the other four studies
mattered. Despite the large sample sizes, only one statistical difference between the RP:P
514

<!-- p.525 -->
17.5. When replication studies yield conflicting results
protocol and the revised protocol was observed (Payne et al.), and here the changes suggested
by the authors led to an effect sizes were even further away from the effect size in the original
study, if we test the effect sizes directly against each other in a test for heterogeneity:
# Payne, Burkley, & Stokes (2008)
# Note that the CI in the figure is wide because there is considerable variability
across the sites where data was collected, especially for the revised protocol.
↪
r1 <- escalc(ni = 545,
ri = 0.05,
measure = "ZCOR")
r2 <- escalc(ni = 558,
ri = -0.16,
measure = "ZCOR")
metadata <- data.frame(yi = c(r1$yi, r2$yi),
vi = c(r1$vi, r2$vi),
study = c("original", "replication"))
# Test based on heterogeneity analysis
res_h <- rma(yi,
vi,
data = metadata,
method = "FE")
res_h
Fixed-Effects Model (k = 2)
I^2 (total heterogeneity / total variability):
91.84%
H^2 (total variability / sampling variability):
12.26
Test for Heterogeneity:
Q(df = 1) = 12.2578, p-val = 0.0005
Model Results:
estimate
se
zval
pval
ci.lb
ci.ub
-0.0569
0.0302
-1.8854
0.0594
-0.1161
0.0023
.
---
Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
The other difference between the RP:P protocol and the revised protocol were not statisti-
cally significant, but in one other study the effect size was even further away from the original
effect size after the changes to the protocol, and in the other two studies the effect size was
more similar as to the original study. Altogether, it seems authors who raise concerns about
515

<!-- p.526 -->
Chapter 17. Replication Studies
replication studies do not have a high success rate in predicting which auxiliary hypotheses
influence the observed effect size. This is a very important conclusion of Many Labs 5.
17.6 Why are replication studies so rare?
“It is difficult to deny that there is more thrill, and usually more glory, involved in blazing
a new trail than in checking the pioneer’s work” (Mack, 1951). Throughout history, re-
searchers have pointed out that the reward structures value novel research over replication
studies (Fishman & Neigher, 1982; Koole & Lakens, 2012; Vaesen, 2026). Performing repli-
cation studies is a social dilemma: It is good for everyone if scientists perform replication
studies, but it is better for an individual scientist to perform a novel study than a replication
study. Exact numbers on how many replication studies are performed are difficult to get,
as there is no complete database that keeps track of all replication studies (but see Curate
Science, Replication WIKI or the Replication Database).
Although the reward structures have remained the same, there are some positive develop-
ments. At the start of the replication crisis failed replications of Bem’s pre-cognition study
were desk-rejected by the editor of JPSP, Eliot Smith, who stated “This journal does not
publish replication studies, whether successful or unsuccessful” and “We don’t want to be
the Journal of Bem Replication” (Aldhous, 2011). This led to public outcry, and numerous
journals have started to explicitly state they accept replication studies. An increasing num-
ber of studies are accepting Registered Report publications, which can also be replication
studies, and Peer Community Inn: Registered Reports initiative is publishing replication
studies. The APA has created specific reporting guidelines for replication studies. Some
science funders have developed grants for replication research. At the same time, replication
studies are still rewarded less than novel work, which means researchers who want to build
a career are still pushed towards novel research instead of replication studies. So despite
positive developments, in many disciplines there is still some way to go before replication
studies become a normal aspect of scientific research.
516
