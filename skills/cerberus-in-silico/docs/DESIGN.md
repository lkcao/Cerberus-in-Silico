# Cerberus in Silico: design philosophy and references

> *Cerberus guarded one gate with three heads. He was not posted there to keep the living out, but to make sure nothing left that should not.*

Analysis code is the last place a scientific result can go wrong without anyone seeing it. The code runs, the table prints, the number looks reasonable, and the error travels into the paper. This pipeline stands at that gate. Two reviewers from different model families audit the code independently; one of them checks the methods against principle cards drawn from textbooks, and in full mode a third session reads the books when a method has no card. What they claim is checked by scripts wherever a script can check it, and the code is certified only when every certifier passes.

This document states the ideas behind the design, the evidence for each, and where the evidence runs out. The companion file `CONSENSUS.md` holds the conclusions drawn from the 144 papers read in full, with the evidence against each; this one explains the reasoning and lists the sources. Where a statement here is stronger than the corresponding conclusion there, `CONSENSUS.md` governs.

---

## 1. The problem, in three facts

1. **Research code is wrong more often than its results suggest.** Papers whose results reproduce computationally still contain coding errors [Brodeur 2024]; a spreadsheet range error moved a headline growth estimate from −0.1% to 2.2% [Herndon 2014]; half of psychology papers contain a statistic inconsistent with its own p-value [Nuijten 2016]. The errors that survive are not crashes. They are silent wrong numbers and misapplied methods [Galiani 2026; Zhu 2024].

2. **A language model asked to review code produces mostly noise unless constrained.** On some review benchmarks precision is under 20% [Zeng 2025]; models change their answers between identical runs and flag correct code as defective [Ullah 2024; Jin 2026]. At the level of the final verdict both errors occur, and their balance differs by model: defective work is passed and sound work is failed [Jain 2025; Thakur 2025], so the pipeline counts both.

3. **A model asked to review its own work, or a fix made by a model like itself, adds little.** Self-correction without outside feedback can lower accuracy [Huang 2024; Stechly 2025]; judges favour work that errs the way they do [Panickssery 2024; Goel 2025]; a patch that passes its tests can still fail the project's wider tests [Wang 2026].

The design is the set of constraints that follows from taking these three facts seriously.

## 2. Seven principles

### I. What a script can check, a script checks

Mechanical verification is the strongest tool available. Confirming a model's claim by execution, by a test, or by static analysis removes a large share of false alarms in every study that tried it [Sun 2024; Mündler 2024; Wang 2024; Li 2025; Du 2026; Zhao 2026], and reading and executing find different defects, so neither replaces the other [Basili 1987; Runeson 2006].

*In the pipeline:* before any model reads the code, a script runs it twice and compares the outputs (is it reproducible at all? [Pérignon 2024]). After every correction a script runs the corrected code and lists each output line whose numbers changed. Textbook quotations are matched against the cited page. Verdict lines are parsed, not interpreted. Hashes bind the certificate to the exact code the certifiers judged. None of this uses a model, and none of it depends on a model's judgement.

### II. Independence, not conversation

Thirty years of inspection research found that reviewers working alone find most of what a meeting finds, at lower cost [Votta 1993; Porter 1995; Johnson 1998]. The same holds for models, with an added hazard: agents in discussion drift toward the majority and abandon correct answers [Weng 2025; Wynn 2025; Ma 2025], and debate is not reliably better than independent work plus aggregation [Choi 2025; Smit 2024]. A second independent reviewer can add coverage [Hatton 2008]; a conversation between two adds little.

*In the pipeline:* reviewers never see each other's output. The two auditors work in private folders; seat S, when it runs, starts after both have finished. There is no discussion stage and no vote. Disagreement is settled by rerunning evidence.

### III. Different minds, on purpose

Reviewers that share a model share its blind spots, and a judge is kindest to work that resembles its own [Panickssery 2024; Goel 2025; Li 2025b]. Diverse panels outperform a single larger judge per unit cost [Verga 2024].

