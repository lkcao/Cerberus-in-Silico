# Computational Reproducibility > Conclusion

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 465-467. Cite as [Lakens/198_conclusion.md p.N].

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

<!-- p.466 -->
Chapter 14. Computational Reproducibility
out of sync you just need to delete everything on your local computer and re-download all
files from GitHub (git reset –hard [HEAD] is your friend). There are a lot of resources
available online to find answers, or to ask for help. In my experience, it is some work, but
it is doable, even if you have very limited knowledge of programming. You can get a basic
reproducible workflow up and running by simply using all the steps described here, and
then learn new skills as you need them. Learning these skills is appreciated both within
and outside of academia (which is useful for PhD students) and will quickly save you time
(e.g., when recreating figures for a revision, or when analyzing very similar datasets in the
future). A reproducible workflow also improves the quality of your scientific work, and
makes it easier for other scientists to re-use your work in the future. For another open
educational resource on making your scientific research accessible and reproducible, see The
Open Science Manual by Claudio Zandonella Callegher and Davide Massidda.
456

<!-- p.467 -->
15
Research Integrity
When doing research, it is important to be guided by responsible conduct of research,
or more colloquially, good research practices. Good research practices are professional
standards that have the goal to maximize the quality and reliability of research. On an
abstract level beliefs about good research practices do not change substantially over time.
But in practice the implementation of good research practices changes as a function of
social, political, and technological developments. For example, it is increasingly seen as a
good research practice to share all data underlying the research you report. This was difficult
before the internet, but has become much easier now free data repositories exist online. As
a consequence, we increasingly see that research funders expect data collected with their
grants to be open whenever possible.
A distinction is made between research integrity and research ethics. Research integrity
is a set of principles based on professional standards. Research ethics is a set of moral
principles, such as autonomy, beneficence, non-maleficence, and justice (Gillon, 1994). The
principle of autonomy leads to research practices such as informed consent, the requirement
to be truthful to participants, and confidentiality. From the principle of non-maleficence it
follows that researchers should avoid research that harms participants, or research that is
too burdensome (Varkey, 2021).
The professional standards in Codes of Conduct for Research Integrity vary slightly between
documents (Komić et al., 2015). In this chapter, I will discuss both the European Code of
Conduct for Research Integrity, and the Netherlands Code of Conduct for Research In-
tegrity. Throughout this chapter, code of conduct for research integrity will be abbreviated
to ‘code of conduct’. You might have to adhere to other codes of conduct, depending on
where you work.
As the European code of conduct states, “A basic responsibility of the research community
is to formulate the principles of research, to define the criteria for proper research behaviour,
to maximise the quality and robustness of research, and to respond adequately to threats
to, or violations of, research integrity.” Codes of conduct are always living documents,
457
