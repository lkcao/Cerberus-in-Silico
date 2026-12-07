# Preregistration and Transparency > Test Yourself

Source: Lakens (2022) Improving Your Statistical Inferences. PDF pages 412-417. Cite as [Lakens/181_test_yourself.md p.N].

<!-- p.412 -->
Chapter 13. Preregistration and Transparency
13.7 Are you ready to preregister a hypothesis test?
It should often happen that the theory you use to make predictions is not strong enough to
lead to falsifiable hypotheses. Especially early in research lines there are too many uncertain-
ties about which analyses we will run, or which effects would be too small to matter. At
these stages in the research process, it is more common to have a cyclical approach where
researchers do an experiment to see what happens, use the insights to reformulate their the-
ory, and design another experiment. The philosopher of science Van Fraassen summarizes
this in his statement: “experimentation is the continuation of theory construction by other
means.” During this process, we often need to examine whether certain assumption we
make hold. This often requires tests of auxiliary hypotheses concerning the measures and
manipulations we use (Uygun Tunç & Tunç, 2022).
As you prepare a preregistration document, you might be faced with many uncertainties
that you don’t exactly know how to address. It might be that this is a sign that you are not
yet ready to preregister a prediction. When testing hypotheses, corroborating a prediction
should be impressive, and falsifying a prediction should be consequential for the theory you
are testing. If you make arbitrary choices as you write down your predictions, the test might
be neither impressive nor consequential. Sometimes you just want to collect data to describe,
examine the relationship between variables, or explore boundary conditions, without testing
anything. If that’s the case, don’t feel forced into a hypothesis testing straight-jacket (Scheel,
Tiokhin, et al., 2021). Of course, such a study also does not allow you to make any claims
that have been severely tested, but that should not be the goal of every study, especially in
new research lines.
13.8 Test Yourself
In this assignment we will go through the steps to complete a high-quality preregistration.
This assignment will continue in the next chapter, where we will focus on a computationally
reproducible analysis pipeline and implementing open science practices such as sharing data
and code. Open science is a set of practices for reproducibility, transparency, sharing, and
collaboration based on openness of data and tools that allows others to reuse and scrutinize
research. You might want to complete this assignment for a real research project you are
involved in. If you are not involved in any real research projects, you can perform a simple
study analyzing publicly accessible data just for this assignment. I will illustrate this using a
hypothesis that can be answered based on movie ratings on the Internet Movie Database
(IMDB). You can come up with any hypothesis you want based on another data source (but
don’t spend to much time on data collection, as that is not the goal if this assignment).
To organize your preregistration, you can follow templates others have created, which you
can find at https://osf.io/zab38/wiki/home/. The default OSF preregistration template
402

<!-- p.413 -->
13.8. Test Yourself
is good for hypothesis testing studies. Keep the JARS reporting guidelines in mind while
writing your preregistration.
One of my favorite movies is Fight Club. It stars Brad Pitt and Edward Norton. At a
conceptual level my hypothesis is that Brad Pitt and Edward Norton are both great actors,
and because they are both great actors, the movies they play in are equally good. At an
operationalized level my hypothesis is that on average movies that star Brad Pitt and Edward
Norton will receive the same rating in the Internet Movie Database. IMDB provides both
an IMDB rating, and the metascore (provided by metacritic.com).
Figure 13.6: Screenshot of a IMDB and metacritic rating.
I will operationalize movie ratings as the IMDB scores, and movies that star Brad Pitt or
Edward Norton as all movies they have appeared in, according to the following two search
commands on IMDB:
For
Brad
Pitt
http://www.imdb.com/filmosearch?role=nm0000093&explore=ti-
tle_type&mode=detail&page=1&title_type=movie&ref_=filmo_ref_job_typ&sort=re-
lease_date,desc&job_type=actor
For Edward Norton: http://www.imdb.com/filmosearch?role=nm0001570&explore=ti-
tle_type&mode=detail&page=1&title_type=movie&ref_=filmo_ref_job_typ&sort=re-
lease_date,desc&job_type=actor
Q1: Write down your hypothesis on a conceptual level. In some research areas you might
be able to capture this hypothesis in in a formal quantitative model, but more often you
will describe this hypothesis verbally. Try to be as precise as possible, even though all verbal
descriptions of hypotheses will inherently be limited. It is also useful to discuss whether the
data has already been collected, or not, and explain whether your hypothesis is influenced by
knowledge about the data (in a typical preregistration, data will not have been collected).
Q2: Write down your hypothesis on an operationalized level. All variables in the study (i.e.,
independent and/or dependent variables) should be clearly specified.
The next steps are to specify the hypothesis on a statistical level. Sometimes resources limit
the statistical questions one can answer. Whenever this is the case, it is useful to first perform
a sample size justification. If this is not the case, it is more useful to first specify the statistical
question and then calculate the required sample size. As I already know that the number of
movies Brad Pitt and Edward Norton appear in is limited, I will first proceed with a sample
size justification.
403

