# Preface

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 5-7. Cite as [ITER/001_preface.md p.N].

<!-- p.5 -->
Preface
Chair of Econometrics, Department of Business Administration and Economics University of Duisburg-
Essen Essen, Germany info@econometrics-with-r.org.
Last updated on Tuesday, February 13,
2024.
Over the last few years, the statistical programming language R has become an integral part of the
curricula of econometrics classes we teach at the University of Duisburg-Essen. We regularly found that
a large share of the students, especially in our introductory undergraduate econometrics courses, had
not been exposed to any programming language before and thus had difficulty to engage with learning
R on their own. With little background in statistics and econometrics, beginners naturally have a
hard time understanding the benefits of having R skills for learning and applying econometrics. These
particularly include the ability to conduct, document and communicate empirical studies and having the
ability to program simulation studies which is helpful, e.g., for comprehending and validating theorems
which usually are not easily grasped by mere brooding over formulas. Being applied economists and
econometricians, we value and wish to share with our students all of these capabilities.
Instead of confronting students with pure coding exercises and complementary classic literature like
the book by Venables and Smith (2010), we figured it would be better to provide interactive learning
material that blends R code with the contents of the well-received textbook Introduction to Econometrics
by Stock and Watson (2015) which serves as a basis for the lecture. This material is gathered in the
present book Introduction to Econometrics with R, an empirical companion to Stock and Watson (2015).
It is an interactive script in the style of a reproducible research report that not only enables students
to learn how results of case studies can be replicated with R but also strengthens their ability in using
the newly acquired skills in other empirical applications.
Conventions Used in this Book
• Italic text indicates new terms, names, buttons and the like.
• Monospaced font is generally used in paragraphs to refer to R code. This includes commands,
variables, functions, data types, databases, and file names.
• Monospaced font on gray background indicates R code that can be typed literally by you. It
may appear in paragraphs for better distinguishability among executable and non-executable
code statements but it will mostly be encountered in shape of large blocks of R code. These
blocks are referred to as code chunks.
Acknowledgement
We thank the Stifterverband für die Deutsche Wissenschaft e.V. and the Ministry of Culture and Science
of North Rhine-Westphalia for their financial support. Also, we are grateful to Alexander Blasberg
for proofreading and his effort in helping with programming the exercises. A special thanks goes to
Achim Zeileis (University of Innsbruck) and Christian Kleiber (University of Basel) for their advice and
4

<!-- p.6 -->
CONTENTS
5
constructive criticism. Another thanks goes to Rebecca Arnold from the Münster University of Applied
Sciences for several suggestions regarding the website design and for providing us with her nice designs
for the book cover, logos and icons. We are also indebted to all past students of our introductory
econometrics courses at the University of Duisburg-Essen for their feedback.

<!-- p.7 -->
Chapter 1
Introduction
The interest in the freely available statistical programming language and software environment R (R
Core Team, 2023) is soaring. By the time we wrote first drafts for this project, more than 11000 add-ons
(many of them providing cutting-edge methods) were made available on the Comprehensive R Archive
Network (CRAN), an extensive network of FTP servers around the world that store identical and
up-to-date versions of R code and its documentation. R dominates over other (commercial) software
for statistical computing in most fields of research in applied statistics. The benefits of it being freely
available, open source and having a large and constantly growing community of users that contribute
to CRAN render R more and more appealing for empirical economists and econometricians alike.
A striking advantage of using R in econometrics is that it enables students to explicitly document their
analysis step-by-step such that it is easy to update and to expand. This allows to re-use code for
similar applications with different data. Furthermore, R programs are fully reproducible, which makes
it straightforward for others to comprehend and validate results.
Over the recent years, R has thus become an integral part of the curricula of econometrics classes we
teach at the University of Duisburg-Essen. In some sense, learning to code is comparable to learning a
foreign language and continuous practice is essential for the learning success. Needless to say, presenting
bare R code on slides does not encourage the students to engage with hands-on experience on their
own. This is why R is crucial. As for accompanying literature, there are some excellent books that
deal with R and its applications to econometrics, e.g., Kleiber and Zeileis (2008a). However, such
sources may be somewhat beyond the scope of undergraduate students in economics having little
understanding of econometric methods and barely any experience in programming at all. Consequently,
we started to compile a collection of reproducible reports for use in class. These reports provide
guidance on how to implement selected applications from the textbook Introduction to Econometrics
(Stock and Watson, 2015) which serves as a basis for the lecture and the accompanying tutorials. This
process was facilitated considerably by knitr (Xie, 2023b) and R markdown (Allaire et al., 2023). In
conjunction, both R packages provide powerful functionalities for dynamic report generation which
allow to seamlessly combine pure text, LaTeX, R code and its output in a variety of formats, including
PDF and HTML. Moreover, writing and distributing reproducible reports for use in academia has been
enriched tremendously by the bookdown package (Xie, 2023a) which has become our main tool for this
project. bookdown builds on top of R markdown and allows to create appealing HTML pages like this
one, among other things. Being inspired by Using R for Introductory Econometrics (Heiss, 2016)1 and
with this powerful toolkit at hand we wrote up our own empirical companion to Stock and Watson
(2015). The result, which you started to look at, is Introduction to Econometrics with R.
1Heiss (2016) builds on the popular Introductory Econometrics (Wooldridge, 2016) and demonstrates how to replicate
the applications discussed therein using R.
6
