# Design literature

The 144 papers behind the design of Cerberus in Silico, each read in full. What the pipeline takes from them is in `skills/cerberus-in-silico/docs/CONSENSUS.md` (20 conclusions, each resting on at least two independent studies, with the evidence against) and `docs/DESIGN.md`.

This folder holds our own notes, not the papers: `analysis/summaries/` has one structured summary per paper (question, setting, numbered arguments with the page each rests on), and `analysis/CLAIMS.csv` the 6,817 claims taken from them, which the consensus cites by paper and argument number (e.g. *Kohler_2026 A12*). The papers themselves are at the links below.

Selection: published in a top venue (acceptance confirmed by a proceedings DOI, an OpenReview record, the ACL Anthology or the proceedings site) and bearing directly on the design. A few are listed with the venue their supplied metadata gives although the copy read was a preprint; the summary of each says so.

## Errors in research and analysis code (13)

| paper | venue | notes |
|---|---|---|
| Martin Bertran, Riccardo Fogliato, Zhiwei Steven Wu. [Many AI Analysts, One Dataset: Navigating the Agentic Data Science Multiverse](https://arxiv.org/abs/2602.18710) | PNAS, 2026 | [Bertran_2026](analysis/summaries/1_research_code_errors/Bertran_2026.md) |
| A. Brodeur et al. [AI-assisted teams outperform AI-led teams but not human-only teams in assessing research reproducibility in quantitative social science](https://doi.org/10.17863/cam.132739) | PNAS, 2026 | [Brodeur_2026b](analysis/summaries/1_research_code_errors/Brodeur_2026b.md) |
| Taha Draoui; M. Mkaouer; C. D. Newman. [Improving Data Leakage Detection in Machine Learning Notebooks through Static Slicing and Structured LLM Prompts](https://doi.org/10.1145/3808199) | FSE 2026 (Proc. ACM Softw. Eng. 3, FSE) | [Draoui_2026](analysis/summaries/1_research_code_errors/Draoui_2026.md) |
| Jin Du et al. [Ice Cream Doesn't Cause Drowning: Benchmarking LLMs Against Statistical Pitfalls in Causal Inference](https://arxiv.org/abs/2505.13770) | ICLR 2026 | [Du_2026b](analysis/summaries/1_research_code_errors/Du_2026b.md) |
| Ken Gu et al. [BLADE: Benchmarking Language Model Agents for Data-Driven Science](https://arxiv.org/abs/2408.09667) | Findings of EMNLP 2024 | [Gu_2024](analysis/summaries/1_research_code_errors/Gu_2024.md) |
| Chuxuan Hu et al. [REPRO-Bench: Can Agentic AI Systems Assess the Reproducibility of Social Science Research?](https://arxiv.org/abs/2507.18901) | Findings of ACL 2025 | [Hu_2025](analysis/summaries/1_research_code_errors/Hu_2025.md) |
| Benjamin Kohler et al. [Read the Paper, Write the Code: Agentic Reproduction of Social-Science Results](https://arxiv.org/abs/2604.21965) | EMNLP 2026 | [Kohler_2026](analysis/summaries/1_research_code_errors/Kohler_2026.md) |
| Shanda Li et al. [ReproRepo: Scaling Reproducibility Audits with GitHub Repository Issues](https://arxiv.org/abs/2606.18237) | EMNLP 2026 | [Li_2026b](analysis/summaries/1_research_code_errors/Li_2026b.md) |
| Zifeng Wang; Benjamin P. Danek; Ziwei Yang; Zheng Chen; Ji-Meng Sun. [Making large language models reliable data science programming copilots for biomedical research](https://doi.org/10.1038/s41551-025-01587-2) | Nature Biomedical Engineering, 2026 | [Wang_2026b](analysis/summaries/1_research_code_errors/Wang_2026b.md) |
| Yang et al. [Data leakage in notebooks: static detection and better processes](https://arxiv.org/abs/2209.03345) | ASE | [Yang_2022](analysis/summaries/1_research_code_errors/Yang_2022.md) |
| Qiuhai Zeng et al. [AIRepr: An Analyst-Inspector Framework for Evaluating Reproducibility of LLMs in Data Science](https://arxiv.org/abs/2502.16395) | Findings of EMNLP 2025 | [Zeng_2025b](analysis/summaries/1_research_code_errors/Zeng_2025b.md) |
| Linhao Zhang et al. [PaperRepro: Automated Computational Reproducibility Assessment for Social Science Papers](https://arxiv.org/abs/2603.00058) | KDD 2026 | [Zhang_2026](analysis/summaries/1_research_code_errors/Zhang_2026.md) |
| Zhu et al. [Are large language models good statisticians? (StatQA)](https://arxiv.org/abs/2406.07815) | NeurIPS Datasets & Benchmarks | [Zhu_2024](analysis/summaries/1_research_code_errors/Zhu_2024.md) |

## Human code review and software inspection (17)

| paper | venue | notes |
|---|---|---|
| Bacchelli & Bird. [Expectations, outcomes, and challenges of modern code review](https://doi.org/10.1109/ICSE.2013.6606617) | ICSE | [Bacchelli_2013](analysis/summaries/2_human_code_review/Bacchelli_2013.md) |
| Basili & Selby. [Comparing the effectiveness of software testing strategies](https://doi.org/10.1109/TSE.1987.232881) | IEEE TSE | [Basili_1987](analysis/summaries/2_human_code_review/Basili_1987.md) |
| Larissa Braz et al. [Less is More: Supporting Developers in Vulnerability Detection during Code Review](https://arxiv.org/abs/2202.04586) | ICSE 2022 | [Braz_2022](analysis/summaries/2_human_code_review/Braz_2022.md) |
| Fregnan et al. [First come first served: the impact of file position on code review](https://arxiv.org/abs/2208.04259) | FSE | [Fregnan_2022](analysis/summaries/2_human_code_review/Fregnan_2022.md) |
| Gu et al. [Has the bug really been fixed?](https://doi.org/10.1145/1806799.1806812) | ICSE | [Gu_2010](analysis/summaries/2_human_code_review/Gu_2010.md) |
| Kamei et al. [A large-scale empirical study of just-in-time quality assurance](https://doi.org/10.1109/TSE.2012.70) | IEEE TSE | [Kamei_2013](analysis/summaries/2_human_code_review/Kamei_2013.md) |
| Kemerer & Paulk. [The impact of design and code reviews on software quality](https://doi.org/10.1109/TSE.2009.27) | IEEE TSE | [Kemerer_2009](analysis/summaries/2_human_code_review/Kemerer_2009.md) |
| Nagappan & Ball. [Use of relative code churn measures to predict system defect density](https://doi.org/10.1145/1062455.1062514) | ICSE | [Nagappan_2005](analysis/summaries/2_human_code_review/Nagappan_2005.md) |
| Porter, Votta & Basili. [Comparing detection methods for software requirements inspections: a replicated experiment](https://doi.org/10.1109/32.391380) | IEEE TSE (this file: University of Maryland technical-report version from the DRUM repository) | [Porter_1995](analysis/summaries/2_human_code_review/Porter_1995.md) |
| Purushothaman & Perry. [Toward understanding the rhetoric of small source code changes](https://doi.org/10.1109/TSE.2005.74) | IEEE TSE | [Purushothaman_2005](analysis/summaries/2_human_code_review/Purushothaman_2005.md) |
| Md Shamimur Rahman, Zadia Codabux, Chanchal K. Roy. [Breaking the Alphabet: Rethinking File Ordering in Code Review](https://arxiv.org/abs/2609.04207) | ICSE 2026 | [Rahman_2026](analysis/summaries/2_human_code_review/Rahman_2026.md) |
| Rigby & Bird. [Convergent contemporary software peer review practices](https://doi.org/10.1145/2491411.2491444) | FSE | [Rigby_2013](analysis/summaries/2_human_code_review/Rigby_2013.md) |
| Sadowski et al. [Modern code review: a case study at Google](https://doi.org/10.1145/3183519.3183525) | ICSE-SEIP | [Sadowski_2018](analysis/summaries/2_human_code_review/Sadowski_2018.md) |
| Neha Singh; Francesco Sovrano; V. Hellendoorn; Alberto Bacchelli. [The Effect of Complexity and Provenance on Code Review Decisions: Evidence from a Controlled Experiment](https://doi.org/10.1145/3808165) | FSE 2026 (Proc. ACM Softw. Eng. 3, FSE) | [Singh_2026](analysis/summaries/2_human_code_review/Singh_2026.md) |
| Spadini et al. [Primers or reminders? The effects of existing review comments on code review](https://doi.org/10.1145/3377811.3380385) | ICSE | [Spadini_2020](analysis/summaries/2_human_code_review/Spadini_2020.md) |
| Votta. [Does every inspection need a meeting?](https://doi.org/10.1145/256428.167070) | FSE | [Votta_1993](analysis/summaries/2_human_code_review/Votta_1993.md) |
| Yin et al. [How do fixes become bugs?](https://doi.org/10.1145/2025113.2025121) | FSE | [Yin_2011](analysis/summaries/2_human_code_review/Yin_2011.md) |

## LLM code review, defect detection and repair (38)

| paper | venue | notes |
|---|---|---|
| Chris Adams et al. [Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency](https://arxiv.org/abs/2605.30208) | ASE 2026 | [Adams_2026](analysis/summaries/3_llm_code_review/Adams_2026.md) |
| Xinyun Chen et al. [Teaching Large Language Models to Self-Debug](https://arxiv.org/abs/2304.05128) | ICLR 2024 | [Chen_2024](analysis/summaries/3_llm_code_review/Chen_2024.md) |
| Umut Cihan et al. [Automated Code Review In Practice](https://arxiv.org/abs/2412.18531) | ICSE-SEIP 2025 | [Cihan_2025b](analysis/summaries/3_llm_code_review/Cihan_2025b.md) |
| Giuseppe Crupi et al. [On the Effectiveness of LLM-as-a-judge for Code Generation and Summarization](https://arxiv.org/abs/2507.16587) | IEEE Transactions on Software Engineering, 2025 | [Crupi_2025](analysis/summaries/3_llm_code_review/Crupi_2025.md) |
| Ding et al. [Vulnerability detection with code language models: how far are we? (PrimeVul)](https://doi.org/10.1109/icse55347.2025.00038) | ICSE | [Ding_2025](analysis/summaries/3_llm_code_review/Ding_2025.md) |
| Du et al. [Reducing false positives in static bug detection with LLMs](https://arxiv.org/abs/2601.18844) | ICSE-SEIP | [Du_2026](analysis/summaries/3_llm_code_review/Du_2026.md) |
| Guo et al. [RepoAudit: an autonomous LLM-agent for repository-level code auditing](https://proceedings.mlr.press/v267/guo25n.html) | ICML | [Guo_2025](analysis/summaries/3_llm_code_review/Guo_2025.md) |
| Junda He et al. [LLM-as-a-Judge for Software Engineering: Literature Review, Vision, and the Road Ahead](https://arxiv.org/abs/2510.24367) | ACM TOSEM, 2026 | [He_2026](analysis/summaries/3_llm_code_review/He_2026.md) |
| Hao-Nan Li; Yu Hao; Yi-Zhuo Zhai; Zhi-Yun Qian. [Enhancing Static Analysis for Practical Bug Detection: An LLM-Integrated Approach](https://doi.org/10.1145/3649828) | Proceedings of the ACM on Programming Languages, 2024 | [Li_2024b](analysis/summaries/3_llm_code_review/Li_2024b.md) |
| Li et al. [BugLens](https://arxiv.org/abs/2504.11711) | ASE | [Li_2025](analysis/summaries/3_llm_code_review/Li_2025.md) |
| Ziyang Li, Saikat Dutta, Mayur Naik. [IRIS: LLM-Assisted Static Analysis for Detecting Security Vulnerabilities](https://arxiv.org/abs/2405.17238) | ICLR 2025 | [Li_2025c](analysis/summaries/3_llm_code_review/Li_2025c.md) |
| Fengjie Li et al. [LLM-based Vulnerability Detection at Project Scale: An Empirical Study](https://arxiv.org/abs/2601.19239) | IEEE Transactions on Software Engineering, 2026 | [Li_2026c](analysis/summaries/3_llm_code_review/Li_2026c.md) |
| Shanchao Liang, Spandan Garg, Roshanak Zilouchian Moghaddam. [The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason](https://arxiv.org/abs/2506.12286) | ICSE-SEIP 2026 | [Liang_2026](analysis/summaries/3_llm_code_review/Liang_2026.md) |
| Jiawei Liu et al. [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/abs/2305.01210) | NeurIPS 2023 | [Liu_2023b](analysis/summaries/3_llm_code_review/Liu_2023b.md) |
| Lu et al. [Towards practical defect-focused automated code review](https://proceedings.mlr.press/v267/lu25f.html) | ICML | [Lu_2025](analysis/summaries/3_llm_code_review/Lu_2025.md) |
| Mündler et al. [SWT-Bench: testing and validating real-world bug-fixes with code agents](https://arxiv.org/abs/2406.12952) | NeurIPS | [Mundler_2024](analysis/summaries/3_llm_code_review/Mundler_2024.md) |
| Olausson et al. [Is self-repair a silver bullet for code generation?](https://arxiv.org/abs/2306.09896) | ICLR | [Olausson_2024](analysis/summaries/3_llm_code_review/Olausson_2024.md) |
| Niklas Risse, Jing Liu, Marcel Böhme. [Top Score on the Wrong Exam: On Benchmarking in Machine Learning for Vulnerability Detection](https://arxiv.org/abs/2408.12986) | ISSTA 2025 (Proc. ACM Softw. Eng.) | [Risse_2025](analysis/summaries/3_llm_code_review/Risse_2025.md) |
| Pat Rondon et al. [Evaluating Agent-based Program Repair at Google](https://arxiv.org/abs/2501.07531) | ICSE-SEIP 2025 | [Rondon_2025](analysis/summaries/3_llm_code_review/Rondon_2025.md) |
| Štorek et al. [Sense and sensitivity: examining the influence of semantic recall on long-context code reasoning](https://arxiv.org/abs/2505.13353) | ACL | [Storek_2026](analysis/summaries/3_llm_code_review/Storek_2026.md) |
| Sun et al. [GPTScan: detecting logic vulnerabilities in smart contracts by combining GPT with program analysis](https://arxiv.org/abs/2308.03314) | ICSE | [Sun_2024](analysis/summaries/3_llm_code_review/Sun_2024.md) |
| Sun et al. [BitsAI-CR: automated code review via LLM in practice](https://arxiv.org/abs/2501.15134) | FSE Industry | [Sun_2025](analysis/summaries/3_llm_code_review/Sun_2025.md) |
| Xunzhu Tang et al. [CodeAgent: Autonomous Communicative Agents for Code Review](https://arxiv.org/abs/2402.02172) | EMNLP 2024 | [Tang_2024](analysis/summaries/3_llm_code_review/Tang_2024.md) |
| Kla Tantithamthavorn et al. [RovoDev Code Reviewer: A Large-Scale Online Evaluation of LLM-based Code Review Automation at Atlassian](https://arxiv.org/abs/2601.01129) | ICSE-SEIP 2026 | [Tantithamthavorn_2026](analysis/summaries/3_llm_code_review/Tantithamthavorn_2026.md) |
| Weixi Tong, Tianyi Zhang. [CodeJudge: Evaluating Code Generation with Large Language Models](https://arxiv.org/abs/2410.02184) | EMNLP 2024 | [Tong_2024](analysis/summaries/3_llm_code_review/Tong_2024.md) |
| Tufano et al. [Code review automation: strengths and weaknesses of the state of the art](https://arxiv.org/abs/2401.05136) | IEEE TSE | [Tufano_2024](analysis/summaries/3_llm_code_review/Tufano_2024.md) |
| Rosalia Tufano et al. [Deep Learning-based Code Reviews: A Paradigm Shift or a Double-Edged Sword?](https://arxiv.org/abs/2411.11401) | ICSE 2025 | [Tufano_2025](analysis/summaries/3_llm_code_review/Tufano_2025.md) |
| Ullah et al. [LLMs cannot reliably identify and reason about security vulnerabilities (yet?)](https://arxiv.org/abs/2312.12575) | IEEE S&P | [Ullah_2024](analysis/summaries/3_llm_code_review/Ullah_2024.md) |
| Wang et al. [LLMDFA: analyzing dataflow in code with large language models](https://arxiv.org/abs/2402.10754) | NeurIPS | [Wang_2024](analysis/summaries/3_llm_code_review/Wang_2024.md) |
| Ruiqi Wang et al. [Can LLMs Replace Human Evaluators? An Empirical Study of LLM-as-a-Judge in Software Engineering](https://arxiv.org/abs/2502.06193) | ISSTA 2025 (Proc. ACM Softw. Eng.) | [Wang_2025](analysis/summaries/3_llm_code_review/Wang_2025.md) |
| Wang et al. [Are "solved issues" in SWE-bench really solved correctly?](https://arxiv.org/abs/2503.15223) | ICSE | [Wang_2026](analysis/summaries/3_llm_code_review/Wang_2026.md) |
| Ratnadira Widyasari et al. [Let the Trial Begin: A Mock-Court Approach to Vulnerability Detection using LLM-Based Agents](https://arxiv.org/abs/2505.10961) | ICSE 2026 | [Widyasari_2026](analysis/summaries/3_llm_code_review/Widyasari_2026.md) |
| Yunpeng Xiong, Ting Zhang. [Sifting the Noise: A Comparative Study of LLM Agents in Vulnerability False Positive Filtering](https://arxiv.org/abs/2601.22952) | ISSTA 2026 (Proc. ACM Softw. Eng.) | [Xiong_2026](analysis/summaries/3_llm_code_review/Xiong_2026.md) |
| Yu et al. [UTBoost: rigorous evaluation of coding agents on SWE-bench](https://aclanthology.org/2025.acl-long.189) | ACL | [Yu_2025](analysis/summaries/3_llm_code_review/Yu_2025.md) |
| Zeng et al. [SWR-Bench: assessing LLM performance in real-world code review](https://arxiv.org/abs/2509.01494) | Preprint | [Zeng_2025](analysis/summaries/3_llm_code_review/Zeng_2025.md) |
| Junda Zhao, Shurui Zhou, Eldan Cohen. [Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests](https://arxiv.org/abs/2607.22883) | ISSTA 2026 (Proc. ACM Softw. Eng.) | [Zhao_2026b](analysis/summaries/3_llm_code_review/Zhao_2026b.md) |
| Dewu Zheng et al. [From Static to Dynamic: Benchmarking Real-World Code Review with MCR-Bench](https://arxiv.org/abs/2608.27442) | ISSTA 2026 (Proc. ACM Softw. Eng.) | [Zheng_2026](analysis/summaries/3_llm_code_review/Zheng_2026.md) |
| Ziqian Zhong, Aditi Raghunathan, Nicholas Carlini. [ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](https://arxiv.org/abs/2510.20270) | ICLR 2026 | [Zhong_2026b](analysis/summaries/3_llm_code_review/Zhong_2026b.md) |

## Language models as judges and verifiers (46)

| paper | venue | notes |
|---|---|---|
| Anna Bavaresco et al. [LLMs instead of Human Judges? A Large Scale Empirical Study across 20 NLP Evaluation Tasks](https://arxiv.org/abs/2406.18403) | ACL 2025 | [Bavaresco_2025](analysis/summaries/4_llm_as_judge/Bavaresco_2025.md) |
| Nitay Calderon, Roi Reichart, Rotem Dror. [The Alternative Annotator Test for LLM-as-a-Judge: How to Statistically Justify Replacing Human Annotators with LLMs](https://arxiv.org/abs/2501.10970) | ACL 2025 | [Calderon_2025](analysis/summaries/4_llm_as_judge/Calderon_2025.md) |
| Khaoula Chehbouni et al. [Neither Valid nor Reliable? Investigating the Use of LLMs as Judges](https://arxiv.org/abs/2508.18076) | NeurIPS 2025 | [Chehbouni_2025](analysis/summaries/4_llm_as_judge/Chehbouni_2025.md) |
| Guiming Hardy Chen et al. [Humans or LLMs as the Judge? A Study on Judgement Biases](https://arxiv.org/abs/2402.10669) | EMNLP 2024 | [Chen_2024b](analysis/summaries/4_llm_as_judge/Chen_2024b.md) |
| Zhi-Yuan Chen et al. [Beyond the Surface: Measuring Self-Preference in LLM Judgments](https://arxiv.org/abs/2506.02592) | EMNLP 2025 | [Chen_2025b](analysis/summaries/4_llm_as_judge/Chen_2025b.md) |
| Doddapaneni et al. [Finding blind spots in evaluator LLMs with interpretable checklists](https://arxiv.org/abs/2406.13439) | EMNLP | [Doddapaneni_2024](analysis/summaries/4_llm_as_judge/Doddapaneni_2024.md) |
| Dorner et al. [Limits to scalable evaluation at the frontier: LLM as judge won't beat twice the data](https://arxiv.org/abs/2410.13341) | ICLR | [Dorner_2025](analysis/summaries/4_llm_as_judge/Dorner_2025.md) |
| Nils Dycke, Iryna Gurevych. [Automatic Reviewers Fail to Detect Faulty Reasoning in Research Papers: A New Counterfactual Evaluation Framework](https://arxiv.org/abs/2508.21422) | Transactions of the ACL (TACL), 2026 | [Dycke_2026](analysis/summaries/4_llm_as_judge/Dycke_2026.md) |
| Chen Feng et al. [Noisy but Valid: Robust Statistical Evaluation of LLMs with Imperfect Judges](https://arxiv.org/abs/2601.20913) | ICLR 2026 | [Feng_2026](analysis/summaries/4_llm_as_judge/Feng_2026.md) |
| Benjamin Feuer et al. [Style Outweighs Substance: Failure Modes of LLM Judges in Alignment Benchmarking](https://arxiv.org/abs/2409.15268) | ICLR 2025 | [Feuer_2025](analysis/summaries/4_llm_as_judge/Feuer_2025.md) |
| Goel et al. [Great models think alike and this undermines AI oversight](https://proceedings.mlr.press/v267/goel25b.html) | ICML | [Goel_2025](analysis/summaries/4_llm_as_judge/Goel_2025.md) |
| Zhibin Gou et al. [CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing](https://arxiv.org/abs/2305.11738) | ICLR 2024 | [Gou_2024](analysis/summaries/4_llm_as_judge/Gou_2024.md) |
| Huang et al. [Large language models cannot self-correct reasoning yet](https://arxiv.org/abs/2310.01798) | ICLR | [Huang_2024](analysis/summaries/4_llm_as_judge/Huang_2024.md) |
| Jiang et al. [CodeJudgeBench: benchmarking LLM-as-a-judge for coding tasks](https://arxiv.org/abs/2507.10535) | ACL | [Jiang_2026](analysis/summaries/4_llm_as_judge/Jiang_2026.md) |
| Fengqing Jiang et al. [BadScientist: Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?](https://arxiv.org/abs/2510.18003) | ACL 2026 | [Jiang_2026b](analysis/summaries/4_llm_as_judge/Jiang_2026b.md) |
| Jaehun Jung, Faeze Brahman, Yejin Choi. [Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement](https://arxiv.org/abs/2407.18370) | ICLR 2025 | [Jung_2025](analysis/summaries/4_llm_as_judge/Jung_2025.md) |
| Ryo Kamoi et al. [When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs](https://arxiv.org/abs/2406.01297) | Transactions of the ACL (TACL), 2024 | [Kamoi_2024b](analysis/summaries/4_llm_as_judge/Kamoi_2024b.md) |
| Kim & Khashabi. [Challenging the evaluator: LLM sycophancy under user rebuttal](https://arxiv.org/abs/2509.16533) | Findings of EMNLP | [Kim_2025b](analysis/summaries/4_llm_as_judge/Kim_2025b.md) |
| Kim et al. [Correlated errors in large language models](https://arxiv.org/abs/2506.07962) | ICML | [Kim_2025c](analysis/summaries/4_llm_as_judge/Kim_2025c.md) |
| Ryan Koo et al. [Benchmarking Cognitive Biases in Large Language Models as Evaluators](https://arxiv.org/abs/2309.17012) | Findings of ACL 2024 | [Koo_2024](analysis/summaries/4_llm_as_judge/Koo_2024.md) |
| Chungpa Lee et al. [How to Correctly Report LLM-as-a-Judge Evaluations](https://arxiv.org/abs/2511.21140) | ICML 2026 | [Lee_2026](analysis/summaries/4_llm_as_judge/Lee_2026.md) |
| Levy, Jacoby & Goldberg. [Same task, more tokens: the impact of input length on the reasoning performance of LLMs](https://arxiv.org/abs/2402.14848) | ACL | [Levy_2024](analysis/summaries/4_llm_as_judge/Levy_2024.md) |
| Li et al. [Preference leakage: a contamination problem in LLM-as-a-judge](https://arxiv.org/abs/2502.01534) | Preprint | [Li_2025b](analysis/summaries/4_llm_as_judge/Li_2025b.md) |
| Min et al. [FActScore: fine-grained atomic evaluation of factual precision](https://arxiv.org/abs/2305.14251) | EMNLP | [Min_2023](analysis/summaries/4_llm_as_judge/Min_2023.md) |
| Moon et al. [Don't judge code by its cover: exploring biases in LLM judges for code evaluation](https://arxiv.org/abs/2505.16222) | Findings of EACL | [Moon_2026](analysis/summaries/4_llm_as_judge/Moon_2026.md) |
| Panickssery, Bowman & Feng. [LLM evaluators recognize and favor their own generations](https://arxiv.org/abs/2404.13076) | NeurIPS | [Panickssery_2024](analysis/summaries/4_llm_as_judge/Panickssery_2024.md) |
| Mengjie Qian et al. [Who can we trust? LLM-as-a-jury for Comparative Assessment](https://arxiv.org/abs/2602.16610) | ICML 2026 | [Qian_2026](analysis/summaries/4_llm_as_judge/Qian_2026.md) |
| Raina, Liusie & Gales. [Is LLM-as-a-judge robust? Investigating universal adversarial attacks on zero-shot LLM assessment](https://arxiv.org/abs/2402.14016) | EMNLP | [Raina_2024](analysis/summaries/4_llm_as_judge/Raina_2024.md) |
| Dani Roytburg et al. [Are LLM Evaluators Really Narcissists? Sanity Checking Self-Preference Evaluations](https://arxiv.org/abs/2601.22548) | ICML 2026 | [Roytburg_2026](analysis/summaries/4_llm_as_judge/Roytburg_2026.md) |
| Sharma et al. [Towards understanding sycophancy in language models](https://arxiv.org/abs/2310.13548) | ICLR | [Sharma_2024](analysis/summaries/4_llm_as_judge/Sharma_2024.md) |
| Jiawen Shi et al. [Optimization-based Prompt Injection Attack to LLM-as-a-Judge](https://arxiv.org/abs/2403.17710) | ACM CCS 2024 | [Shi_2024](analysis/summaries/4_llm_as_judge/Shi_2024.md) |
| Stechly, Valmeekam & Kambhampati. [On the self-verification limitations of large language models on reasoning and planning tasks](https://arxiv.org/abs/2402.08115) | ICLR | [Stechly_2025](analysis/summaries/4_llm_as_judge/Stechly_2025.md) |
| Elias Stengel-Eskin, Peter Hase, Mohit Bansal. [Teaching Models to Balance Resisting and Accepting Persuasion](https://arxiv.org/abs/2410.14596) | NAACL 2025 | [Stengel-Eskin_2025](analysis/summaries/4_llm_as_judge/Stengel-Eskin_2025.md) |
| Tan et al. [JudgeBench: a benchmark for evaluating LLM-based judges](https://arxiv.org/abs/2410.12784) | ICLR | [Tan_2025](analysis/summaries/4_llm_as_judge/Tan_2025.md) |
| Songjun Tu et al. [PaperAudit-Bench: Benchmarking Error Detection in Research Papers for Critical Automated Peer Review](https://arxiv.org/abs/2601.19916) | EMNLP 2026 | [Tu_2026](analysis/summaries/4_llm_as_judge/Tu_2026.md) |
| Gladys Tyen et al. [LLMs cannot find reasoning errors, but can correct them given the error location](https://arxiv.org/abs/2311.08516) | Findings of ACL 2024 | [Tyen_2024](analysis/summaries/4_llm_as_judge/Tyen_2024.md) |
| Boshi Wang, Xiang Yue, Huan Sun. [Can ChatGPT Defend its Belief in Truth? Evaluating LLM Reasoning via Debate](https://arxiv.org/abs/2305.13160) | Findings of EMNLP 2023 | [Wang_2023](analysis/summaries/4_llm_as_judge/Wang_2023.md) |
| Wang et al. [Large language models are not fair evaluators](https://arxiv.org/abs/2305.17926) | ACL | [Wang_2024b](analysis/summaries/4_llm_as_judge/Wang_2024b.md) |
| Xie et al. [Ask again, then fail: large language models' vacillations in judgment](https://arxiv.org/abs/2310.02174) | ACL | [Xie_2024](analysis/summaries/4_llm_as_judge/Xie_2024.md) |
| Wenda Xu et al. [Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement](https://arxiv.org/abs/2402.11436) | ACL 2024 | [Xu_2024](analysis/summaries/4_llm_as_judge/Xu_2024.md) |
| Rongwu Xu et al. [The Earth is Flat because...: Investigating LLMs' Belief towards Misinformation via Persuasive Conversation](https://arxiv.org/abs/2312.09085) | ACL 2024 | [Xu_2024b](analysis/summaries/4_llm_as_judge/Xu_2024b.md) |
| Xianglin Yang et al. [Turning Bias into Bugs: Bandit-Guided Style Manipulation Attacks on LLM Judges](https://arxiv.org/abs/2605.26156) | ICML 2026 | [Yang_2026](analysis/summaries/4_llm_as_judge/Yang_2026.md) |
| Ye et al. [Justice or prejudice? Quantifying biases in LLM-as-a-judge](https://arxiv.org/abs/2410.02736) | ICLR | [Ye_2025](analysis/summaries/4_llm_as_judge/Ye_2025.md) |
| Zeng et al. [Evaluating large language models at evaluating instruction following (LLMBar)](https://arxiv.org/abs/2310.07641) | ICLR | [Zeng_2024](analysis/summaries/4_llm_as_judge/Zeng_2024.md) |
| Qingjie Zhang et al. [Understanding the Dark Side of LLMs' Intrinsic Self-Correction](https://arxiv.org/abs/2412.14959) | ACL 2025 | [Zhang_2025b](analysis/summaries/4_llm_as_judge/Zhang_2025b.md) |
| Lianmin Zheng et al. [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) | NeurIPS 2023 (Datasets and Benchmarks) | [Zheng_2023](analysis/summaries/4_llm_as_judge/Zheng_2023.md) |

## Multi-agent collaboration (30)

| paper | venue | notes |
|---|---|---|
| Rui Ai et al. [Beyond Majority Voting: LLM Aggregation by Leveraging Higher-Order Information](https://arxiv.org/abs/2510.01499) | ICML 2026 | [Ai_2026](analysis/summaries/5_multi_agent/Ai_2026.md) |
| Cemri et al. [Why do multi-agent LLM systems fail?](https://arxiv.org/abs/2503.13657) | NeurIPS | [Cemri_2025](analysis/summaries/5_multi_agent/Cemri_2025.md) |
| Chi-Min Chan et al. [ChatEval: Towards Better LLM-based Evaluators through Multi-Agent Debate](https://arxiv.org/abs/2308.07201) | ICLR 2024 | [Chan_2024](analysis/summaries/5_multi_agent/Chan_2024.md) |
| Justin Chih-Yao Chen, Swarnadeep Saha, Mohit Bansal. [ReConcile: Round-Table Conference Improves Reasoning via Consensus among Diverse LLMs](https://arxiv.org/abs/2309.13007) | ACL 2024 | [Chen_2024c](analysis/summaries/5_multi_agent/Chen_2024c.md) |
| Choi et al. [Debate or vote: which yields better decisions in multi-agent large language models?](https://arxiv.org/abs/2508.17536) | NeurIPS | [Choi_2025](analysis/summaries/5_multi_agent/Choi_2025.md) |
| Yilun Du et al. [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325) | ICML 2024 | [Du_2024](analysis/summaries/5_multi_agent/Du_2024.md) |
| Andrew Estornell, Yang Liu. [Multi-LLM Debate: Framework, Principals, and Interventions](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32e07a110c6c6acf1afbf2bf82b614ad-Abstract-Conference.html) | NeurIPS 2024 | [Estornell_2024](analysis/summaries/5_multi_agent/Estornell_2024.md) |
| Shangbin Feng et al. [When One LLM Drools, Multi-LLM Collaboration Rules](https://arxiv.org/abs/2502.04506) | ACL 2026 | [Feng_2026b](analysis/summaries/5_multi_agent/Feng_2026b.md) |
| Hong et al. [MetaGPT: meta programming for a multi-agent collaborative framework](https://arxiv.org/abs/2308.00352) | ICLR | [Hong_2024](analysis/summaries/5_multi_agent/Hong_2024.md) |
| Tianyu Hu et al. [Multi-Agent Debate for LLM Judges with Adaptive Stability Detection](https://arxiv.org/abs/2510.12697) | NeurIPS 2025 | [Hu_2025b](analysis/summaries/5_multi_agent/Hu_2025b.md) |
| Jen-tse Huang et al. [On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents](https://arxiv.org/abs/2408.00989) | ICML 2025 | [Huang_2025](analysis/summaries/5_multi_agent/Huang_2025.md) |
| Lars Benedikt Kaesberg et al. [Voting or Consensus? Decision-Making in Multi-Agent Debate](https://arxiv.org/abs/2502.19130) | Findings of ACL 2025 | [Kaesberg_2025](analysis/summaries/5_multi_agent/Kaesberg_2025.md) |
| Zachary Kenton et al. [On scalable oversight with weak LLMs judging strong LLMs](https://arxiv.org/abs/2407.04622) | NeurIPS 2024 | [Kenton_2024](analysis/summaries/5_multi_agent/Kenton_2024.md) |
| Khan et al. [Debating with more persuasive LLMs leads to more truthful answers](https://proceedings.mlr.press/v235/khan24a.html) | ICML | [Khan_2024](analysis/summaries/5_multi_agent/Khan_2024.md) |
| Yunxuan Li et al. [Improving Multi-Agent Debate with Sparse Communication Topology](https://arxiv.org/abs/2406.11776) | Findings of EMNLP 2024 | [Li_2024](analysis/summaries/5_multi_agent/Li_2024.md) |
| Tian Liang et al. [Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate](https://arxiv.org/abs/2305.19118) | EMNLP 2024 | [Liang_2024](analysis/summaries/5_multi_agent/Liang_2024.md) |
| Ma et al. [Judging with many minds: do more perspectives mean less prejudice?](https://arxiv.org/abs/2505.19477) | Findings of EMNLP | [Ma_2025](analysis/summaries/5_multi_agent/Ma_2025.md) |
| Maya Okawa. [Emergence of Biased Consensus in Multi-Agent LLM Debates](https://arxiv.org/abs/2608.02827) | ICML 2026 | [Okawa_2026](analysis/summaries/5_multi_agent/Okawa_2026.md) |
| Aneesh Pappu et al. [Multi-Agent Teams Hold Experts Back](https://arxiv.org/abs/2602.01011) | ICML 2026 | [Pappu_2026](analysis/summaries/5_multi_agent/Pappu_2026.md) |
| Smit et al. [Should we be going MAD? A look at multi-agent debate strategies for LLMs](https://proceedings.mlr.press/v235/smit24a.html) | ICML | [Smit_2024](analysis/summaries/5_multi_agent/Smit_2024.md) |
| Luoxi Tang et al. [The Value of Variance: Mitigating Debate Collapse in Multi-Agent Systems via Uncertainty-Driven Policy Optimization](https://arxiv.org/abs/2602.07186) | ICML 2026 | [Tang_2026](analysis/summaries/5_multi_agent/Tang_2026.md) |
| Vishal Venkataramani et al. [MAS-ProVe: Understanding the Process Verification of Multi-Agent Systems](https://arxiv.org/abs/2602.03053) | ICML 2026 | [Venkataramani_2026](analysis/summaries/5_multi_agent/Venkataramani_2026.md) |
| Qineng Wang et al. [Rethinking the Bounds of LLM Reasoning: Are Multi-Agent Discussions the Key?](https://arxiv.org/abs/2402.18272) | ACL 2024 | [Wang_2024c](analysis/summaries/5_multi_agent/Wang_2024c.md) |
| Junlin Wang et al. [Mixture-of-Agents Enhances Large Language Model Capabilities](https://arxiv.org/abs/2406.04692) | ICLR 2025 | [Wang_2025b](analysis/summaries/5_multi_agent/Wang_2025b.md) |
| Weng et al. [Do as we do, not as you think: the conformity of large language models](https://arxiv.org/abs/2501.13381) | ICLR | [Weng_2025](analysis/summaries/5_multi_agent/Weng_2025.md) |
| Zhang et al. [Cut the crap: an economical communication pipeline for LLM-based multi-agent systems](https://arxiv.org/abs/2410.02506) | ICLR | [Zhang_2025](analysis/summaries/5_multi_agent/Zhang_2025.md) |
| Kexun Zhang et al. [Diversity Empowers Intelligence: Integrating Expertise of Software Engineering Agents](https://arxiv.org/abs/2408.07060) | ICLR 2025 | [Zhang_2025c](analysis/summaries/5_multi_agent/Zhang_2025c.md) |
| Shaokun Zhang et al. [Which Agent Causes Task Failures and When? On Automated Failure Attribution of LLM Multi-Agent Systems](https://arxiv.org/abs/2505.00212) | ICML 2025 | [Zhang_2025d](analysis/summaries/5_multi_agent/Zhang_2025d.md) |
| Xiaochen Zhu et al. [Conformity in Large Language Models](https://arxiv.org/abs/2410.12428) | ACL 2025 | [Zhu_2025](analysis/summaries/5_multi_agent/Zhu_2025.md) |
| Xiaochen Zhu et al. [Demystifying Multi-Agent Debate: The Role of Confidence and Diversity](https://arxiv.org/abs/2601.19921) | Findings of ACL 2026 | [Zhu_2026b](analysis/summaries/5_multi_agent/Zhu_2026b.md) |

## Rights

The summaries and the claims table are our own text; quotations in them are short and cited to the page. If you are an author or rights holder and object to anything here, please open an issue and it will be removed.
