# Computational Reproducibility > Step 6: Reproducible Data Analysis > Extra: APA formatted manuscripts in papaja

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 452-454. Cite as [Lakens/193_extra_apa_formatted_manuscripts_in_papaja.md p.N].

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

<!-- p.453 -->
14.6. Step 6: Reproducible Data Analysis
You will see a template with a lot of fields for you to fill in, such as the title, author names
and affiliation, the author note, the abstract, etc. Papaja takes care that all this information
ends up in a nice lay-out – exactly following the APA rules. This means that if you have
installed MiKTeX (to be able to convert to PDF), you can knit the document to a pdf, and
submit an APA formatted document that is completely reproducible. For a tutorial covering
all options in papaja, including how to add citations: https://crsh.github.io/papaja_man/
index.html
443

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
