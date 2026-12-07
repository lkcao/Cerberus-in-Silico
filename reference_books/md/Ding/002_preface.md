# Preface

Source: Ding (2023) A First Course in Causal Inference, arXiv:2305.18793 (CRC 2024). PDF pages 17-23. Cite as [Ding/002_preface.md p.N].

<!-- p.17 -->
Preface
Causal inference research and education in the past decade
The past decade has witnessed an explosion of interest in research and edu-
cation in causal inference, due to its wide applications in biomedical research,
social sciences, tech companies, etc. It was quite different even ten years ago
when I was a Ph.D. student in statistics. At that time, causal inference was
not a mainstream research topic in statistics and very few undergraduate and
graduate programs offered courses in causal inference. In the academic world
of statistics, many people were still very skeptical about the foundation of
causal inference. Many leading statisticians were reluctant to accept causal
inference because of the fundamental conceptual difficulties, which differ from
the traditional training of mathematical statistics.
The applications of causal inference in empirical research have changed
the field of statistics in both research and education. In the end, statistics is
not only about abstract theory but also about solving real-world problems.
Many talented researchers have joined the effort to advance our knowledge of
causal inference. Many students are eager to learn state-of-the-art theory and
methods in causal inference so that they are better equipped to solve problems
from various fields.
Due to the needs of the students, my colleagues encouraged me to develop
a course in causal inference. Initially, I taught a graduate-level course cross-
listed under Political Science and Statistics, which was taught by my former
colleague Jas Sekhon for many years at UC Berkeley. Later, I developed this
course for both undergraduate and graduate students. At UC Berkeley, the
course numbers for “Causal Inference” are Stat 156 and Stat 256, with un-
dergraduate students in Stat 156 and graduate students in Stat 256. Students
in both sessions used the same lecture notes and attended the same lectures
given by me and my teaching assistants, although they needed to finish dif-
ferent homework problems, reading assignments, and final projects.
Given the mixed levels of technical preparations of my students, the most
challenging part of my teaching was to balance the interests of both under-
graduate and graduate students. On the one hand, I wanted to present the
materials in an intuitive way and only required the undergraduate students
to have the basic knowledge of probability, statistics, linear regression, and
logistic regression. On the other hand, I also wanted to introduce recent re-
search topics and results to the graduate students. This book is a product of
my efforts in the past seven years.
xvii

<!-- p.18 -->
xviii
Preface
Recommendations for instructors
This book contains 29 chapters in the main text and 3 chapters in the ap-
pendix. UC Berkeley is on the semester system and each semester has 14 weeks
of lectures. I could not finish all 32 chapters in one semester. Here are some
recommendations based on my own teaching experience.
Appendix
I started with the chapters in the main text but asked my teaching assistants
to review the basics in Chapters A and B. To encourage the students to review
Chapters A–C before reading the main text, I also assigned several homework
problems from Chapters A–C at the beginning of the semester.
Part I
The key topic in Chapter 1 is the Yule–Simpson Paradox. Chapter 2 introduces
the notion of potential outcomes, which is the foundation for the whole book.
Part II
Different researchers and instructors may have quite different views on the ma-
terials in Part II on randomized experiments. I have talked to many friends
about the pros and cons of the current presentation in Part II. Causal inference
in randomized experiments is relatively straightforward because randomiza-
tion eliminates unmeasured confounding. So some friends feel that Chapters 3–
9 are too long at least for beginners of causal inference. This also disappointed
some of my students when I spent a month on randomized experiments. On
the other hand, I was trained from the book of Imbens and Rubin (2015) and
believed that to understand observational studies, it is better to understand
randomized experiments first. Moreover, I am a big fan of the canonical re-
search of Neyman (1923) and Fisher (1935). Therefore, Part II deeply reflects
my own intellectual history and personal taste in statistics. Other instructors
may not want to spend a month on randomized experiments and can cover
Chapters 5, 7, 8 and 9 quickly.
Part III
Part III covers the key ideas in observational studies without unmeasured con-
founding. Four pillars of observational studies are outcome regression, inverse
propensity score weighting, doubly robust, and matching estimators, which
are covered in Chapters 10, 11, 12 and 15, respectively. Chapters 13 and 14
are optional in teaching. But the results in Chapters 13 and 14 are not unin-
teresting, so I sometimes covered one or two results there, asked the teaching
assistants to cover more in the lab sessions, and encouraged students to read
them by assigning some homework problems from those chapters.

<!-- p.19 -->
Preface
xix
Part IV
Part IV is a novel treatment of the fundamental difficulties of observational
studies including unmeasured confounding and overlap. However, this part is
far from perfect due to the complexities and subtleties of the issues. Chapters
17, 18 and 20 are central, whereas Chapters 16 and 19 are optional.
Part V
Part V discusses the idea of the instrumental variable. Chapters 21, 23 and
24 are key, whereas Chapters 22 and 25 are optional.
Part VI
Part VI are some special topics. They are all optional in some sense. Probably
it is worth teaching Chapter 27 given the popularity of the Baron–Kenny
method in mediation analysis.
Omitted topics
This book does not cover some popular econometric methods including the
difference in differences, panel data, and synthetic controls. Instructors can
use Angrist and Pischke (2008) as a reference for those topics. This book
assumes minimal preparation for the background knowledge in probability
and statistics. Since most introductory statistics courses use the frequentists’
view that assumes the unknown parameters are fixed, I adopt this view in
this book and omit the Bayesian view for causal inference. In fact, many
fundamental ideas of causal inference are from the Bayesian view, starting
from Rubin (1978). If readers and students are interested in Bayesian causal
inference, please read the review paper by Li et al. (2023).
Help from teaching assistants
My teaching assistants offered invaluable help for my courses at UC Berkeley.
Since I could not cover everything in my notes, I consistently relied on them
to cover some technical details or R program sessions in their labs.
Solution to some homework problems
I have also prepared the solutions to most theory problems. If you are an
instructor for a causal inference course, please contact me for the solutions
with detailed information about your course.
Additional recommendations for readers and students
Readers and students can first read my recommendations for instructors
above. In addition, I have two other recommendations.