*In the pipeline:* the audit seats one session from each of two model families (by default Codex and Claude); certification in full mode does the same, and in lite mode uses one session whose model differs from the fixer's. Where only one family is usable, two different models of it take the seats (with Claude Code only this is the default), and the certificate says the review was less independent. The two auditors also read in opposite directions (one forward along the data flow, one backward from each reported number), because focused perspectives find different things than one generic pass [Porter 1995; Basili 1996] and later material receives less scrutiny [Fregnan 2022].

### IV. Judge the code, not the argument

Model reviewers are moved by text. A comment that says the code is correct raises its score; so does a claim of authority [Moon 2026; Jiang 2026; Ye 2025]. Under pushback they give up correct verdicts, and a detailed wrong rebuttal persuades better than a casual right one [Xie 2024; Laban 2023; Kim 2025b; Sharma 2024]. Telling a judge to ignore such text is not enough [Wang 2024b].

*In the pipeline:* certifiers first receive the corrected code with the fixer's notes removed by a script, and the ledger's decisions with the explanations withheld. They write their verdicts. Only then may they open the fixer's reasoning, and a rebuttal counts only if its evidence reruns. The fixer is told not to argue.

### V. Evidence, or it is a note

A finding without evidence is a hypothesis [Guo 2025; Zhao 2026]. Useful review comments are specific and anchored to a line [Bosu 2015; Rahman 2017]; most others are ignored, and style comments are the least reliable of all [Zeng 2025; Sun 2025].

*In the pipeline:* a blocking or should-fix finding must name a saved script and its output, or two lines that contradict each other, or a verbatim textbook sentence with its page. Anything else is a note, at most five, never answered. Style is not reported. Method findings cite a principle card (72 ship with the repository): rules distilled once from sections of the reference library, each quoted to the page.

### VI. Errors are corrected; choices are the author's

Seventy teams given the same data and the same question reached different answers through defensible choices [Silberzahn 2018; Breznau 2022; Botvinik-Nezer 2020]. A pipeline that "corrects" such choices substitutes its own preference for the author's. But code that contradicts its own stated rules is not a choice.

*In the pipeline:* an error is code that does not do what its own comments, its specification or a cited principle say. Errors are corrected with the smallest possible change, one defect per edit, because large and scattered changes are where new defects enter [Mockus 2000; Nagappan 2005; Kamei 2013] and about one human fix in six is itself wrong [Yin 2011]. Choices are never changed; they are listed for the author with the options and what each would do to the results.

### VII. A procedure, not a committee

Agent teams fail at hand-offs, repeat steps, and do not know when to stop [Cemri 2025]. Structured artefacts and a fixed procedure fix much of this [Hong 2024], and a coordinating agent is often unnecessary [Kim 2025; Li 2026].

*In the pipeline:* a shell script is the coordinator. Hand-offs are files with fixed names. Termination is a rule: both certifiers pass, or the round limit is reached, or a stage fails and the run stops with a certificate that says so. Each role receives one packet containing its instructions and all its material, and runs without the user's unrelated tools loaded, because cost is context multiplied by turns and neither needs to be large.

## 3. The shape of a run

![The pipeline in four phases: prepare, audit, fix and verify, finish](figures/pipeline.png)

*Overview of a run. Scripts (grey) prepare the run and check what scripts can check; model sessions (lavender) audit, fix and certify; dashed boxes exist in full mode only. Only a material defect starts another round.* The figure is drawn by `figures/pipeline.py`; the same flow in plain text:

```
 code ──► intake ──► baseline, ──► method ──► audit X ──┐  private folders,
         (script)   data profile  cards       audit C ──┤  evidence + named effect,
                    (script)      (script)   (C holds   │  a check script per finding
                                              the cards)▼
                                  threshold, check reruns, grouping (script)
                                                        │      [full, if a method has no card:
                                                        ▼       S reads the books, writes the card]
                                                      fixer ──► run, compare, rerun checks ──► certify X ──┐
                                                                (script)                       certify C ──┤ material
                                                                                                           ▼ defects only
                                                                                              REPORT.docx  CERTIFICATE.md
```

The script stages use no model at all (intake, baseline and data profile, card matching, threshold and check reruns, comparison, finish). A run with one round uses five model sessions in full mode (two auditors, one fixer, two certifiers) and four in lite; one more when a method has no card (full mode).

### The materiality threshold and where its numbers come from

