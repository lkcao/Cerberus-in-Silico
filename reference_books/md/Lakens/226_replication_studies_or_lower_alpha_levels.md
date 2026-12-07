# Replication Studies > Replication studies or lower alpha levels?

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 518-521. Cite as [Lakens/226_replication_studies_or_lower_alpha_levels.md p.N].

<!-- p.518 -->
Chapter 17. Replication Studies
there is bias the weakness of this approach outweighs its usefulness. As publication bias and
selection bias inflated effect sizes the meta-analytic effect size will also be inflated. This in
turn inflates the probability that the meta-analytic effect size is statistically significant, when
there is no effect.
17.4 Replication studies or lower alpha levels?
Statistically minded researchers sometimes remark that there is no difference in the Type
1 error probability when a single study with a lower alpha level is used to test a hypothesis
(say 0.05 x 0.05 = 0.0025) compared to when the same hypothesis is tested in two studies,
each at an alpha level of 0.05. This is correct, but in practice it is not possible to replace
the function of replication studies to decrease the Type 1 error probability with directly
lowering alpha levels in single studies. Lowering the alpha level to a desired Type 1 error
probability would require that scientists 1) can perfectly predict how important a claim will
be in the future, and 2) are able to reach consensus on the Type 1 error rate they collectively
find acceptable for each claim. Neither is true in practice. First, it is possible that a claim
becomes increasingly important in a research area, for example because a large number of
follow-up studies cite the study and assume the claim is true. This increase in importance
might convince the entire scientific community that it is worthwhile if the Type 1 error
probability is reduced by performing a replication study, as the importance of the original
claim has made a Type 1 error more costly (Isager et al., 2023). For claims no one builds on,
no one will care about reducing the Type 1 error probability. How important a claim will
be for follow-up research can not be predicted in advance.
The second reason to reduce the probability of Type 1 errors through replications is that
there are individual differences between researchers in when they believe a finding is satis-
factorily demonstrated. As Popper writes: “Every test of a theory, whether resulting in its
corroboration or falsification, must stop at some basic statement or other which we decide to
accept.” “This procedure has no natural end. Thus if the test is to lead us anywhere, nothing
remains but to stop at some point or other and say that we are satisfied, for the time being.”
Different researchers will have different thresholds for how satisfied they are with the error
probability associated with a claim. Some researchers are happy to accept a claim when
the Type 1 error probability is 10%, while more skeptical researchers would like to see it
reduced to 0.1% before building on a finding. Using a lower alpha level for a single study
does not give scientists the flexibility to lower Type 1 error probabilities as the need arises,
while performing replication studies does. It is a good idea to think carefully about the
desired Type 1 error rate for studies, and if Type 1 errors are costly, researchers can decide to
use a lower alpha level than the default level of 0.05 (Maier & Lakens, 2022). But replication
studies will remain necessary in practice to further reduce the probability of a Type 1 error
as claims increase in importance, or for researchers who are more skeptical about a claim.
There is another reason why it is more beneficial to use independent replication studies to
reduce the error rate, compared to performing studies with a lower alpha level. If others are
508

<!-- p.519 -->
17.4. Replication studies or lower alpha levels?
able to independently replicate the same effect, it becomes less likely that the original finding
was due to systematic error. Systematic errors do not average out to zero in the long run (as
random errors do). There can be many sources of systematic error in a study. One source is
the measures that are used. For example, if a researcher uses a weighing scale that is limited
to a maximum weight of 150 kilo, they might fail to identify an increase in weight, while
different researchers who use a weighting scale with a higher maximum weight will identify
the difference. An experimenter might be another source of systematic error. An observed
effect might not be due to a manipulation, but due to the way the experimenter treats
participants in different conditions. Other experimenters who repeat the manipulation, but
do not show the same experimenter bias, would observe different results.
When a researcher repeats their own experiment this is referred to as a self-replication, while
in an independent replication other researchers repeat the experiment. As explained above,
self-replication can reduce the Type 1 error rate of a claim, while independent replication
can in addition reduce the probability of a claim being caused by a systematic error. Both
self-replication and independent replication are useful in science. For example, research
collaborations such as the Large Hadron Collider at CERN prefer to not only replicate
studies with the same detector, but also replicate studies across different detectors. The Large
Hadron Collider has four detectors (ATLAS, CMS, ALICE, and LHCb). Experiments can
be self-replicated in the same detector by collecting more data (referred to by physicists as a
‘replica’), but they can also be replicated in a different detector. As Junk and Lyons (2020)
note, in self-replications: “The statistical variations are expected to be different in the replica
and the original, but the sources of systematic errors are expected to be unchanged.” One
way to examine systematic errors is to perform the same experiment in different detectors.
The detectors at CERN are not exact copies of each other, and by performing studies in two
different detectors, the research collaboration increases its confidence in the reliability of
the conclusions if a replication study yields the same observations, despite minor differences
in the experimental set-up.
The value of an independent replication is not only the reduction in the probability of
a Type 1 error, but at the same time the reduction in concerns about systematic error
influencing the conclusion (Neher, 1967). As already highlighted by Mack (1951): “Indeed,
the introduction of different techniques gives the replication the additional advantage of
serving as a check on the validity of the original research”. Similarly, Lubin (1957) notes:
“Our confidence in a study will be a positive monotonic function of the extent to which
replication designs are used which vary these supposedly irrelevant factors”. To conclude,
although both self-replications (a replication by the same researchers) and independent
replication (a replication by different researchers) reduce the probability of a false positive
claim, independent replications have the added benefit of testing the generalizability of the
findings across factors that are deemed irrelevant to observe the effect.
From a purely statistical level is it interesting to ask whether it is less costly in terms of the
required sample size to perform a single study at an alpha level of 0.0025, or two studies at
an alpha level of 0.05. If the sample size required to achieve a desired power is much lower
for a single test at an alpha of 0.0025 this would be a reason to perform larger single studies
509

<!-- p.520 -->
Chapter 17. Replication Studies
to achieve a low Type 1 error rate instead of performing two smaller studies at an alpha of
0.05. For an independent t-test the more efficient approach depends on the power of the
test and whether the test is two-sided or one-sided. In Figure 17.4 a ratio of 1 means the
sample size required to reach 70% to 95% power for an alpha level of 0.0025 is identical to
two single studies with an alpha level of 0.05, and the two approaches would be equally
efficient for a two-sided independent t-test. We see the ratio is below 1 for studies with high
power. For example, the total sample size required to detect an effect of d = 0.5 with an alpha
level of 0.0025 and with 80% power is 244. With an alpha of 0.05 the total required sample
size is 128 in each study, which makes the ratio 244/(128+128) = 0.95, and the number of
observations saved is (2*128)-244 = 12.
0.85
0.90
0.95
1.00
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
Figure 17.4: Ratio of the sample size required to run one study at an alpha of 0.0025 or two
studies at an alpha of 0.05 for a two-sided independent t-test.
However, there are strong arguments in favor of directional tests in general, and especially
for replication studies. When we examine the same scenario for a one-sided test the ratios
change, and one larger study at 0.0025 is slightly more efficient for smaller effect sizes when
the desired statistical power is 90%, but for 80% it is more efficient to perform two tests at
0.05. For example, the total sample size required to detect an effect of d = 0.5 with an alpha
level of 0.0025 and with 80% power is 218. With an alpha of 0.05 the total required sample
size is 102, which makes the ratio 218/(102+102) = 1.07, and the number of observations
saved (now when performing two studies) is (2*102)-218 = 14.
510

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