<!-- p.414 -->
Chapter 13. Preregistration and Transparency
Q3: Justify your sample size. I will use my own Shiny app to go through the steps of a
sample size justification.
1.1: Describe the population you are sampling from.
The population consists of all movies that Brad Pitt and Edward Norton starred in (up
to March 2023) since the start of their career, as indexed by the internet movie database
(www.imdb.com). The total number of observations is limited by the movies Brad Pitt and
Edward Norton have appeared in too date, which is 62 and 39, respectively.
1.2: Can you collect data from the entire population?
yes.
The total number of observations is limited by the movies Brad Pitt and Edward Norton
have appeared in too date, which is 62 and 39, respectively.
2. Which Effect Sizes are of Interest?
The smallest effect size of interest is always a matter of discussion among peers. In this case,
I personally believe a difference in movie ratings that is less than 0.5 on a 10 point scale (as
used on the IMDB) is sufficiently small to support my prediction that movies with Brad Pitt
and Edward Norton are equally good. In other words, if the raw difference is larger than
-0.5 and smaller than 0.5, I will conclude the two sets of movies are rated equally well.
The minimal statistically detectable effect given the number of movies (62 and 39) can
be computed by examining the effect we have 50% power for in an independent t-test,
for example as computed by G*Power. Before we can compute the minimal statistically
detectable effect, we need to specify our alpha level. We know our sample size is limited, and
statistical power will be an issue. At the same time, we need to make a decision based on the
available data, as it will take many years before we have a larger sample size. In such a context
where the sample size is fixed, and a decision must be made, it is sensible to balance the Type
1 and Type 2 error in a compromise power analysis. Below, we determine an alpha level of
0.15 is a defensible decision. That means we have a rather high probability of incorrectly
concluding the two groups of movies have the same rating, but we do so to reduce the
probability of incorrectly concluding the two movies do not have the same rating, when
they actually have.
– Sunday, March 05, 2023 – 12:19:19
t tests - Means: Difference between two independent means (two groups)
Analysis: Sensitivity: Compute required effect size
Input: Tail(s) = Two
404

<!-- p.415 -->
13.8. Test Yourself
$\alpha$ err prob
=
0.15
Power (1-$\beta$ err prob)
=
0.5
Sample size group 1 =
62
Sample size group 2 =
39
Output: Noncentrality parameter 𝛿= 1.4420104
Critical t
=
1.4507883
Df
=
99
Effect size d
=
0.2947141
The Minimal Statistically Detectable Effect is thus d = 0.295.
A sensitivity analysis shows that given the sample size we can collect (n = 62 and 39), and
the smallest effect size of interest (half a scale point), and assuming a standard deviation of
movie ratings of sd = 0.9 (an estimate based on pilot data), statistical power is 91% is we
assume the difference in movie ratings is exactly 0. It is possible that movie ratings actually
differ slightly, and the difference is not exactly 0. If we assume the true difference in movie
ratings is 0.1 power is still 86%. This decent statistical power is a direct consequence of
increasing the alpha level. With a 5% Type 1 error rate, power would be 64% (assuming a
true difference between movies of 0.1), and the combined error rate would be ((100 - 64) +
5) = 41% , but by increasing the alpha level to 15% the combined error rate has dropped to
((100 - 86) + 15) = 29%, which means the probability of making an error, assuming H0 and
H1 are equally likely to be true, has been reduced.
TOSTER::power_t_TOST(
n = c(62, 39),
delta = 0.1,
sd = 0.9,
low_eqbound = -0.5,
high_eqbound = 0.5,
alpha = 0.05,
type = "two.sample"
)
We can conclude that we will decent power for our planned test, given our smallest effect
size of interest and our high alpha level.
3. Inferential goal
405

