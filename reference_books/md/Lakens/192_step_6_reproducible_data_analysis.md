# Computational Reproducibility > Step 6: Reproducible Data Analysis

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 446-452. Cite as [Lakens/192_step_6_reproducible_data_analysis.md p.N].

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

<!-- p.447 -->
14.6. Step 6: Reproducible Data Analysis
14.6 Step 6: Reproducible Data Analysis
So far, we have only read in data. The goal of an R Markdown file is to create a manuscript
that contains a fully reproducible data analysis. In this chapter, I cannot teach you
how to analyze data in R (but I can highly recommend learning it – there are plenty of
excellent online resources). Instead of programming from scratch, visit this raw text version
of the R Markdown file that will analyze the Stroop data. In the website, select all text
(CTRL+A), copy it (CTRL+C). Then go to your main_analysis.Rmd file in R Studio.
Select all text (CTRL+A) and press delete. That’s right – delete everything. You don’t
need to worry about losing anything – you have a version controlled file in your GitHub
repository, which means you can always go back to a previous version! In the (now empty)
main_analysis.Rmd file, press CTRL+V and paste all text. The file should look like the first
screenshot below.
This R Markdown file does a number of things, which we will explain in detail below. For
example, it will automatically install libraries it needs, load the data, and create a report in
HTML. You can press the Knit button, and the HTML document should load. You should
see output as in the second screenshot below.
437

<!-- p.448 -->
Chapter 14. Computational Reproducibility
438

<!-- p.449 -->
14.6. Step 6: Reproducible Data Analysis
It is important to note that none of the numbers that are in this text are static, or copy-pasted.
They are all calculated at the moment that the document is created, directly from the raw
data. The same is true for the figures, which are created from the raw data the moment
the manuscript is compiled. If you have access to the .Rmd (RMarkdown) file, you can
perfectly reproduce the reported data analysis.
Since we have made substantial changes, this is the perfect moment to commit and push
the changes to GitHub! Go to the Git tab in the top right pane. Click ‘Commit’. The
439

<!-- p.450 -->
Chapter 14. Computational Reproducibility
window below will open. If the main_analysis.Rmd file is selected, you will see red and
green chunks of text. These tell you what was old (red) and what is new (green).
Select all files that have changed, and ‘stage’ them (for example by pressing enter). The
checkboxes in front of the files, under the ‘Staged’ column, should be checked.
440

<!-- p.451 -->
14.6. Step 6: Reproducible Data Analysis
Type in a commit message, such as ‘update mean analysis’ in the ‘commit message’ field.
Press the ‘Commit’ button. Close the window that pops up to inform you about the result
of the commit. Then click ‘push’. Close the window that informs you about the push
command, and close the commit window. You can always visit the GitHub repository online
and look at the full history of your document to see all changes that have been made.
Let’s take a look at some sections of our new R Markdown document. First the header:
This sets general (global) options for the code chunks in the R Markdown file. The echo,
warning, and message = FALSE hide the code chunks, warning messages, and other messages,
where the ‘include=true’ will make all figures appear in the text. You can set some of these
variables to TRUE, and hit Knit to see what they change. Sometimes you might want to
share the HTML file with all code visible, for example when sharing with collaborators.
If you scroll down, you can see the introduction text, the code that generates the first figure,
and the code that performs the analyses. These variables are used in the Results section.
Let’s look at this section:
441

<!-- p.452 -->
Chapter 14. Computational Reproducibility
This section shows how you can mix text and R code. The start of this code is normal
text. The *M* is still normal text (the * and * make sure the M is italicized, just as further
down the ~av~ indicates these letters should be subscript), but then you see R code. In R
Markdown you can embed R code within ‘r‘. Any R code within the two backticks will be
executed. In this case, the mea of the Congruent reaction times is calculated, and rounded
to 2 digits. You can see this number in the text.
Learning to program takes time. You can see some things are quite tricky to program. For
example, the code:
ifelse(ttest_result$p.value > 0.001," = ", " < ")
ifelse(ttest_result$p.value > 0.001, formatC(round(ttest_result$p.value,
digits = 3), digits = 3, format = "f"), "0.001")
is a lot of code to make sure the exact p-value is reported, unless this p-value is smaller
than 0.001, in which case ‘p < 0.001’ is printed (the papaja package below makes reporting
statistics a lot easier!). The first time you need to program something like this takes a lot of
time – but remember you can re-use code in the future, and you can steal a lot of code from
others! You can complete a full introduction to Markdown here.
14.6.1 Extra: APA formatted manuscripts in papaja
If you want to write a reproducible manuscript in APA style (common in for example
psychology) you might want to try out the R package papaja created by Frederik Aust. Install
the papaja package. Restart RStudio.Then, create a new R Markdown document, but
instead of selecting the document option, select the ‘From Template’ option, and select the
template APA article (6th edition) provided by the papaja package.
442
