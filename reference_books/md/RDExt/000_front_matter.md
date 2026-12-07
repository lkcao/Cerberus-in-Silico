# Front matter

Source: Cattaneo, Idrobo & Titiunik (2023) A Practical Introduction to Regression Discontinuity Designs: Extensions, arXiv:2301.08958. PDF pages 1-3. Cite as [RDExt/000_front_matter.md p.N].

<!-- p.1 -->
A Practical Introduction to Regression Discontinuity
Designs: Extensions
Matias D. Cattaneo∗
Nicol´as Idrobo†
Roc´ıo Titiunik‡
March 27, 2024
Element prepared for
Cambridge Elements: Quantitative and Computational Methods for Social Science
Cambridge University Press
Published version:
https://doi.org/10.1017/9781009441896
∗Department of Operations Research and Financial Engineering, Princeton University.
†Department of Political Science, University of Pennsylvania.
‡Department of Politics, Princeton University.
arXiv:2301.08958v2  [stat.ME]  25 Mar 2024

<!-- p.2 -->
CONTENTS
Contents
Acknowledgments
1
1
Introduction
3
2
The Local Randomization Approach to RD Analysis
8
3
The Fuzzy RD Design
34
4
RD Designs with Discrete Running Variables
56
5
Multi-Dimensional RD Designs
70
6
Final Remarks
97
Bibliography
99
i

<!-- p.3 -->
ACKNOWLEDGMENTS
Acknowledgments
This monograph, together with its accompanying first part (Cattaneo, Idrobo, and Titiunik, 2020),
collects and expands the instructional materials we prepared for more than 50 short courses and
workshops on Regression Discontinuity (RD) methodology that we taught between 2014 and 2023.
These teaching materials were used at various institutions and programs, including the Asian De-
velopment Bank, the Philippine Institute for Development Studies, the International Food Policy
Research Institute, the ICPSR’s Summer Program in Quantitative Methods of Social Research,
the Abdul Latif Jameel Poverty Action Lab, the Inter-American Development Bank, the George-
town Center for Econometric Practice, the Universidad Cat´olica del Uruguay’s Winter School in
Methodology and Data Analysis, the Centre for Research in Economics and Management (NIPE),
the Summer Institute of the Econometric Society (SIES), the International Initiative for Impact
Evaluation (3ie), the National Bureau of Economic Research (NBER), the Bogot´a Summer School
in Economics, Amazon, Inc., the Summer School of the Italian Econometric Association (SIdE), the
Northwestern Workshop on Research Design for Causal Inference, and the Mixtape Sessions. We
also used these materials for teaching at the undergraduate and graduate level at Brigham Young
University, Cornell University, Instituto Tecnol´ogico Aut´onomo de M´exico, Pennsylvania State Uni-
versity, Pontificia Universidad Cat´olica de Chile, Princeton University, University of Michigan,
University of Washington, and Universidad Torcuato Di Tella. We thank all these institutions and
programs, as well as their many members and participants, for the interest, feedback, and support
we received over the years.
The work collected in our two-volume monograph evolved and benefited from many insight-
ful discussions with our current and former collaborators: Sebasti´an Calonico, Rajita Chandak,
Robert Erikson, Juan Carlos Escanciano, Max Farrell, Yingjie Feng, Brigham Frandsen, Sebasti´an
Galiani, Michael Jansson, Luke Keele, Marko Klaˇsnja, Xinwei Ma, Ricardo Masini, Kenichi Naga-
sawa, Brendan Nyhan, Filippo Palomba, Jasjeet Sekhon, Gonzalo Vazquez-Bare, Rae Yu, and Jos´e
Zubizarreta. Their intellectual contribution to our research program on RD designs has been invalu-
able, and certainly has made our monographs much better than they would have been otherwise.
We also thank Alberto Abadie, Joshua Angrist, Ivan Canay, Richard Crump, Scott Cunningham,
David Drukker, Jianqing Fan, Sebastian Galiani, Guido Imbens, Patrick Kline, Jason Lindo, Ju-
liana Londo˜no-V´elez, Justin McCrary, David McKenzie, Douglas Miller, Aniceto Orbeta, Zhuan
Pei, and Andres Santos for the many stimulating discussions and criticisms we received from them
over the years, which also shaped our work in important ways. The co-Editors Michael Alvarez and
Nathaniel Beck offered insightful and constructive comments on several preliminary drafts of our
manuscripts, including the suggestion of splitting the content into two stand-alone volumes. They
were also infinitely patient with us when our plan to complete this volume was massively delayed
due to the Covid-19 pandemic. Last but not least, we gratefully acknowledge the support of the
National Science Foundation through grants SES-1357561, SES-2019432, and SES-2241575.
The goal of our two-part monograph is purposely practical and hence we focus on the empirical
1