<!-- p.20 -->
xx
Preface
Homework problems
Each chapter of this book contains homework problems. To deepen the un-
derstanding, it is important to try some homework problems. Moreover, some
homework problems contain useful theoretical results. Even if you do not have
time to figure out the details for those problems, it is helpful to at least read
the statements of the problems.
Recommended reading
Each chapter of this book contains recommended reading. If you want to do
research in causal inference, those recommended papers can be useful back-
ground knowledge of the literature. When I taught the graduate-level causal
inference course at UC Berkeley, I assigned the following papers to the stu-
dents as weekly reading from week one to the end of the semester:
• Bickel et al. (1975);
• Holland (1986);
• Miratrix et al. (2013);
• Lin (2013);
• Li et al. (2018b);
• Rosenbaum and Rubin (1983b);
• Lunceford and Davidian (2004);
• Ding and VanderWeele (2016);
• Pearl (1995);
• Angrist et al. (1996);
• Imbens (2014);
• Frangakis and Rubin (2002).
Many students gave me positive feedback about their experience of reading
the papers above. I recommend reading the above papers even if you do not
read this book.
Features of the book
There are already many excellent causal inference books published in the last
decade. Some of them have profound influences on me. When I was in college, I
read some draft chapters of Imbens and Rubin (2015) from the internet. They
completely challenged my way of thinking about statistics and helped to build
my research interest in causal inference. I read Angrist and Pischke (2008)

<!-- p.21 -->
Preface
xxi
many times and have gained new insights each time I re-read it. Rosenbaum
(2002b), Morgan and Winship (2015), and Hern´an and Robins (2020) are
another three excellent books from leading researchers in causal inference.
When I was preparing for the book, Cunningham (2021), Huntington-Klein
(2022), Brumback (2022) and Huber (2023) appeared as four recent excellent
books on causal inference.
Thanks to my teaching experience at UC Berkeley, this book has the fol-
lowing features that instructors, students, and readers may find attractive.
• This book assumes minimal preparation for causal inference and reviews
the basic probability and statistics knowledge in the appendix.
• This book covers causal inference from the statistics, biostatistics, and
econometrics perspectives, and draws applications from various fields.
• This book uses R code and data analysis to illustrate the ideas of causal
inference. All the R code and datasets are publicly available at Harvard
Dataverse: https://doi.org/10.7910/DVN/ZX3VEV
• This book contains homework problems and can be used as a textbook for
both undergraduate and graduate students. Instructors can also ask me
for solutions to some homework problems.
Acknowledgments
Professor Zhi Geng at Peking University introduced me to the area of causal
inference when I was studying in college. Professors Luke Miratrix, Tirthankar
Dasgupta, and Don Rubin served on my Ph.D. thesis committee at the Har-
vard Statistics Department. Professor Tyler VanderWeele supervised me as a
postdoctoral researcher in Epidemiology at the Harvard T. H. Chan School of
Public Health.
My colleagues at the Berkeley Statistics Department have created a critical
and productive research environment. Bin Yu and Jas Sekhon have been very
supportive since I was a junior faculty. My department chairs, Deb Nolan,
Sandrine Dudoit, and Haiyan Huang, encouraged me to develop the “Causal
Inference” course. It has been a rewarding experience for me.
I have been lucky to work with many collaborators, in particular, Avi
Feller, Laura Forastiere, Zhichao Jiang, Fang Han, Fan Li, Xinran Li, Alessan-
dra Mattei, Fabrizia Mealli, Shu Yang, and Anqi Zhao. I will report in this
book what I have learned from them.
Many students at UC Berkeley made critical and constructive comments
on early versions of my lecture notes. As teaching assistants for my “Causal
Inference” course, Emily Flanagan and Sizhu Lu read early versions of my
book carefully and helped me to improve the book a lot.
Professor Joe Blitzstein read an early version of the book carefully and
made very detailed comments. Addressing his comments leads to significant

<!-- p.22 -->
xxii
Preface
improvement in the book. Professors Hongyuan Cao and Zhichao Jiang taught
“Causal Inference” courses based on an early version of the book. They made
very valuable suggestions.
I am also very grateful for the suggestions from Young Woong Min,
Fangzhou Su, Chaoran Yu, and Lo-Hua Yuan.
If you identify any errors, please feel free to email me.

<!-- p.23 -->
Acronyms
To simplify the writing, I will use the many acronyms in this book. The
following table gives the acronyms, their full names, and the first chapters in
which they appear.
xxiii