Only a material defect is `blocking`, can fail a certification or start another round (the rule is in `prompts/COMMON.md`; `cert.py triage` applies it). The criteria: a sign change; a changed conclusion (a test crossing the level the code uses, an interval changing whether it covers the null, a different selection); a reported estimate or its standard error moving by 10% or more, or by one of its own standard errors; a number that is not what its label says; code that fails or is not reproducible.

Basis, criterion by criterion (the studies named here were checked in their own text; `[Hardwicke 2021]`, `[Sadowski 2018b]`, `[Lee 2014]` and `[SEC 1999]` are outside the corpus read in full).

| Criterion | Who uses the same line | What it does not show |
|---|---|---|
| sign; conclusion | Reproducibility studies record a "decision error" when a reanalysed p-value falls on the other side of the level from the reported one [Hardwicke 2021]; statcheck separates an inconsistency from a "gross" one that flips the decision [Nuijten 2016]; the I4R mass reproduction counts a result as reproduced when it keeps its sign and stays significant at 5% [Brodeur 2024]. | Nothing: this is the common definition. |
| size, 10% of the value | Hardwicke et al. class a reproduced value as a "major" discrepancy at a percentage error of 10% or more and "minor" below it (37 of 789 values were major). | They give no reason for 10%. In the other field that uses a 10% rule (change in estimate, epidemiology) a simulation found the right cutoff depends on effect size, sample size and error variance [Lee 2014]. It is a convention. |
| size, one standard error | Replication work reports discrepancies in units of the original standard error [Kohler 2026]. Arithmetic: if the reported estimate is off by b standard errors, its nominal 95% interval covers the corrected value with probability Φ(1.96 − b) − Φ(−1.96 − b): 94.5% at b = 0.2, 92% at 0.5, 83% at 1, 48% at 2. At one standard error the interval has lost most of its meaning; below a fifth it has lost nothing. | Where between 0.2 and 1 the line belongs is a judgment. It is set at 1 because a second, stricter number would start more rounds. |
| two tiers: a number first, then what the number means | Financial audit works the same way: a percentage rule of thumb is a first step only, and a small misstatement is still material when it "changes a loss into income or vice versa" or "masks a change in earnings or other trends" [SEC 1999]. This is why sign, conclusion and meaning are criteria of their own and not left to the size rule. | An analogy from another field, not a test. |
| what changes no output is not reported | Most review comments are not about defects (78 of 570, 14%) [Bacchelli 2013]; a warning nobody acts on is an "effective false positive", and Google allows a code-review check at most 10% of them before it is switched off [Sadowski 2018b]; leakage warnings with negligible effect are ignored by practitioners [Yang 2022]. | These measure what people ignore, not what is safe to ignore. |

One caution from the corpus: a filter that hides findings automatically also hid 22% of true vulnerabilities in one study [Xiong 2026]. So the threshold here never deletes: a defect below it is still fixed once and is listed on the certificate for the author, not declared harmless. No study has tested this threshold on this pipeline.

## 4. What this design does not know

Six assumptions of the design are not established by any study we found:

1. **That two vendors make uncorrelated errors.** Stronger models err more alike, across vendors too [Goel 2025; Kim 2025c]. Two heads from two families are better than two from one; they are not two independent witnesses.
2. **That iterating to a double PASS converges on correct code.** Each round can introduce false findings and drift. Hence the round limit and the mechanical comparison.
3. **That written evidence improves verdicts.** Shown for executed evidence, not for explanations, which models also fabricate [Zhan 2026; Kamoi 2024]. Hence evidence must rerun.
4. **That language models can audit statistical method.** No benchmark exists; the nearest results are discouraging [Zhu 2024; Son 2025]. Textbook grounding is a response, not a proven cure.
5. **That minimal patches are safer for model fixers.** Shown for human changes only.
6. **That a second analyst reduces errors in research at all.** The one direct study found no association [Veldkamp 2014].

And three things no script enforces: that a reviewer truly read every line, that its sixteen answers are true rather than merely present, and that it formed its verdict before reading the argument. `TECHNICAL_NOTES.md` (known weaknesses) lists the rest of what is only asked.

A certificate from this pipeline records what was checked and by whom. It is not a proof.

## 5. How the evidence was gathered

