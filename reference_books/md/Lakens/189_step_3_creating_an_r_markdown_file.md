# Computational Reproducibility > Step 3: Creating an R Markdown file

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 435-439. Cite as [Lakens/189_step_3_creating_an_r_markdown_file.md p.N].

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

<!-- p.436 -->
Chapter 14. Computational Reproducibility
to create a manuscript where every number or figure can be traced back to the exact code
that generated it. That has the advantage that everyone can use your RMarkdown file and
generate the same document (e.g., your manuscript) as you.
You can still make errors in the analysis if you use R Markdown files. The important
difference is that you will be making programming errors that are stored in the R Markdown
document. Compared to a typo when copying numbers from your analysis to a word
document, errors in your analysis in your RMarkdown file will lead to the same document.
Because the document is reproducible, all errors are reproducible as well. It is impossible to
prevent all errors, but it is possible to make them reproducible. This will make it easier to
identify and correct errors. I understand you might worry about others seeing your errors
if you allow them to see exactly what you have done. But we all make mistakes, and it
is important for science to be able to identify and correct these mistakes. An important
aspect of moving to a more reproducible workflow, and sharing all files underlying your
manuscript publicly, is that we will have to learn to accept that we all make errors, and
appreciate people who correct them (Bishop, 2018).
Let’s start by creating a new R Markdown document in R Studio by clicking New File > R
Markdown…
This gives you a new window where you can specify the title of your RMarkdown document
and an author name. Enter the title ‘Main Analysis’, and feel free to change the Author
subfield to anything you prefer. RMarkdown files can be compiled (also referred to as
‘knitted’) into an HTML file, a PDF document, or a word document. To generate PDF
files you need to install MiKTex which we won’t do for this example (a good tutorial how to
install MiKTeX is available here). So leave the default output format to HTML and click
OK.
426

<!-- p.437 -->
14.3. Step 3: Creating an R Markdown file
Let’s start by saving the new file: Click the save button, and save the file under the name
‘main_analysis.Rmd’. Because we are working in an R Studio project, the file will automati-
cally be saved in the same folder as all other files in this project. If you look at the files tab
in the bottom right pane, you will see the new file appear. Now let’s take a look at the R
Markdown file.
The R Markdown file by default includes several sections to get you started. First, there is a
header section. In the header section, there is code that determines how the final document
is rendered. This section is sensitive, in the sense that it needs to be programmed exactly
right – including spaces and tabs – so it is not recommended to change it too much without
looking up detailed documentation on how to change this section. If you want the technical
details: An R Markdown file is fed to knitr software, which creates a normal markdown file,
which then uses pandoc software to generate the specific document you requested. All of
this happens automatically.
427

<!-- p.438 -->
Chapter 14. Computational Reproducibility
The header is followed by a set-up section where you can define general options for the
entire R Markdown file. Then, we see the two main sections: Markdown code, which is a
markup language in plain text formatting syntax that can be easily converted into HTML
or other formats. Then, we see R code that is used to analyze data or create figures. To see
the final result of this code, hit the
Knit button in the toolbar at the top of the pane.
Either a new window will appear that allows you to view the HTML file that was created,
or your document will appear in the ‘viewer’ tab in RStudio. You see the formatted HTML
document that combined both text and the output of R code.
428

<!-- p.439 -->
14.4. Step 4: Reproducible Data Analysis in R Studio
Close the window – we are now ready to analyze our data.
14.4 Step 4: Reproducible Data Analysis in R Studio
Delete all text from ## R Markdown on down – only keep the header and set-up sections of
the default document.
First, we need to analyze some data. We will download this data directly from an existing
GitHub repository I created. Students in an introduction to psychology course performed
a simple Stroop experiment. During the Stroop experiment participants named the colors
in a congruent trial (e.g., the word ‘red’ written in a red font) and incongruent trial (e.g., the
word ‘red’ written in a green font). The time they took to name all words was recorded in
seconds (e.g., 21.3 seconds) for both the congruent and incongruent trial. There are four
columns in the dataset:
429
