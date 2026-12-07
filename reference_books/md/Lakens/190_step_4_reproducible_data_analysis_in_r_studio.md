# Computational Reproducibility > Step 4: Reproducible Data Analysis in R Studio

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 439-443. Cite as [Lakens/190_step_4_reproducible_data_analysis_in_r_studio.md p.N].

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

<!-- p.440 -->
Chapter 14. Computational Reproducibility
• Participant Number
• Response Time for Congruent Stimuli
• Response Time for Incongruent Stimuli
• Year of Data Collection
Click the button ‘+C Insert’ to insert code – a dropdown menu will be visible. Select R.
In the R Markdown file, you’ll see a new section of R code that starts with three backticks
followed by {r} and ends with three backticks. You can also just create these sections by
manually typing in these two lines.
Copy-paste the code below – make sure to get all the text – and paste it between the start
line and the end line of the R code chunk.
stroop_data <-
read.table("https://raw.githubusercontent.com/Lakens/Stroop/master/stroop.txt",
↪
sep = "\\t", header = TRUE)`
write.table(stroop_data, file = "stroop.csv", quote = F, row.names = F)
430

<!-- p.441 -->
14.4. Step 4: Reproducible Data Analysis in R Studio
After copy-pasting the text, the code section should look like this:
This code creates a data.frame called ‘stroop_data” that contains data, and then saves this
data in a .csv file called ‘stroop.csv’. Click the Knit button to look at the document:
You should see something like:
This might not look very impressive – but the real action is in the file pane in the bottom
right part of the screen. Close the window showing the HTML output and look at the file
pane. You should now see several files:
431

<!-- p.442 -->
Chapter 14. Computational Reproducibility
One file is stroop.csv – this is our data file of the Stroop data that we downloaded from the
internet and saved to our project folder, using R code.
There is really no need to keep downloading the file from the internet when we can also just
load it from the local folder. So let’s change the code. We won’t completely delete this code
– we will just comment it out by placing a # in front of it. This way, we can still remember
where we downloaded the file from, but we won’t use the code.
Because it is always important to provide comments in the code you write, add this
explanation above the line where we downloaded the code:
#run only once to download the data
Then, select the lines of code in the chunk, and press (on Windows) CTRL+SHIFT+C
(or click ‘Code’ in the toolbar and then ‘comment/uncomment lines’). This should add #
in front of all lines, making it comments instead of code that is executed every time. You
should end up with:
432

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