The evidence base is 144 papers read in full, located by searches in December 2026 on multi-agent collaboration, LLM code review and defect detection, LLMs as judges, human code review, and errors in research code. `CONSENSUS.md` keeps a conclusion only where at least two independent studies report a measured result; it holds 20. This is vote-counting, not meta-analysis: directions are more trustworthy than magnitudes, and numbers from different papers are not comparable.

Most LLM evidence concerns general software or text tasks, not statistical scripts; findings about human reviewers may not transfer to models. Entries marked *preprint* had no confirmed peer-reviewed venue when located.

---

## References and sources consulted

Entries cited in the text are given with the key used there; the remaining entries were consulted for the design.

### Errors in research and analysis code

- **[Botvinik-Nezer 2020]** Botvinik-Nezer et al. Variability in the analysis of a single neuroimaging dataset by many teams. *Nature*. https://doi.org/10.1038/s41586-020-2314-9
- **[Breznau 2022]** Breznau et al. Observing many researchers using the same data and hypothesis reveals a hidden universe of uncertainty. *PNAS*. https://doi.org/10.1073/pnas.2203150119
- **[Brodeur 2024]** Brodeur et al. Mass reproducibility and replicability: a new hope. I4R / IZA Discussion Paper 16912. https://docs.iza.org/dp16912.pdf
- **[Hardwicke 2021]** Hardwicke et al. Analytic reproducibility in articles receiving open data badges at the journal Psychological Science: an observational study. *Royal Society Open Science*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7890505
- **[Kohler 2026]** Kohler et al. Read the paper, write the code: agentic reproduction of social-science results. EMNLP 2026. https://arxiv.org/abs/2604.21965
- **[Lee 2014]** Lee. Is a cutoff of 10% appropriate for the change-in-estimate criterion of confounder identification? *Journal of Epidemiology*. https://pmc.ncbi.nlm.nih.gov/articles/PMC3983286/
- **[SEC 1999]** U.S. Securities and Exchange Commission. Staff Accounting Bulletin No. 99: Materiality. https://www.sec.gov/interps/account/sab99.htm
- **[Brown 2018]** Brown, Kaiser & Allison. Issues with data and analyses: errors, underlying themes, and potential solutions. *PNAS*. https://doi.org/10.1073/pnas.1708279115
- **[Chang 2015]** Chang & Li. Is economics research replicable? Sixty published papers from thirteen journals say "usually not". FEDS Working Paper.
- **[Eklund 2016]** Eklund, Nichols & Knutsson. Cluster failure: why fMRI inferences for spatial extent have inflated false-positive rates. *PNAS*.
- **[Galiani 2026]** Galiani et al. AI agents and prompt engineering in econometric coding. NBER Working Paper 35588 (*not peer-reviewed*). https://www.nber.org/papers/w35588
- **[Herndon 2014]** Herndon, Ash & Pollin. Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff. *Cambridge Journal of Economics* 38(2).
- **[Kapoor 2023]** Kapoor & Narayanan. Leakage and the reproducibility crisis in machine-learning-based science. *Patterns*. https://doi.org/10.1016/j.patter.2023.100804
- **[Makin 2019]** Makin & Orban de Xivry. Ten common statistical mistakes to watch out for when writing or reviewing a manuscript. *eLife*. https://elifesciences.org/articles/48175
- **[Nieuwenhuis 2011]** Nieuwenhuis, Forstmann & Wagenmakers. Erroneous analyses of interactions in neuroscience: a problem of significance. *Nature Neuroscience*. https://doi.org/10.1038/nn.2886
- **[Nuijten 2016]** Nuijten et al. The prevalence of statistical reporting errors in psychology (1985–2013). *Behavior Research Methods*. https://doi.org/10.3758/s13428-015-0664-2
- **[Pérignon 2024]** Pérignon et al. Computational reproducibility in finance: evidence from 1,000 tests. *Review of Financial Studies*. https://doi.org/10.1093/rfs/hhae029
- **[Pimentel 2019]** Pimentel et al. A large-scale study about quality and reproducibility of Jupyter notebooks. *MSR*.
- **[Silberzahn 2018]** Silberzahn et al. Many analysts, one data set. *Advances in Methods and Practices in Psychological Science*. https://doi.org/10.1177/2515245917747646
- **[Stodden 2018]** Stodden, Seiler & Ma. An empirical analysis of journal policy effectiveness for computational reproducibility. *PNAS*.
- **[Trisovic 2022]** Trisovic et al. A large-scale study on research code quality and execution. *Scientific Data*. https://doi.org/10.1038/s41597-022-01143-6
- **[Veldkamp 2014]** Veldkamp et al. Statistical reporting errors and collaboration on statistical analyses in psychological science. *PLOS ONE*. https://doi.org/10.1371/journal.pone.0114876
- **[Yang 2022]** Yang et al. Data leakage in notebooks: static detection and better processes. *ASE*. https://arxiv.org/abs/2209.03345
- **[Ziemann 2016]** Ziemann, Eren & El-Osta. Gene name errors are widespread in the scientific literature. *Genome Biology*. https://doi.org/10.1186/s13059-016-1044-7
- **[Zhu 2024]** Zhu et al. Are large language models good statisticians? (StatQA). *NeurIPS Datasets & Benchmarks*. https://arxiv.org/abs/2406.07815
- **[Son 2025]** Son et al. When AI co-scientists fail: SPOT, a benchmark for automated verification of scientific research. *Preprint*. https://arxiv.org/abs/2505.11855

