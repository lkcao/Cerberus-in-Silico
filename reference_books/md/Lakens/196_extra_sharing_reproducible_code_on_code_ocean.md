# Computational Reproducibility > Step 8: Archiving Your Data and Code > EXTRA: Sharing Reproducible Code on Code Ocean

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 459-464. Cite as [Lakens/196_extra_sharing_reproducible_code_on_code_ocean.md p.N].

<!-- p.459 -->
14.8. Step 8: Archiving Your Data and Code
A good moment to create a stable version of your project is when your manuscript is accepted
for publication. You can create a Registration and use the Digital Object Identifier (DOI)
to link to the code, data, and materials in the paper (you can add this link to the DOI to
the manuscript as you check the proofs of your article before it is published). Note that
it is recommended to link to the materials using the DOI. The DOI is a persistent link
(meaning it will keep working) where a website address might change. A registration does
not automatically get a DOI. After creating the Registration, you need to click the ‘Create
DOI’ link to create a persistent object identifier.
If you are ready to create a Registration, follow the instructions on the OSF: https://help.
osf.io/article/158-create-a-preregistration. As an example of a Registration that was made
to store all work related to one of my scientific publications, see https://doi.org//10.17605/
OSF.IO/9Z6WB (this link is itself an example of how to link to an OSF project using a
DOI).
14.8.1 EXTRA: Sharing Reproducible Code on Code Ocean
If you have used the workflow above to create a reproducible manuscript, you might want
to make it easy for other people to explore your data and code. People can simply clone
your GitHub repository – but this still requires them to install the software you used, and
even if they have R installed, it requires them to install the packages you used to analyze
your data. This can potentially lead to reproducibility problems. Packages in R update
and change over time, and code that works on one machine might not run well on another
computer. Furthermore, even when shared perfectly, downloading all files and getting the
code up and running takes time. Several solutions exist, such as Renv or Groundhog, which
are dependency management solutions for R, or Docker, which can create a container that
works as a virtual machine that includes a computing environment including all the libraries,
code and data that you need to reproduce an analysis (Wiebels & Moreau, 2021).
449

<!-- p.460 -->
Chapter 14. Computational Reproducibility
Here, I’ll focus on a software solution that is designed to be easier to use than Docker,
but provides many of the same benefits, called Code Ocean. Code Ocean is a cloud-based
computational reproducibility platform. You can create a computing capsule that runs
online and contains all packages your code needs to run. Although Code Ocean does not
(yet) guarantee long term storage of data and code, it is an interesting way to make your
reproducible code available to fellow researchers, and makes it very easy for researchers (or
reviewers) to make small changes to your code, and examine the results. Create a (free)
account on CodeOcean. Go to the dashboard. Click the ‘New Capsule’ button and choose
the option ‘Import Git Repository.
Enter the web address of your GitHub repository and click import.
450

<!-- p.461 -->
14.8. Step 8: Archiving Your Data and Code
Click on ‘Environment’ in the left pane. In the middle pane, click the R icon to select the
programming language. At the time of writing this part of the chapter, the default language
is 3.5.3, but you can click on ‘2 more versions’ and select the newest R version.
451

<!-- p.462 -->
Chapter 14. Computational Reproducibility
We need to set up the Code Ocean environment to contain the packages we need. Click
+Add behind apt-get, and type pandoc and click the return key two times (no need to specify
a version of pandoc). Click +Add behind R (CRAN) and type in ggplot2, and click return
twice (no need to select a specific version). Click +Add again, and type reshape2, click return
twice. Click add once more, and type rmarkdown and click return twice.
452

<!-- p.463 -->
14.8. Step 8: Archiving Your Data and Code
In the left pane, drag and drop the main_analysis.Rmd file into the ‘code’ folder, and the
‘stroop.csv’ file into the ‘data’ folder. Select the code folder, and click the + button in the bar
on the top of the left pane to add a file. Name the file ‘run.sh’. This file will tell Code Ocean
what to run. Select the file. The middle pane will be empty. Add the following code:
\#!/bin/bash
Rscript -e "rmarkdown::render(input = 'main_analysis.Rmd', \\
output_dir = '../results', clean = TRUE)"
We need to make one final change. Select the main_analysis.Rmd. Scroll down to line 28
where the data is read in. Change:
stroop_data \<- read.csv("stroop.csv", sep = " ", header = TRUE)
to
stroop_data \<- read.csv("../data/stroop.csv", sep = " ", header = TRUE)
We are no all done! Click the ‘Reproducible Run’ button in the right pane. You will get
output:
453

<!-- p.464 -->
Chapter 14. Computational Reproducibility
Click on the ‘main_analysis.html’. You will see the script has generated our reproducible
results. Commit the changes. You could (in principle – for this example we won’t) make
this completely reproducible container openly available and share it with your published
paper.
There is now a completely reproducible analysis file online. Anyone cannot just reproduce
your data analysis – they can go into the main_analysis.Rmd file, and change anything they
want in your code, and run it again. For example, let’s say you dislike the black straight
line in the first scatterplot, and you want it to be red. It is easy to change ‘black’ to ‘red’
in line 42, and re-run the analysis, and you will get a figure with a red line. Although that
might in itself not be very exciting, the ability to easily re-analyze data might be useful
in more realistic scenarios. For example, imagine you are reviewing a paper where the
researchers do not plot the data. Without having to install any software, you can just type
in hist(stroop_data$Congruent) after the data has been read in (e.g., on line 30), run the
code again, and you will see a histogram for the reaction times in the Congruent condition.
Give it a try.
454
