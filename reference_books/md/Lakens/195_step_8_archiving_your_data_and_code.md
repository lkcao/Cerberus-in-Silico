# Computational Reproducibility > Step 8: Archiving Your Data and Code

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 454-459. Cite as [Lakens/195_step_8_archiving_your_data_and_code.md p.N].

<!-- p.454 -->
Chapter 14. Computational Reproducibility
14.7 Step 7: Organizing Your Data and Code
It is important to always organize your data files and analysis files. This helps others
to quickly find the files you are looking for. In general, I recommend the TIER protocol:
https://www.projecttier.org/tier-protocol/. If you share a datafile that is slightly larger
than the one in this example, make sure you add a codebook so others understand what
all variables mean. For a nice package that can help you to generate a machine readable
codebook, see Arslan (2019).
When you are organizing your code, take great care to make sure that any personally
identifying information in your data is stored safely. Open science is great, but you
are responsible to share data responsibly. This means that you need to ask participants
permission to share their data in the informed consent form (a useful resource is the
Research Data Management Support page of the University of Utrecht). Whenever you
collect personal data, make sure you handle this data responsibly. Information specialists at
your university library should be able to help.
14.8 Step 8: Archiving Your Data and Code
Although we have uploaded our data and code to GitHub, when you publish your article
and want to share your data and code, it is important to remember that GitHub is not
a data repository that guarantees long term data storage. GitHub is currently owned by
Microsoft, and companies can choose to do with their free service whatever they want. This
makes it less suitable to link to GitHub in scientific articles, because articles could be around
for decades from now. For scientific publications, you will want to link to a stable long-term
data repository. For a list of data repositories, click HERE. We will use the Open Science
444

<!-- p.455 -->
14.8. Step 8: Archiving Your Data and Code
Framework (OSF) in this example as a stable data storage, because it is very easy to just
integrate our GitHub repository within an OSF project.
Log in to the OSF at https://osf.io/ (create an account if you haven’t already done so). Click
‘Create new project’. Give your project a name (for example ‘Stroop Reproducible Analysis
Assignment’).
It is again important to add a license to your work, also on your OSF project. After having
created a project, you can click ‘Add a license’:
You can again choose an MIT license. You will have to fill in a year, and the copyright holders
– in this case, that is you, so fill in your name (it will appear in the license text). Then click
Although we could upload all our files to the OSF, we can also simply link our GitHub
project to the OSF. In the menu bar of the OSF project, click on ‘Add-ons’. In the list, scroll
to GitHub:
445

<!-- p.456 -->
Chapter 14. Computational Reproducibility
Follow the step-by-step guide to connect to GitHub provided by the OSF: https://help.osf.
io/hc/en-us/articles/360019929813-Connect-GitHub-to-a-Project
Select your repository that contains the reproducibility assignment and click ‘Save’.
Click the title of the OSF project page to go back to the main project page. You will now see
in the ‘Files’ pane that the GitHub repository is linked:
446

<!-- p.457 -->
14.8. Step 8: Archiving Your Data and Code
This is a good moment to click the ‘Make Public’ button in the top right of your project.
After making the project public, people will be able to find it on the OSF. If you don’t want
to make your project public just yet, but you do want to give others access to your files, you
can create a ‘View-only’ link on the OSF. Go to ‘Contributors’ and click the +Add button
next to View-only links. For a step-by-step guide, see this tutorial.
447

<!-- p.458 -->
Chapter 14. Computational Reproducibility
You can use a view-only link to share access to your files only with reviewers. You can
create an anonymized view-only link to hide your contributor names in the project - this is
particularly useful in blinded peer review. Giving access to the files during peer review
greatly helps reviewers – it will be a lot easier for them to answer any questions they might
have about your materials, data, or code. Be aware it means that people you don’t know
will have access to your files. So far, I don’t know of any negative experiences with this
process, but it is important to be aware that others have access to your files before they are
published.
The OSF page now just links to the files on the GitHub page. It does not independently
store them. This means we do not yet have a long term stable data storage solution.
To create a snapshot of all files in the GitHub repository that will be stored for a long time,
you have to create a Registration of your project. We will not create a Registration
of your project in this example. Creating a registration starts several formal pro-
cedures: data in linked repositories (such as GitHub) are stored by the OSF, and
the project appears in the list of registrations. You should only register when you
want to create a stable copy of your work. Below you see an example of the files in an
OSF project that has been registered. You see that the GitHub repository that was linked to
the project has been turned into an Archive of GitHub – this creates a stable version of the
project, as it was at the moment you registered.
448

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