### Human code review and software inspection

- **[Bacchelli 2013]** Bacchelli & Bird. Expectations, outcomes, and challenges of modern code review. *ICSE*. https://doi.org/10.1109/ICSE.2013.6606617
- **[Basili 1987]** Basili & Selby. Comparing the effectiveness of software testing strategies. *IEEE TSE*. https://doi.org/10.1109/TSE.1987.232881
- **[Basili 1996]** Basili et al. The empirical investigation of perspective-based reading. *Empirical Software Engineering*. https://doi.org/10.1007/BF00368702
- **[Baum 2019]** Baum et al. Associating working memory capacity and code change ordering with code review performance. *Empirical Software Engineering*. https://doi.org/10.1007/s10664-018-9676-8
- **[Bavota 2015]** Bavota & Russo. Four eyes are better than two: on the impact of code reviews on software quality. *ICSME*. https://doi.org/10.1109/ICSM.2015.7332454
- **[Beller 2014]** Beller et al. Modern code reviews in open-source projects: which problems do they fix? *MSR*. https://doi.org/10.1145/2597073.2597082
- **[Bosu 2015]** Bosu, Greiler & Bird. Characteristics of useful code reviews: an empirical study at Microsoft. *MSR*. https://doi.org/10.1109/MSR.2015.21
- **[Fagan 1976]** Fagan. Design and code inspections to reduce errors in program development. *IBM Systems Journal*. https://doi.org/10.1147/sj.153.0182
- **[Fregnan 2022]** Fregnan et al. First come first served: the impact of file position on code review. *FSE*. https://arxiv.org/abs/2208.04259
- **[Gonçalves 2022]** Gonçalves et al. Do explicit review strategies improve code review performance? *Empirical Software Engineering*. https://doi.org/10.1007/s10664-022-10123-8
- **[Gu 2010]** Gu et al. Has the bug really been fixed? *ICSE*. https://doi.org/10.1145/1806799.1806812
- **[Hatton 2008]** Hatton. Testing the value of checklists in code inspections. *IEEE Software*. https://doi.org/10.1109/MS.2008.100
- **[Johnson 1998]** Johnson & Tjahjono. Does every inspection really need a meeting? *Empirical Software Engineering*. https://doi.org/10.1023/A:1009787822215
- **[Kamei 2013]** Kamei et al. A large-scale empirical study of just-in-time quality assurance. *IEEE TSE*. https://doi.org/10.1109/TSE.2012.70
- **[Kemerer 2009]** Kemerer & Paulk. The impact of design and code reviews on software quality. *IEEE TSE*. https://doi.org/10.1109/TSE.2009.27
- **[Mäntylä 2009]** Mäntylä & Lassenius. What types of defects are really discovered in code reviews? *IEEE TSE*.
- **[McIntosh 2014]** McIntosh et al. The impact of code review coverage and code review participation on software quality. *MSR*. https://doi.org/10.1145/2597073.2597076
- **[Mockus 2000]** Mockus & Weiss. Predicting risk of software changes. *Bell Labs Technical Journal*. https://doi.org/10.1002/bltj.2229
- **[Nagappan 2005]** Nagappan & Ball. Use of relative code churn measures to predict system defect density. *ICSE*. https://doi.org/10.1145/1062455.1062514
- **[Porter 1995]** Porter, Votta & Basili. Comparing detection methods for software requirements inspections: a replicated experiment. *IEEE TSE*.
- **[Purushothaman 2005]** Purushothaman & Perry. Toward understanding the rhetoric of small source code changes. *IEEE TSE*. https://doi.org/10.1109/TSE.2005.74
- **[Rahman 2017]** Rahman, Roy & Kula. Predicting usefulness of code review comments using textual features and developer experience. *MSR*. https://arxiv.org/abs/1807.04485
- **[Rigby 2013]** Rigby & Bird. Convergent contemporary software peer review practices. *FSE*. https://doi.org/10.1145/2491411.2491444
- **[Runeson 2006]** Runeson et al. What do we know about defect detection methods? *IEEE Software*. https://doi.org/10.1109/MS.2006.89
- **[Sadowski 2018]** Sadowski et al. Modern code review: a case study at Google. *ICSE-SEIP*. https://doi.org/10.1145/3183519.3183525
- **[Sadowski 2018b]** Sadowski et al. Lessons from building static analysis tools at Google. *Communications of the ACM* 61(4). https://cacm.acm.org/magazines/2018/4/226371-lessons-from-building-static-analysis-tools-at-google/pdf
- **[Spadini 2020]** Spadini et al. Primers or reminders? The effects of existing review comments on code review. *ICSE*. https://doi.org/10.1145/3377811.3380385
- **[Votta 1993]** Votta. Does every inspection need a meeting? *FSE*. https://doi.org/10.1145/256428.167070
- **[Yin 2011]** Yin et al. How do fixes become bugs? *FSE*.

