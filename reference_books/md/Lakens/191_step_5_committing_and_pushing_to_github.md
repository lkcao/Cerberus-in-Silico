# Computational Reproducibility > Step 5: Committing and Pushing to GitHub

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 443-446. Cite as [Lakens/191_step_5_committing_and_pushing_to_github.md p.N].

<!-- p.443 -->
14.4. Step 4: Reproducible Data Analysis in R Studio
Now we need to add a line of code that we will run, and with which we will load the
stroop.csv dataset from the local folder. Underneath the last commented out line of code,
but within the R code block, add:
stroop_data <- read.csv("stroop.csv", sep = " ", header = TRUE)
Click save, or press CTRL+S, to save the file. Knit the file. We see:
Close the HTML file. We’ve done quite a lot of work. It would be a shame if this work was
lost. So this seems to be the perfect time to save a version of our R Markdown file, not just
locally, but also on GitHub.
433

<!-- p.444 -->
Chapter 14. Computational Reproducibility
14.5 Step 5: Committing and Pushing to GitHub
It is time to store our changes in the cloud, on GitHub. This process takes two steps. First,
we record the changes to the repository (aka the code and files we created), which is called
‘commit’. This does not require an internet connection, because we are just recording the
changes locally. However, then we want to make sure these recorded changes are also stored
on GitHub, which requires you to push the files to GitHub.
If we look at the Git tab in the top right pane in R Studio, we see the Commit button,
the Push button, and we see a bunch of files. The status of these files is indicated by two
question marks in yellow. These question marks indicate these files are not yet tracked by
GitHub. Let’s change this.
Click the commit button. A menu opens. You can choose to ‘stage’ the changes that
have been made. Staging basically mean selecting which of the files you want to record, or
commit. You can do this in several ways, such as double clicking each file, or selecting all
files and clicking ‘Enter’. When staging all files, the yellow question marks change to a green
‘A’ symbol. Every commit should be accompanied by a commit message where you describe
which changes you have made – after all, we are recording our changes. You can type in
anything you want – it is common to write something like ‘initial commit’ the first time
you commit changes. The menu should look like the screenshot below:
434

<!-- p.445 -->
14.5. Step 5: Committing and Pushing to GitHub
Now we are ready to commit these changes. Click the ‘Commit’ button. A new window
opens that shows all changes that have been committed. We see that 5 files have changed.
You can close this window and close the previous menu.
RStudionowremindsyouthat thereisadifferencebetweenthelocalcopyofyourrepository,
and the remote version of the repository on GitHub. In the Git tab you see a reminder:
“Your branch is ahead of ‘origin/master’ by 1 commit.”.
This means the files we have updated and recorded on our computer with a commit are not
yet synchronized with the remote repository on GitHub. We can solve that by ‘pushing’
(aka synchronizing) the changes to the remote repository. Simply click the push button:
435

<!-- p.446 -->
Chapter 14. Computational Reproducibility
Another pop-up window appears:
This window informs us there were no errors, and we successfully pushed the changes to
the remote version of the repository. You can close this window.
You can check that you successfully pushed all files to GitHub by visiting the GitHub page
for your repository in the browser. You should see something like:
Congratulations on your first GitHub push! If you want to read a more extensive introduc-
tion to Git, see Vuorre & Curley (2018).
436
