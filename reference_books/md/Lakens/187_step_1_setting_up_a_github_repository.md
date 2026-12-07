# Computational Reproducibility > Step 1: Setting up a GitHub repository

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 426-428. Cite as [Lakens/187_step_1_setting_up_a_github_repository.md p.N].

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

<!-- p.427 -->
14.1. Step 1: Setting up a GitHub repository
The first thing to do is name your repository. When it comes to naming folders and files, it
is important to follow best practices for file naming:
• Keep names short, but clear. data_analysis_project is easier to understand for others
than dat_an_prjct
• Do not use spaces. Options include:
– Underscore: this_is_a_file.R (this is my personal favorite)
– Camelcase: ThisIsAFile.R
– Dashes: this-is-a-file.R
– No spaces: thisisafile.R
• If you want to number multiple sequential files, do not use 1_start, 2_end, but use
leading zeroes whenever you might number more than 10 files, so for example 01, 02,
etc., or 001, 002, etc.
• Do not use special characters such as $#&*{}: in file names.
• If you want to use date information, use the YYYYMMDD format.
Let’s name our repository: reproducibility_assignment
417

<!-- p.428 -->
Chapter 14. Computational Reproducibility
You can add a short description (e.g., ‘This is an assignment to practice an open and re-
producible data analysis workflow’). If you are an academic or student, you can get an
academic account, which gives some extra options, such as keeping repositories private:
https://education.github.com/pack
Click the checkbox before ‘Initialize this repository with a README’. A readme file is a
useful way to provide a more detailed description of your project, that will be visible when
people visit your GitHub project page. It can also contain instructions on how to reproduce
analyses, such as which files to run in which order, and any changes to files that need to be
made as the files are run.
You are also asked whether you want to add a license. Adding a license is a way to easily
communicate to others how they can use the data, code, and materials that you will share in
your GitHub repository. Note that not making a choiceabout a license is also a choice: if you
do not add a license your work is under exclusive copyright by default, which means others
can’t easily re-use it. You can learn more about licenses, but for now, a simple choice is the
MIT license, which puts only very limited restrictions on reuse, but more restrictive licenses
also exist. You can select the choice of license (such as the MIT license) from the dropdown
menu. Itletspeopledoanythingtheywantwithyourcodeaslongastheyprovideattribution
back to you and don’t hold you liable. There are also creative commons licenses that you
can use when you are sharing something else than software, such as research materials (for
example, this educational material is shared under a CC-BY-NC-SA 4.0 license).
We are now ready to create the repository. Click
It might feel unintuitive, but it is important to remember that you are not expected to
directly interact with your new GitHub repository through the GitHub website. The
repository page will give you information about the contents of the repository, and the
history of the files in the repository, but it is not particularly easy to add files or download
files directly through the website. The idea is that you use other software to interact with
your GitHub repository.
418