### LLM code review, defect detection and repair

- **[Cihan 2025]** Cihan et al. Evaluating large language models for code review. *Preprint*. https://arxiv.org/abs/2505.20206
- **[Ding 2025]** Ding et al. Vulnerability detection with code language models: how far are we? (PrimeVul). *ICSE*.
- **[Du 2026]** Du et al. Reducing false positives in static bug detection with LLMs. *ICSE-SEIP*. https://arxiv.org/abs/2601.18844
- **[Guo 2025]** Guo et al. RepoAudit: an autonomous LLM-agent for repository-level code auditing. *ICML*. https://proceedings.mlr.press/v267/guo25n.html
- **[Jin 2026]** Jin & Chen. Are LLMs reliable code reviewers? Systematic overcorrection in requirement conformance judgement. *Preprint*. https://arxiv.org/abs/2603.00539
- **[Li 2025]** Li et al. BugLens. *ASE*. https://arxiv.org/abs/2504.11711
- **[Lu 2025]** Lu et al. Towards practical defect-focused automated code review. *ICML*. https://proceedings.mlr.press/v267/lu25f.html
- **[Mündler 2024]** Mündler et al. SWT-Bench: testing and validating real-world bug-fixes with code agents. *NeurIPS*. https://arxiv.org/abs/2406.12952
- **[Olausson 2024]** Olausson et al. Is self-repair a silver bullet for code generation? *ICLR*. https://arxiv.org/abs/2306.09896
- **[Olewicki 2024]** Olewicki et al. Impact of LLM-based review comment generation in practice. *Preprint*. https://arxiv.org/abs/2411.07091
- **[Xiong 2026]** Xiong & Zhang. Sifting the noise: a comparative study of LLM agents in vulnerability false positive filtering. ISSTA 2026. https://arxiv.org/abs/2601.22952
- **[Štorek 2026]** Štorek et al. Sense and sensitivity: examining the influence of semantic recall on long-context code reasoning. *ACL*. https://arxiv.org/abs/2505.13353
- **[Sun 2024]** Sun et al. GPTScan: detecting logic vulnerabilities in smart contracts by combining GPT with program analysis. *ICSE*. https://arxiv.org/abs/2308.03314
- **[Sun 2025]** Sun et al. BitsAI-CR: automated code review via LLM in practice. *FSE Industry*. https://arxiv.org/abs/2501.15134
- **[Tufano 2024]** Tufano et al. Code review automation: strengths and weaknesses of the state of the art. *IEEE TSE*. https://arxiv.org/abs/2401.05136
- **[Ullah 2024]** Ullah et al. LLMs cannot reliably identify and reason about security vulnerabilities (yet?). *IEEE S&P*. https://arxiv.org/abs/2312.12575
- **[Wang 2024]** Wang et al. LLMDFA: analyzing dataflow in code with large language models. *NeurIPS*. https://arxiv.org/abs/2402.10754
- **[Wang 2026]** Wang et al. Are "solved issues" in SWE-bench really solved correctly? *ICSE*. https://arxiv.org/abs/2503.15223
- **[Yu 2025]** Yu et al. UTBoost: rigorous evaluation of coding agents on SWE-bench. *ACL*. https://aclanthology.org/2025.acl-long.189
- **[Zeng 2025]** Zeng et al. SWR-Bench: assessing LLM performance in real-world code review. *Preprint*. https://arxiv.org/abs/2509.01494
- **[Zhan 2026]** Zhan et al. How reliable is LLM-as-judge for patch correctness assessment? *ESEM*.
- **[Zhao 2026]** Zhao et al. AnyPoC: universal proof-of-concept test generation for scalable LLM-based bug detection. *Preprint*. https://arxiv.org/abs/2604.11950