<!-- p.416 -->
Chapter 13. Preregistration and Transparency
Our inferential goal a statistical test while controlling our error rates, and therefore, we
plan to make a decision. We use the sensitivity analysis above to justify our error rates (but
we could also have used a compromise power analysis by more formally minimizing the
combined error rate, Maier & Lakens (2022)).
4. Informational Value of the Study
Finally, we evaluate the informational value of our study. First, we are using all available
data, and we have tried to reduce the combined Type 1 and Type 2 error rate by somewhat
balancing the two error rates. Our goal is to make a decision based on the available data.
Our decision has a relatively high probability to be wrong, but the value of our study is
that is allows us to make a decision as well as possible, given the available data. Therefore,
if anyone else wants to know the answer to the question if movies starring Brad Pitt and
Edward Norton are indeed equally good, our results will give the best possible answer we
currently have available, even if there is substantial remaining uncertainty after the study.
Q4: Write down your hypothesis on a statistical level and specify the code for this analysis.
Be as specific as possible. Look through the JARS recommendations above, and the checklist
by Wicherts et al. (2016), to make sure you did not miss any details you need to specify (e.g.,
how will you pre-process the data, which software version will you use, etc.).
We can now specify the test we plan to perform on a statistical level. We do not expect any
missing data or outliers, and will analyze all movie ratings in an equivalence test with equiva-
lence bounds of -0.5 and 0.5, and alpha level of 0.15, and as group sizes are unequal Welch’s
t-test (which does not assume equal variances) will be performed Delacre et al. (2017). The
following analysis code (which I will run in R version 4.2.0, and TOSTER package version
0.4.1) assumes the data will be stored in the imdb_ratings dataframe with a column for the
movie ratings for Brad Pitt (with the column name brad_pitt_score) and a column for the
movie ratings for Edward Norton (with the column name edward_norton_score)
TOSTER::t_TOST(
x = imdb_ratings$brad_pitt_score,
y = imdb_ratings$edward_norton_score,
low_eqbound = -0.5,
high_eqbound = 0.5,
eqbound_type = "raw",
alpha = 0.15,
var.equal = FALSE
)
Finally, we need to specify our criteria and how we will evaluate the results. The t_TOST
function will also perform a null-hypothesis significance test, which is convenient, because
we can now consider our hypothesis supported if the equivalence test is significant at p <
0.15, or when the 70% confidence interval falls completely within the equivalence bounds.
We can consider our hypothesis falsified if the null hypothesis significance test is significant
406

<!-- p.417 -->
13.8. Test Yourself
at p < 0.15. If neither of the two tests is significant, our results are inconclusive. If both
tests are significant, our hypothesis is also falsified, as there is an effect, but it is too small to
matter. So more formally, our hypothesis is corroborated if the TOST p < 0.015 & NHST
p > 0.015, it is falsified if NHST p < 0.015, and inconclusive otherwise.
We have now completed a preregistration of a very simple study. In real studies, the pre-
registration process is often not this easy. A sample size justification often requires some
knowledge about the variables in your analysis, power analyses become more uncertain
the more complex the analysis, and it might be challenging to make decisions about data
pre-processing and how to deal with outliers. If you struggle with your preregistration, you
might simply not be ready to preregister. You might not be in the tightening phase or your
research, or the equivalent of a phase 3 trial in clinical trials, and need to perform more
descriptive research before you can perform a real test of your hypothesis.
13.8.1 Practical Aspects of an Online Preregistration
Over the last years multiple online services have been created that allow you to preregister
your hypothesis plan. I will discuss three solutions: ZPID, OSF, and AsPredicted. In
decreasing order, these three services differ in how high they set the bar for researchers to
preregister on their platform. ZPID is specific for psychological science, the OSF is accessible
for anyone, and AsPredicted requires an email address from an academic institution to
preregister.
If you preregister, your preregistration will be archived. This will cost time (at ZPID due to
manual checks) and money (because of long-term data storage). You should only preregister
real studies (even though AsPredicted allows class assignments as preregistrations). For
an assignment it suffices to store a PDF file that contains all information related to your
preregistration, without actually creating a time-stamped version in one of these databases.
13.8.2 Pre-registering on PsychArchives by ZPID
Go to https://pasa.psycharchives.org. Log in with your ORCID if you have one or can make
one (which should be available to most people working or studying at a research institution),
or make a dedicated Leibniz Psychology account.
Click ‘Start a new submission’
and scroll down to the preregistration option and click it.
407
