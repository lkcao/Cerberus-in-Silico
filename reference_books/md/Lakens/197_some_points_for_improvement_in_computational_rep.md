# Computational Reproducibility > Some points for improvement in computational reproducibility

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 464-465. Cite as [Lakens/197_some_points_for_improvement_in_computational_rep.md p.N].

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

<!-- p.465 -->
14.9. Some points for improvement in computational reproducibility
14.9 Some points for improvement in computational repro-
ducibility
We recently tried to computationally reproduce Registered Reports published in the psy-
chological literature (Obels et al., 2020). We noticed some issues that, if solved, would easily
improve the computational reproducibility of your work.
First, always add a codebook to data files. We already noted this above, and yes, it is a bit of
work and not that fun to do, but it is very essential to include a codebook when you share
data. Data is easier to understand and more reusable if variables and their values are clearly
described. Researchers should ensure that the codebook and variable names are in the same
language as the article.
Second, annotate code so it is clear what the code does. Well-annotated code makes clear
what the analysis code does, in which order scripts should be run if there are multiple scripts
(e.g., to pre-process the raw data, compute sum scores, analyze the results, and generate
graphs), and which output each section of analysis code generates. Sometimes it might even
be helpful to, from the final manuscript, copy-paste the sentences in the results section back
into the code file, so it is very clear how sentences in the manuscript relate to the code file. It
also helps to clearly structure code (e.g., using a README) so others know which output
analysis code creates and in which order code should be run.
Third, check whether the code you shared still reproduces all analyses after revisions -
researchers often make changes during the peer review process, but forget to update their
analysis files.
Finally, remember that most code in R relies on specific libraries (also called packages). List
all the packages that the code needs to run at the top of the script. Because packages update,
it is necessary to report the version numbers of packages that were used (for example using
packrat, or copying the output of the sessionInfo() function as a comment in the script).
Remember that folder names and folder structures differ between computers, and therefore
you should use relative locations (and not absolute paths like “c:/user/myfolder/code”).
RStudio projects and the ‘here’ package provide an easy way to use relative paths. When mul-
tiple scripts are used in the analysis, include the order in which scripts should be performed
on the data in a README file.
14.10 Conclusion
In this chapter, we used a number of platforms and software solutions, such as GitHub, the
Open Science Framework, R Studio, R, and R Markdown. Following through the example
here is not the same as being able to use these tools in your research. Learning to use these
tools will take time. There will be many frustrations when the code or software doesn’t work
as you want, or when you have gotten your local and remote GitHub repositories so much
455