### Language models as judges and verifiers

- **[Dorner 2025]** Dorner et al. Limits to scalable evaluation at the frontier: LLM as judge won't beat twice the data. *ICLR*. https://arxiv.org/abs/2410.13341
- **[Doddapaneni 2024]** Doddapaneni et al. Finding blind spots in evaluator LLMs with interpretable checklists. *EMNLP*. https://arxiv.org/abs/2406.13439
- **[Goel 2025]** Goel et al. Great models think alike and this undermines AI oversight. *ICML*. https://proceedings.mlr.press/v267/goel25b.html
- **[Huang 2024]** Huang et al. Large language models cannot self-correct reasoning yet. *ICLR*. https://arxiv.org/abs/2310.01798
- **[Jain 2025]** Jain et al. Beyond consensus: mitigating the agreeableness bias in LLM judge evaluations. *Preprint*. https://arxiv.org/abs/2510.11822
- **[Jiang 2026]** Jiang et al. CodeJudgeBench: benchmarking LLM-as-a-judge for coding tasks. *ACL*. https://arxiv.org/abs/2507.10535
- **[Kamoi 2024]** Kamoi et al. Evaluating LLMs at detecting errors in LLM responses (ReaLMistake). *COLM*. https://arxiv.org/abs/2404.03602
- **[Kim 2025b]** Kim & Khashabi. Challenging the evaluator: LLM sycophancy under user rebuttal. *Findings of EMNLP*. https://arxiv.org/abs/2509.16533
- **[Kim 2025c]** Kim et al. Correlated errors in large language models. *ICML*. https://arxiv.org/abs/2506.07962
- **[Krumdick 2025]** Krumdick et al. No free labels: limitations of LLM-as-a-judge without human grounding. *Preprint*. https://arxiv.org/abs/2503.05061
- **[Laban 2023]** Laban et al. Are you sure? Challenging LLMs leads to performance drops in the FlipFlop experiment. *Preprint*. https://arxiv.org/abs/2311.08596
- **[Levy 2024]** Levy, Jacoby & Goldberg. Same task, more tokens: the impact of input length on the reasoning performance of LLMs. *ACL*. https://arxiv.org/abs/2402.14848
- **[Li 2025b]** Li et al. Preference leakage: a contamination problem in LLM-as-a-judge. *Preprint*. https://arxiv.org/abs/2502.01534
- **[Liu 2023]** Liu & Shah. ReviewerGPT? An exploratory study on using large language models for paper reviewing. *Preprint*. https://arxiv.org/abs/2306.00622
- **[Min 2023]** Min et al. FActScore: fine-grained atomic evaluation of factual precision. *EMNLP*. https://arxiv.org/abs/2305.14251
- **[Moon 2026]** Moon et al. Don't judge code by its cover: exploring biases in LLM judges for code evaluation. *Findings of EACL*. https://arxiv.org/abs/2505.16222
- **[Panickssery 2024]** Panickssery, Bowman & Feng. LLM evaluators recognize and favor their own generations. *NeurIPS*. https://arxiv.org/abs/2404.13076
- **[Raina 2024]** Raina, Liusie & Gales. Is LLM-as-a-judge robust? Investigating universal adversarial attacks on zero-shot LLM assessment. *EMNLP*. https://arxiv.org/abs/2402.14016
- **[Sharma 2024]** Sharma et al. Towards understanding sycophancy in language models. *ICLR*. https://arxiv.org/abs/2310.13548
- **[Stechly 2025]** Stechly, Valmeekam & Kambhampati. On the self-verification limitations of large language models on reasoning and planning tasks. *ICLR*. https://arxiv.org/abs/2402.08115
- **[Tan 2025]** Tan et al. JudgeBench: a benchmark for evaluating LLM-based judges. *ICLR*. https://arxiv.org/abs/2410.12784
- **[Thakur 2025]** Thakur et al. Judging the judges: evaluating alignment and vulnerabilities in LLMs-as-judges. *GEM*. https://arxiv.org/abs/2406.12624
- **[Verga 2024]** Verga et al. Replacing judges with juries: evaluating LLM generations with a panel of diverse models. *Preprint*. https://arxiv.org/abs/2404.18796
- **[Wang 2024b]** Wang et al. Large language models are not fair evaluators. *ACL*. https://arxiv.org/abs/2305.17926
- **[Xie 2024]** Xie et al. Ask again, then fail: large language models' vacillations in judgment. *ACL*. https://arxiv.org/abs/2310.02174
- **[Yamauchi 2026]** Yamauchi et al. An empirical study of LLM-as-a-judge: how design choices impact evaluation reliability. *GEM*. https://arxiv.org/abs/2506.13639
- **[Ye 2025]** Ye et al. Justice or prejudice? Quantifying biases in LLM-as-a-judge. *ICLR*. https://arxiv.org/abs/2410.02736
- **[Zeng 2024]** Zeng et al. Evaluating large language models at evaluating instruction following (LLMBar). *ICLR*. https://arxiv.org/abs/2310.07641

