# Preregistration and Transparency > Test Yourself > Pre-registering on AsPredicted

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 422-425. Cite as [Lakens/185_pre_registering_on_aspredicted.md p.N].

<!-- p.422 -->
Chapter 13. Preregistration and Transparency
To share your preregistration during the review process, the OSF allows you to create a
’view-only. link. As long as you did not enter identifying information in any of the files in
your project, peer reviewers will be able to see your preregistration, without revealing your
identity: https://help.osf.io/article/201-create-a-view-only-link-for-a-project.
13.8.4 Pre-registering on AsPredicted
AsPredicted offers a preregistration service with a focus on simplicity. The website will not
allow preregistrations that are too long. This can typically be accomplished by removing all
justifications for choices from a preregistration document. This makes life easier for people
who need to read the preregistration. AsPredicted focuses on distinguishing exploratory
from confirmatory research, but because not all deviations from an analysis plan reduce the
severity of a test, I think it is important to make sure the word limit does not limit the ability
of peers to evaluate whether changes to the original analysis plan increase or reduce the
severity of a test. If you feel the word limit constrains you when writing your preregistration,
you can use the AsPredicted template on the OSF to preregister.
Go to https://aspredicted.org/ and create a new AsPredicted pre-registration by clicking
the ‘create’ button. Fill in your name, e-mail, and institution.
Scroll down, and answer questions 1 to 11. At 2) paste your answer to Q1, at 3) paste
your answer to Q2, at 4) explain how many groups you will compare (e.g., Edward Norton
vs. Brad Pitt), at 5) and 6) enter the answer at Q4, and at 7) enter the answer from Q3.
Answer the remaining questions. Please indicate at 10) that you are using AsPredicted for a
‘Class project or assignment’ if you want to complete an actual preregistration.
Preview your pre-registration, and submit the preregistration. If you have added co-authors,
they need to approve the submission. AsPredicted gives you the option to make an anony-
mous PDF file for peer review purposes, or you can just make the preregistration public.
412

<!-- p.423 -->
13.8. Test Yourself
To share your preregistration during the review process, AsPredicted allows you to download
an anonymous PDF. You can see the preregistration corresponding to the research question
above at: https://aspredicted.org/nx35m.pdf
413

<!-- p.424 -->

<!-- p.425 -->
14
Computational Reproducibility
Technology has greatly improved how scientists work. The internet has made it easy to share
information – including data, materials, and code – and new software and online platforms
have emerged to facilitate the workflow of scientists (Spellman, 2015). One important goal
of a scientific workflow is to make sure that the final work you publish is computationally
reproducible. Computational reproducibility means that when you use the same data
as in the published article, you can reproduce the same results. In other words, if the
authors of the published article send you their data and code, you should be able to get the
exact same numbers as they report in their article. Current research on the computational
reproducibility of scientific articles suggests it is often not possible to run the original code
on the data to reproduce results (Crüwell et al., 2023; Hardwicke et al., 2018; Obels et al.,
2020; Stodden et al., 2018). Sometimes the code will simply not run on the data, or not all
analyses are part of the code.
However, computational reproducibility is important, both for other scholars to be able
to verify your results, and to build on your results. We could consider computational
reproducibilityaminimumstandardofyourownworkflow. However, meetingthisstandard
requires training. When I was a PhD, we often had a problem known as ‘data rot’. When I
submitted an article for publication, and received the reviews after several months, I could
not always easily reproduce my own analyses. For example, I might not have stored how I
dealt with outliers, and could not exactly reproduce the original results. Sometimes, ‘data
rot’ had eaten away at either my data or my analysis code, and it no longer worked.
Obviously, there is no such thing as ‘data rot’. The problem was I did not use a reproducible
workflow. In this chapter, we will learn what a computationally reproducible workflow
looks like, and how you can share computationally reproducible results with your published
paper. The goal of applying a computationally reproducible workflow to your projects is to
allow someone else (or yourself, one year from now) to take your data, run your code, and
get exactly the same results as you reported in your work.
Although there are multiple ways to achieve a fully reproducible workflow, in this chapter I
aim to introduce you to what I believe might be one emerging standard in psychological
415
