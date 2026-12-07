# Front matter

Source: Coscia (2021) The Atlas for the Aspiring Network Scientist, arXiv:2101.00863. PDF pages 1-7. Cite as [Atlas/000_front_matter.md p.N].

<!-- p.1 -->
M I C H E L E C O S C I A
I T U N I V E R S I T Y O F C O P E N H A G E N
T H E AT L A S F O R T H E
A S P I R I N G N E T W O R K
S C I E N T I S T
arXiv:2101.00863v3  [cs.CY]  31 Jan 2025

<!-- p.2 -->
Copyright © 2025 Michele Coscia
michele coscia is employed by the it university of copenhagen, rued langgaards vej 7, 2300
copenhagen, denmark
tufte-latex.googlecode.com
Licensed under the Apache License, Version 2.0 (the “License”); you may not use this file except in com-
pliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/
LICENSE-2.0. Unless required by applicable law or agreed to in writing, software distributed under the
License is distributed on an “as is” basis, without warranties or conditions of any kind, either
express or implied. See the License for the specific language governing permissions and limitations under
the License.
First Edition, January, 2021
Second Edition, January, 2025

<!-- p.3 -->
Contents
1
Introduction
7
I
Background Knowledge
21
2
Probability Theory
22
3
Statistics
39
4
Machine Learning
55
5
Linear Algebra
70
II
Graph Representations
90
6
Basic Graphs
91
7
Extended Graphs
103
8
Matrices
119
III
Simple Properties
133
9
Degree
134
10 Paths & Walks
154
11 Random Walks
165
12 Density
179
IV
Centrality
190
13 Shortest Paths
191

<!-- p.4 -->
4
the atlas for the aspiring network scientist
14 Node Ranking
207
15 Node Roles
225
V
Synthetic Graph Models
236
16 Random Graphs
237
17 Understanding Network Properties
247
18 Generating Realistic Data
258
19 Evaluating Statistical Significance
274
VI
Spreading Processes
285
20 Epidemics
286
21 Complex Contagion
299
22 Catastrophic Failures
314
VII
Link prediction
326
23 For Simple Graphs
327
24 For Multilayer Graphs
344
25 Designing an Experiment
356
VIII
The Hairball
367
26 Bipartite Projections
368
27 Network Backboning
381
28 Uncertainty & Measurement Error
395
29 Network Sampling
412
IX
Mesoscale
429
30 Homophily
430
31 Quantitative Assortativity
441

<!-- p.5 -->
CONTENTS
5
32 Core-Periphery
450
33 Hierarchies
462
34 High-Order Dynamics
474
X
Communities
489
35 Graph Partitions
490
36 Community Evaluation
510
37 Hierarchical Community Discovery
531
38 Overlapping Coverage
543
39 Bipartite Community Discovery
561
40 Multilayer Community Discovery
572
XI
Graph Mining
587
41 Frequent Subgraph Mining
588
42 Shallow Graph Learning
606
43 Random Walk Embeddings
622
44 Message-Passing & Graph Convolution
636
45 Deep Graph Learning Models
654
XII
Holistic Network Analysis
667
46 Graph Summarization
668
47 Node Vector Distance
679
48 Topological Distances
697
XIII
Visualization
711
49 Node Visual Attributes
712
50 Edge Visual Attributes
727
51 Network Layouts
735

<!-- p.6 -->
6
the atlas for the aspiring network scientist
XIV
Useful Resources
756
52 Network Science Applications
757
53 Data & Tools
770
54 Glossary
789
55 Most Common Abbreviations
799
Bibliography
803

<!-- p.7 -->
1 James Ladyman, James Lambert, and
Karoline Wiesner. What is a complex
system? European Journal for Philosophy of
Science, 3:33–67, 2013
2 Norman H Packard. Adaptation
toward the edge of chaos. Dynamic
patterns in complex systems, 212:293–301,
1988
1
Introduction
Network science is a way to make sense of complex systems by
modeling them as relations between their interacting components.
It is immensely useful for two reasons: networks can model most –
if not all – complex systems, and understanding complexity is the
greatest challenge in front of humanity. This is, in my opinion, the
reason why every scientist should be at least a little bit of a network
scientist, and what motivated me to write this book.
1.1
Why Complexity is the Key
It is challenging to define what a complex system is1, but my way to
understand complexity is by using this definition:
A complex system is a system whose behavior cannot be reduced by
analyzing its interacting parts.
This serves me well, because it can capture many key things about
complex systems:
• Emergence: having properties that the parts do not have. There’s
no neuron that is conscious, no water molecule is wet, no person is
a country.
• Chaos2: changing a part can have hard-to-predict effects on the
system. Removing a species from an ecosystem can lead to the
extinction of another that did not have any relation – direct or
indirect – with it, because it is difficult to foresee a chained series
of reactions to that removal.
• Self-Organization: the same part behaves differently depending
on the context provided by (groups of) other parts. Think about
the fact that all your cells have the same DNA, but a muscle cell is
radically different from a bone cell.