### Multi-agent collaboration

- **[Cemri 2025]** Cemri et al. Why do multi-agent LLM systems fail? *NeurIPS*. https://arxiv.org/abs/2503.13657
- **[Choi 2025]** Choi et al. Debate or vote: which yields better decisions in multi-agent large language models? *NeurIPS*. https://arxiv.org/abs/2508.17536
- **[Hong 2024]** Hong et al. MetaGPT: meta programming for a multi-agent collaborative framework. *ICLR*. https://arxiv.org/abs/2308.00352
- **[Khan 2024]** Khan et al. Debating with more persuasive LLMs leads to more truthful answers. *ICML*. https://proceedings.mlr.press/v235/khan24a.html
- **[Kim 2025]** Kim et al. Towards a science of scaling agent systems. *Preprint*. https://arxiv.org/abs/2512.08296
- **[Li 2026]** Li et al. When single agent is enough. *Preprint*.
- **[Ma 2025]** Ma et al. Judging with many minds: do more perspectives mean less prejudice? *Findings of EMNLP*. https://arxiv.org/abs/2505.19477
- **[Smit 2024]** Smit et al. Should we be going MAD? A look at multi-agent debate strategies for LLMs. *ICML*. https://proceedings.mlr.press/v235/smit24a.html
- **[Weng 2025]** Weng et al. Do as we do, not as you think: the conformity of large language models. *ICLR*. https://arxiv.org/abs/2501.13381
- **[Wynn 2025]** Wynn et al. Talk isn't always cheap: understanding failure modes in multi-agent debate. *ICML Workshop*. https://arxiv.org/abs/2509.05396
- **[Zhang 2025]** Zhang et al. Cut the crap: an economical communication pipeline for LLM-based multi-agent systems. *ICLR*. https://arxiv.org/abs/2410.02506

The reference library is described in `LIBRARY.md`.
