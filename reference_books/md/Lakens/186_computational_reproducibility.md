# Computational Reproducibility

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 425-426. Cite as [Lakens/186_computational_reproducibility.md p.N].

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

<!-- p.426 -->
Chapter 14. Computational Reproducibility
research. Through an example, you will learn to work with a version control system (such as
Git in conjunction with GitHub, which integrates nicely with the Open Science Framework)
as you are programming in R, which stores previous versions of files. You will then learn
how to write a completely reproducible data analysis script(including figures), that you can
save as an HTML file or a PDF file, using RMarkdown. Finally, we will take a look at Code
Ocean, a novel online platform that allows you to share computationally reproducible code
online, making it extremely easy for others to run (small variations of) your code. While you
will not learn how to become an experienced programmer by the end of this chapter, you
will see what a fully reproducible workflow would look like, and get some initial experience
with tools you will most likely want to explore more in the future.
Getting software and code to work on your system might be a challenge, and regrettably,
I can’t offer ICT support. Differences between Windows, Linux, and Apple operating
systems means you might need to search the internet for solutions to problems you run
into – this is very normal, and even experienced programmers do this all the time. If you get
stuck, you can check what you did against what the code should look like by visiting the
public versions of part of this example:
GitHub repository: https://github.com/Lakens/reproducibility_assignment
OSF project: https://osf.io/jky8s/
Code Ocean container: https://codeocean.com/capsule/2529779/tree/v1
14.1 Step 1: Setting up a GitHub repository
In this assignment we will use GitHub, but an open source alternative is to use GitLab. If
you haven’t created a GitHub account before, do so now. Go to https://github.com/ and
create an account. Git is a version control system for tracking changes in computer files
and coordinating work on those files among multiple people. Version control allows you to
track changes to files and revert back to previous versions if needed. GitHub and GitLab
are web-based hosting services that make it easier to use version control with Git. We will
be using GitHub because it is what I am most familiar with, and it integrates with slightly
more tools, but feel free to use GitLab instead.
If you have an account, you can create a new repository. A repository is a collection of
folders and files that make up your project. In the top-right of the GitHub page, click the +
symbol, and select ‘New repository’ from the dropdown menu.
416
