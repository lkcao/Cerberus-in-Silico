# Computational Reproducibility > Step 2: Cloning your GitHub repository into RStudio

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 428-435. Cite as [Lakens/188_step_2_cloning_your_github_repository_into_rstud.md p.N].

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

<!-- p.429 -->
14.2. Step 2: Cloning your GitHub repository into RStudio
14.2 Step 2: Cloning your GitHub repository into RStudio
R Studio can communicate with GitHub. To allow RStudio to work together with GitHub,
you first need to set up the system. A detailed explanation for different operating systems is
provided here. First, download Git: https://git-scm.com/downloads for your operating
system, and install it (you can accept all defaults during the installation process). If you
haven’t done so already, download and install R: https://cran.r-project.org/, and download
and install the free version of R Studio (scroll down for the installers): https://www.rstudio.
com/products/rstudio/download/.
In R Studio, go to Tools > Global Options, and select the Git/SVN menu option.
Check if the Git executable (“git.exe”) has been found automatically. If not, you will need
to click the ‘ Browse…’ button and find it manually. It will always be in the location where
419

<!-- p.430 -->
Chapter 14. Computational Reproducibility
you installed Git.
Click the ‘Create SSH Key…’ button. A window will appear, for SSH key type select ED25519
and optionally add a secure password you won’t forget:
You can close the window. Still under the RStudio options, click the blue hyperlink ‘View
public key’. A window will appear, telling you that you can use CTRL+C to copy the key.
Do so.
Go to GitHub, and go to settings and then select the option SSH and GPG keys:
420

<!-- p.431 -->
14.2. Step 2: Cloning your GitHub repository into RStudio
Click ‘New SSH key’
421

<!-- p.432 -->
Chapter 14. Computational Reproducibility
Enter a name (e.g., RStudio) and paste the key in the correct window. Click ‘Add SSH Key’.
This will allow you to send code from R Studio to your GitHub repositories without having
to enter your GitHub login name and password every time. In other words, R Studio is now
connected to your GitHub account and repository. You are now ready to create a version
controlled project in R Studio.
Restart RStudio. In RStudio, go to File>New Project:
You get three choices. Choose the ‘Version Control’ option:
422

<!-- p.433 -->
14.2. Step 2: Cloning your GitHub repository into RStudio
Choose the ‘Git’ option:
423

<!-- p.434 -->
Chapter 14. Computational Reproducibility
We will be cloning the online GitHub repository we created. Cloning is a term used in
Git that means creating a local copy of all files in your repository on your computer. You
can copy-paste the URL from your GitHub repository (e.g., https://github.com/Lakens/
reproducibility_assignment). If you copy-paste this URL in the top field, it will automati-
cally create a Project directory name that is similar to the name you gave your project on
GitHub. You can select a folder on your computer by clicking the ‘Browse’ button to
indicate where you want to save the local copy of your repository.
Click ‘Create Project’. R will quickly download the files from your repository, and open
the new project. You will see that the project creation was successful because the ‘Files’ tab
in the RStudio interface shows we have downloaded some files from our GitHub repository
(the README.md and LICENSE files). RStudio also created a .Rproj file and a .gitignore
file. The project file is used to store information about the project, and that is required to
use GitHub.
424

<!-- p.435 -->
14.3. Step 3: Creating an R Markdown file
We can also see this is a version control project in the top right of the interface, where there
is now a ‘Git’ tab. If we click it, we see:
We see a range of buttons, such as the Diff, Commit, Pull, and Push buttons. These will
be used to interact with GitHub. Many computer programmers interact with GitHub
through the command line, such as:
$ git commit -m “This is a git commit message”
Learning to use git through the command line is not needed for most people who just want
basic version control. Here, I will exclusively focus on version control and git through the
menu options in RStudio. It is now time to create a file for which we want to control the
versions we make of it.
14.3 Step 3: Creating an R Markdown file
R Markdown files provide a way to save and execute code, while at the same time allowing
you to create reports of your data analysis (and even full scientific articles that you can submit
for publication!). A complete introduction to R Markdown is available here. The main
strength of R Markdown documents is that they allow you to create a fully reproducible
document. This means that you do not just have some analysis code in an R script, but
a manuscript that combines text and code and that you can compile to create a PDF or
html version of the manuscript. HTML or PDF files have the advantage that people can
read them with regular software. The R Markdown file contains code that performs the
analyses each time the document is compiled. Instead of copy-pasting values from your
analysis software into a word document, you combine code and text in the RMarkdown file
425
