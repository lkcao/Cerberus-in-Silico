# Conclusion

Source: van Buuren & Groothuis-Oudshoorn (2011) mice: Multivariate Imputation by Chained Equations in R, Journal of Statistical Software 45(3). PDF pages 55-67. Cite as [JSSmice/009_conclusion.md p.N].

<!-- p.55 -->
Journal of Statistical Software
55
would certainly be useful to have conversion functions mi2mids() and mids2mi() in order to
be able to combine the strengths of both packages.
8. Conclusion
The principle of fully conditional speciﬁcation (FCS) has now gained wide acceptance. Good
software is now available. Many applications using FCS have appeared, and many more will
follow. This paper documents a major update of MICE. FCS has recently been adopted and
implemented by SPSS, and was advertised by SPSS as the major methodological improvement
of SPSS Statistics 17.
In the years to come, attention will shift from computational issues to the question how we
can apply the methodology in a responsible way. We need guidelines on how to report MI, we
need a better understanding of the dangers and limitations of the technique, we need pooling
methods for special distributions, and we need entry-level texts that explain the idea and that
demonstrate how to use the techniques in practice. Assuming that this all happens, multiple
imputation using FCS will prove to be a great addition to our statistical tool chest.
Acknowledgements
Many people have been helpful in converting the original S-PLUS library into the R package
mice. We thank Jason Turner, Peter Malewski, Frank E. Harrell, John Fox and Roel de Jong
for their valuable contributions.
References
Abayomi K, Gelman A, Levy M (2008). “Diagnostics for Multivariate Imputations.” Journal
of the Royal Statistical Society C, 57(3), 273–291.
Adamczyk A, Palmer I (2008). “Religion and Initiation Into Marijuana Use: The Deterring
Role of Religious Friends.” Journal of Drug Issues, 38(3), 717–741.
Alati R, Mamun AA, Williams GM, O’callaghan M, Najman JM, Bor W (2006). “In Utero
Alcohol Exposure and Prediction of Alcohol Disorders in Early Adulthood: A Birth Cohort
Study.” Archives of General Psychiatry, 63(9), 1009–1016.
Albert PS, Follmann D (2009). “Shared-Parameter Models.” In G Fitzmaurice, M Davidian,
G Verbeke, G Molenberghs (eds.), Longitudinal Data Analysis, chapter 18, pp. 433–452.
CRC Press, Boca Raton, FL.
Ambler G, Omar RZ, Royston P, Kinsman R, Keogh BE, Taylor KM (2005). “Generic, Simple
Risk Stratiﬁcation Model for Heart Valve Surgery.” Circulation, 112(2), 224–231.
Arnold BC, Castillo E, Sarabia JM (1999). Conditional Speciﬁcation of Statistical Models.
Springer-Verlag, New York.
Arnold BC, Press SJ (1989). “Compatible Conditional Distributions.”Journal of the American
Statistical Association, 84, 152–156.

<!-- p.56 -->
56
mice: Multivariate Imputation by Chained Equations in R
Barnard J, Rubin DB (1999). “Small Sample Degrees of Freedom with Multiple Imputation.”
Biometrika, 86, 948–955.
Barosi G, Bergamaschi G, Marchetti M, Vannucchi AM, Guglielmelli P, Antonioli E, Massa
M, Rosti V, Campanelli R, Villani L, Viarengo G, Gattoni E, Gerli G, Specchia G, Tinelli
C, Rambaldi A, Barbui T (2007). “JAK2 V617F Mutational Status Predicts Progression
to Large Splenomegaly and Leukemic Transformation in Primary Myeloﬁbrosis.” Blood,
110(12), 4030–4036.
Brand JPL (1999).
Development, Implementation and Evaluation of Multiple Imputation
Strategies for the Statistical Analysis of Incomplete Data Sets. Ph.D. thesis, Erasmus Uni-
versity, Rotterdam.
Briggs A, Clark T, Wolstenholme J, Clarke P (2003). “Missing. . . Presumed at Random:
Cost-Analysis of Incomplete Data.” Health Economics, 12(5), 377–392.
Brunner EJ, Chandola T, Marmot MG (2007). “Prospective Eﬀect of Job Strain on General
and Central Obesity in the Whitehall II Study.” American Journal of Epidemiology, 165(7),
828–837.
Burton A, Billingham LJ, Bryan S (2007). “Cost-Eﬀectiveness in Clinical Trials: Using Mul-
tiple Imputation to Deal with Incomplete Cost Data.” Clinical Trials, 4(2), 154–161.
Butler RJ, Heron J (2008). “The Prevalence of Infrequent Bedwetting and Nocturnal Enuresis
in Childhood.” Scandinavian Journal of Urology and Nephrology, 42(3), 257–264.
Byrne J, Spence MS, Fretz E, Mildenberger R, Chase A, Berry B, Pi D, Janssen C, Klinke P,
Hilton D (2009). “Body Mass Index, Periprocedural Bleeding, and Outcome Following Per-
cutaneous Coronary Intervention (from the British Columbia Cardiac Registry).” American
Journal of Cardiology, 103(4), 507–511.
Caria MP, Bellocco R, Zambon A, Horton NJ, Galanti MR (2009). “Overweight and Percep-
tion of Overweight as Predictors of Smokeless Tobacco Use and of Cigarette Smoking in a
Cohort of Swedish Adolescents.” Addiction, 104(4), 661–668.
Chamberlain LJ, Crowley M, Tope D, Hodson R (2008).“Sexual Harassment in Organizational
Context.” Work and Occupations, 35(3), 262–295.
Chase AJ, Fretz EB, Warburton WP, Klinke WP, Carere RG, Pi D, Berry B, Hilton JD (2008).
“Association of the Arterial Access Site at Angioplasty with Transfusion and Mortality:
The M.O.R.T.A.L Study (Mortality Beneﬁt of Reduced Transfusion after Percutaneous
Coronary Intervention via the Arm or Leg).” Heart, 94(8), 1019–1025.
Clark TG, Altman DG (2003). “Developing a Prognostic Model in the Presence of Missing
Data: An Ovarian Cancer Case Study.” Journal of Clinical Epidemiology, 56(1), 28–37.
Clark TG, Bradburn MJ, Love SB, Altman DG (2003). “Survival Analysis Part IV: Further
Concepts and Methods in Survival Analysis.” British Journal of Cancer, 89(5), 781–786.
Clark TG, Stewart ME, Altman DG, Gabra H, Smyth JF (2001). “A Prognostic Model for
Ovarian Cancer.” British Journal of Cancer, 85(7), 944–952.

<!-- p.57 -->
Journal of Statistical Software
57
Collins LM, Schafer JL, Kam CM (2001). “A Comparison of Inclusive and Restrictive Strate-
gies in Modern Missing Data Procedures.” Psychological Methods, 6(3), 330–351.
Cook RD, Weisberg S (1999). Applied Regression Including Computing and Graphics. John
Wiley & Sons, New York.
Cottrell G, Mary JY, Barro D, Cot M (2005). “Is Malarial Placental Infection Related to
Peripheral Infection at Any Time of Pregnancy?” American Journal of Tropical Medicine
and Hygiene, 73(6), 1112–1118.
Cottrell G, Mary JY, Barro D, Cot M (2007). “The Importance of the Period of Malarial
Infection During Pregnancy on Birth Weight in Tropical Africa.” American Journal of
Tropical Medicine and Hygiene, 76(5), 849–854.
Cummings P, Rivara FP, Olson CM, Smith KM (2006). “Changes in Traﬃc Crash Mortality
Rates Attributed to Use of Alcohol, or Lack of a Seat Belt, Air Bag, Motorcycle Helmet,
or Bicycle Helmet, United States, 1982-2001.” Injury Prevention, 12(3), 148–154.
Deave T, Heron J, Evans J, Emond A (2008). “The Impact of Maternal Depression in Preg-
nancy on Early Child Development.” BJOG: An International Journal of Obstetrics and
Gynaecology, 115(8), 1043–1051.
Drechsler J, Rassler S (2008). “Does Convergence Really Matter?” In Shalabh, C Heumann
(eds.), Recent Advances in Linear Models and Related Areas – Essays in Honour of Helge
Toutenburg, pp. 341–355. Springer-Verlag, Berlin.
Fernandes AS, Jarman IH, Etchells TA, Fonseca JM, Biganzoli E, Bajdik C, Lisboa PJG
(2008). “Missing Data Imputation in Longitudinal Cohort Studies – Application of Plann-
Ard in Breast Cancer Survival.” In Proceedings – 7th International Conference on Machine
Learning and Applications, ICMLA 2008, pp. 644–649.
Finke R, Adamczyk A (2008). “Cross-National Moral Beliefs: The Inﬂuence of National
Religious Context.” Sociological Quarterly, 49(4), 617–652.
Garabed RB, Johnson WO, Gill J, Perez AM, Thurmond MC (2008). “Exploration of Asso-
ciations Between Governance and Economics and Country Level Foot-and-Mouth Disease
Status by Using Bayesian Model Averaging.” Journal of the Royal Statistical Society A,
171(3), 699–722.
Gelman A (2004). “Parameterization and Bayesian Modeling.” Journal of the American
Statistical Association, 99(466), 537–545.
Gelman A, Raghunathan TE (2001). “Discussion of Arnold et al. ‘Conditionally Speciﬁed
Distributions’.” Statistical Science, 16, 249–274.
Gerestein CG, Eijkemans MJC, Jong DD, van der Burg MEL, Dykgraaf RHM, Kooi GS,
Baalbergen A, Burger CW, Ansink, C A (2009). “The Prediction of Progression-Free and
Overall Survival in Women with an Advanced Stage of Epithelial Ovarian Carcinoma.”
BJOG: An International Journal of Obstetrics and Gynaecology, 116(3), 372–380.

<!-- p.58 -->
58
mice: Multivariate Imputation by Chained Equations in R
Giorgi R, Belot A, Gaudart J, Launoy G, the French Network of Cancer Registries FRANCIM
(2008). “The Performance of Multiple Imputation for Missing Covariate Data within the
Context of Regression Relative Survival Analysis.” Statistics in Medicine, 27(30), 6310–
6331.
Goldstein H, Carpenter JR, Kenward MG, Levin KA (2009). “Multilevel Models with Multi-
variate Mixed Response Types.” Statistical Modelling, 9(3), 173–179.
Grote FK, Oostdijk W, Keizer-Schrama SMM, Dekker FW, van Dommelen P, van Buuren
S, van der Kooij AML, Verkerk, H P, Wit JM (2007). “Referral Patterns of Children with
Poor Growth in Primary Health Care.” BMC Public Health, 7, 77.
Grote FK, van Dommelen P, Oostdijk W, Keizer-Schrama SMM, Verkerk PH, Wit JM, van
Buuren S (2008). “Developing Evidence-Based Guidelines for Referral for Short Stature.”
Archives of Disease in Childhood, 93(3), 212–217.
Harel O (2009). “The Estimation of R2 and Adjusted R2 in Incomplete Data Sets Using
Multiple Imputation.” Journal of Applied Statistics, 36(10), 1109–1118.
Harrell FE (2001). Regression Modeling Strategies, with Applications to Linear Models, Lo-
gistic Regression, and Survival Analysis. Springer-Verlag, New York.
Hartog JED, Lardenoije CMJG, Severens JL, Land JA, Evers JLH, Kessels AGH (2008).
“Screening Strategies for Tubal Factor Subfertility.” Human Reproduction, 23(8), 1840–
1848.
Heckerman D, Chickering DM, Meek C, Rounthwaite R, Kadie C (2001). “Dependency Net-
works for Inference, Collaborative Filtering, and Data Visualisation.” Journal of Machine
Learning Research, 1, 49–75.
Herman-Giddens ME, Slora EJ, Wasserman RC, Bourdony CJ, Bhapkar MV, Koch CG, Hase-
meier CM (1997). “Secondary Sexual Characteristics and Menses in Young Girls Seen in
Oﬃce Practice: A Study from the Pediatric Research in Oﬃce Settings Network.” Pedi-
atrics, 99(4), 505–512.
Heymans MW, van Buuren S, Knol DL, van Mechelen W, Vet HCWD (2007). “Variable
Selection under Multiple Imputation Using the Bootstrap in a Prognostic Study.” BMC
Medical Research Methodology, 7, 33.
Hill JL, Reiter JP, Zanutto EL (2004). “A Comparison of Experimental and Observational
Data Analyses.” In A Gelman, XL Meng (eds.), Applied Bayesian Modeling and Causal
Inference from Incomplete-Data Perspectives, chapter 5, pp. 49–60. John Wiley & Sons,
New York.
Hille ETM, Elbertse L, Gravenhorst JN, Brand R, Verloove-Vanhorick SP (2005). “Nonre-
sponse Bias in a Follow-Up Study of 19-Year-Old Adolescents Born as Preterm Infants.”
Pediatrics, 116(5).
Hille ETM, Weisglas-Kuperus N, van Goudoever JB, Jacobusse GW, Ens-Dokkum MH, Groot
LD, Wit JM, Geven WB, Kok JH, Kleine MJKD, Koll´EE LAA, Mulder ALM, van Straaten

<!-- p.59 -->
Journal of Statistical Software
59
HLM, Vries LSD, van Weissenbruch MM, Verloove-Vanhorick SP (2007). “Functional Out-
comes and Participation in Young Adulthood for Very Preterm and Very Low Birth Weight
Infants: The Dutch Project on Preterm and Small for Gestational Age Infants at 19 Years
of Age.” Pediatrics, 120(3).
HindorﬀLA, Rice KM, Lange LA, Diehr P, Halder I, Walston J, Kwok P, Ziv E, Nievergelt C,
Cummings SR, Newman AB, Tracy RP, Psaty BM, Reiner AP (2008). “Common Variants
in the CRP Gene in Relation to Longevity and Cause-Speciﬁc Mortality in Older Adults:
The Cardiovascular Health Study.” Atherosclerosis, 197(2), 922–930.
Horton NJ, Kleinman KP (2007). “Much Ado About Nothing: A Comparison of Missing
Data Methods and Software to Fit Incomplete Data Regression Models.” The American
Statistician, 61(1), 79–90.
Horton NJ, Lipsitz SR (2001). “Multiple Imputation in Practice: Comparison of Software
Packages for Regression Models with Missing Variables.” The American Statistician, 55,
244–254.
Horwood J, Salvi G, Thomas K, Duﬀy L, Gunnell D, Hollis C, Lewis G, Menezes P, Thompson
A, Wolke D, Zammit S, Harrison G (2008). “Iq and Non-Clinical Psychotic Symptoms in 12-
Year-Olds: Results from the Alspac Birth Cohort.” British Journal of Psychiatry, 193(3),
185–191.
Hox JJ (2002). Multilevel Analysis. Techniques and Applications. Lawrence Erlbaum Asso-
ciates, Mahwah, NJ.
Huo D, Adebamowo CA, Ogundiran TO, Akang EE, Campbell O, Adenipekun A, Cummings
S, Fackenthal J, Ademuyiwa F, Ahsan H, Olopade OI (2008). “Parity and Breastfeeding
Are Protective Against Breast Cancer in Nigerian Women.” British Journal of Cancer,
98(5), 992–996.
Imai K, King G, Lau O (2008). “Toward a Common Framework for Statistical Analysis and
Development.” Journal of Computational and Graphical Statistics, 17(4), 1–22.
Ip EH, Wang YJ (2009). “Canonical Representation of Conditionally Speciﬁed Multivariate
Discrete Distributions.” Journal of Multivariate Analysis, 100(6), 1282–1290.
Jacobusse GW (2005).
WinMICE User’s Manual.
TNO Quality of Life, Leiden.
URL
http://www.multiple-imputation.com/.
Jensen M, Roy A (2008). “Staging Exchange Partner Choices: When Do Status and Reputa-
tion Matter?” Academy of Management Journal, 51(3), 495–516.
Kasim RM, Raudenbush SW (1998). “Application of Gibbs Sampling to Nested Variance
Components Models with Heterogeneous Within-Group Variance.” Journal of Educational
and Behavioral Statistics, 23(2), 93–116.
Kekitiinwa A, Lee KJ, Walker AS, Maganda A, Doerholt K, Kitaka SB, Asiimwe A, Judd
A, Musoke P, Gibb DM (2008). “Diﬀerences in Factors Associated with Initial Growth,
Cd4, and Viral Load Responses to Art in HIV-Infected Children in Kampala, Uganda, and
the United Kingdom/Ireland.” Journal of Acquired Immune Deﬁciency Syndromes, 49(4),
384–392.

<!-- p.60 -->
60
mice: Multivariate Imputation by Chained Equations in R
Kennickell AB (1991). “Imputation of the 1989 Survey of Consumer Finances: Stochastic
Relaxation and Multiple Imputation.” ASA 1991 Proceedings of the Section on Survey
Research Methods, pp. 1–10.
Klein LW, Kolm P, Xu X, Krone RJ, Anderson HV, Rumsfeld JS, Brindis RG, Weintraub
WS (2009). “A Longitudinal Assessment of Coronary Interventional Program Quality – A
Report from the American College of Cardiology-National Cardiovascular Data Registry.”
JACC: Cardiovascular Interventions, 2(2), 136–143.
Klein MB, Mack CD, Kramer CB, Heimbach DM, Gibran NS, Rivara FP (2008). “Inﬂuence
of Injury Characteristics and Payer Status on Burn Treatment Location in Washington
State.” Journal of Burn Care and Research, 29(3), 435–440.
Kleinbaum DG, Kupper LL, Muller KE (1988). Applied Regression Analysis and other Mul-
tivariate Methods. 2nd edition. PWS-Kent, Boston.
Li KH, Meng XL, Raghunathan TE, Rubin DB (1991). “Signiﬁcance Levels from Repeated
p-values with Multiply-Imputed Data.” Statistica Sinica, 1, 65–92.
Little RJA (1988).
“Missing Data Adjustments in Large Surveys.”
Journal of Business
Economics and Statistics, 6, 287–301.
Little RJA (2009a). “Comments on: Missing Data Methods in Longitudinal Studies: A
Review.” Test, 18, 47–50.
Little RJA (2009b). “Selection and Pattern-Mixture Models.” In G Fitzmaurice, M Davidian,
G Verbeke, G Molenberghs (eds.), Longitudinal Data Analysis, chapter 18, pp. 409–431.
CRC Press, Boca Raton, Fl.
Little RJA, Rubin DB (2002). Statistical Analysis with Missing Data. 2nd edition. John
Wiley & Sons, New York.
Lumley T (2010).
mitools: Tools for Multiple Imputation of Missing Data.
R package
version 2.0.1, URL http://CRAN.R-project.org/package=mitools.
MacLeod J, Hickman M, Bowen E, Alati R, Tilling K, Smith GD (2008). “Parental Drug Use,
Early Adversities, Later Childhood Problems and Children’s Use of Tobacco and Alcohol
at Age 10: Birth Cohort Study.” Addiction, 103(10), 1731–1743.
Marshall A, Billingham LJ, Bryan S (2009). “Can We Aﬀord to Ignore Missing Data in
Cost-Eﬀectiveness Analyses?” European Journal of Health Economics, 10(1), 1–3.
McCaul KA, Fritschi L, Baade P, Coory M (2008). “The Incidence of Second Primary Invasive
Melanoma in Queensland, 1982–2003.” Cancer Causes and Control, 19(5), 451–458.
McClelland RL, Kronmal RA, Haessler J, Blumenthal RS, GoﬀJ (2008). “Estimation of Risk
Factor Associations when the Response Is Inﬂuenced by Medication Use: An Imputation
Approach.” Statistics in Medicine, 27(24), 5039–5053.
Melhem NM, Brent DA, Ziegler M, Iyengar S, Kolko D, Oquendo M, Birmaher B, Burke
A, Zelazny J, Stanley B, Mann, J J (2007). “Familial Pathways to Early-Onset Suicidal
Behavior: Familial and Individual Antecedents of Suicidal Behavior.” American Journal of
Psychiatry, 164(9), 1364–1370.

<!-- p.61 -->
Journal of Statistical Software
61
Meng XL (1995). “Multiple Imputation with Uncongenial Sources of Input.” Statistical Sci-
ence, 10, 538–573.
Meng XL, Rubin DB (1992). “Performing Likelihood Ratio Tests with Multiple-Imputed Data
Sets.” Biometrika, 79(1), 103–111.
Michel L, Giorgi R, Villes V, Poizot-Martin I, Dellamonica P, Spire B, Protopopescu C,
Carrieri MP (2009). “Withdrawal Symptoms as a Predictor of Mortality in Patients HIV-
Infected Through Drug Use and Receiving Highly Active Antiretroviral Therapy (Haart).”
Drug and Alcohol Dependence, 99(1-3), 96–104.
Moons KGM, Donders R, Stijnen T, Harrell FJ (2006). “Using the Outcome for Imputation of
Missing Predictor Values was Preferred.” Journal of Clinical Epidemiology, 59(10), 1092–
1101.
Morgenstern M, Wiborg G, Isensee B, Hanewinkel R (2009). “School-Based Alcohol Educa-
tion: Results of a Cluster-Randomized Controlled Trial.” Addiction, 104(3), 402–412.
Mueller BA, Cummings P, Rivara FP, Brooks MA, Terasaki RD (2008). “Injuries of the Head,
Face, and Neck in Relation to Ski Helmet Use.” Epidemiology, 19(2), 270–276.
Mumtaz G, Tamim H, Kanaan M, Khawaja M, Khogali M, Wakim G, Yunis KA (2007).
“Eﬀect of Consanguinity on Birth Weight for Gestational Age in a Developing Country.”
American Journal of Epidemiology, 165(7), 742–752.
Nash D, Katyal M, Brinkhof MWG, Keiser O, May M, Hughes R, Dabis F, Wood R, Sprinz
E, Schechter M, Egger M (2008). “Long-Term Immunologic Response to Antiretroviral
Therapy in Low-Income Countries: A Collaborative Analysis of Prospective Studies.” Aids,
22(17), 2291–2302.
O’Callaghan FV, O’Callaghan M, Najman JM, Williams GM, Bor W, Alati R (2006). “Predic-
tion of Adolescent Smoking from Family and Social Risk Factors at 5 Years, and Maternal
Smoking in Pregnancy and at 5 and 14 Years.” Addiction, 101(2), 282–290.
Orsini N, Bellocco R, Bottai M, Pagano M, Michaelsson K, Wolk A (2008a). “Combined
Eﬀects of Obesity and Physical Activity in Predicting Mortality among Men.” Journal of
Internal Medicine, 264(5), 442–451.
Orsini N, Mantzoros CS, Wolk A (2008b). “Association of Physical Activity with Cancer
Incidence, Mortality, and Survival: A Population-Based Study of Men.” British Journal of
Cancer, 98(11), 1864–1869.
Oudshoorn K, van Buuren S, van Rijckevorsel JLA (1999).
Flexible Multiple Imputation
by Chained Equations of the AVO-95 Survey, volume PG/VGZ/00.045.
TNO Preven-
tion and Health, Leiden. URL http://www.stefvanbuuren.nl/publications/Flexible%
20multiple%20-%20TNO99045%201999.pdf.
Pedhazur EJ (1973). Multiple Regression in Behavioral Research. 2nd edition. Holt, Rinehart
and Winston, New York.

<!-- p.62 -->
62
mice: Multivariate Imputation by Chained Equations in R
Prompers L, Schaper N, Apelqvist J, Edmonds M, Jude E, Mauricio D, Uccioli L, Urbancic
V, Bakker K, Holstein P, Jirkovska A, Piaggesi A, Ragnarson-Tennvall G, Reike H, Spraul
M, van Acker K, van Baal J, van Merode F, Ferreira I, Huijberts M (2008). “Prediction of
Outcome in Individuals with Diabetic Foot Ulcers: Focus on the Diﬀerences Between Indi-
viduals with and without Peripheral Arterial Disease. the Eurodiale Study.” Diabetologia,
51(5), 747–755.
Raghunathan T, Bondarenko I (2007). “Diagnostics for Multiple Imputations.” SSRN. URL
http://ssrn.com/abstract=1031750.
Raghunathan TE, Lepkowski JM, van Hoewyk J, Solenberger P (2001). “A Multivariate
Technique for Multiply Imputing Missing Values Using a Sequence of Regression Models.”
Survey Methodology, 27, 85–95.
Rahman A, Reed E, Underwood M, Shipley, E M, Omar RZ (2008). “Factors Aﬀecting
Self-Eﬃcacy and Pain Intensity in Patients with Chronic Musculoskeletal Pain Seen in a
Specialist Rheumatology Pain Clinic.” Rheumatology, 47(12), 1803–1808.
Ramchandani PG, Stein A, O’Connor TG, Heron J, Murray L, Evans J (2008). “Depression
in Men in the Postnatal Period and Later Child Psychopathology: A Population Cohort
Study.” Journal of the American Academy of Child and Adolescent Psychiatry, 47(4),
390–398.
R Development Core Team (2011). R: A Language and Environment for Statistical Computing.
R Foundation for Statistical Computing, Vienna, Austria. ISBN 3-900051-07-0, URL http:
//www.R-project.org/.
Roudsari B, Field C, Caetano R (2008). “Clustered and Missing Data in the Us National
Trauma Data Bank: Implications for Analysis.” Injury Prevention, 14(2), 96–100.
Roudsari BS, Nathens AB, Cameron P, Civil I, Gruen RL, Koepsell TD, Lecky FE, Lefering
RL, Liberman M, Mock CN, Oestern HJ, Schildhauer TA, Waydhas C, Rivara FP (2007).
“International Comparison of Prehospital Trauma Care Systems.” Injury, 38(9), 993–1000.
Rouxel A, Hejblum G, Bernier MO, Bo¨elle PY, M´en´egaux F, Mansour G, Hoang C, Au-
rengo A, Leenhardt L (2004). “Prognostic Factors Associated with the Survival of Patients
Developing Loco-Regional Recurrences of Diﬀerentiated Thyroid Carcinomas.” Journal of
Clinical Endocrinology and Metabolism, 89(11), 5362–5368.
Royston P (2004). “Multiple Imputation of Missing Values.” The Stata Journal, 4, 227–241.
Royston P (2005). “Multiple Imputation of Missing Values: Update.” The Stata Journal,
5(2), 188–201.
Royston P, Parmar MKB, Sylvester R (2004). “Construction and Validation of a Prognostic
Model Across Several Studies, with an Application in Superﬁcial Bladder Cancer.” Statistics
in Medicine, 23(6), 907–926.
Royston P, White IR (2011). “Multiple Imputation by Chained Equations (MICE): Implemen-
tation in Stata.” Journal of Statistical Software, 45(4), 1–20. URL http://www.jstatsoft.
org/v45/i04/.

<!-- p.63 -->
Journal of Statistical Software
63
Rubin DB (1976). “Inference and Missing Data.” Biometrika, 63, 581–590.
Rubin DB (1987). Multiple Imputation for Nonresponse in Surveys. John Wiley & Sons, New
York.
Rubin DB (1996). “Multiple Imputation after 18+ Years.” Journal of the American Statistical
Association, 91(434), 473–489.
Rubin DB (2003). “Nested Multiple Imputation of Nmes via Partially Incompatible MCMC.”
Statistica Neerlandica, 57(1), 3–18.
Rubin DM, Downes KJ, O’reilly ALR, Mekonnen R, Luan X, Localio R (2008). “Impact of
Kinship Care on Behavioral Well-Being for Children in Out-of-Home Care.” Archives of
Pediatrics and Adolescent Medicine, 162(6), 550–556.
Sabin CA, Lee KJ, Dunn D, Porter K, Bansi RGL, Hill T, Phillips AN, Schwenk A, Leen
C, Delpech V, Anderson J, Gazzard B, Johnson M, Easterbrook P, Walsh J, Fisher M,
Orkin C (2008). “Treatment Switches after Viral Rebound in HIV-Infected Adults Starting
Antiretroviral Therapy: Multicentre Cohort Study: The United Kingdom Collaborative
HIV Cohort (CHIC) Study.” Aids, 22(15), 1943–1950.
Samant UB, Mack CD, Koepsell T, Rivara FP, Vavilala MS (2008). “Time of Hypotension
and Discharge Outcome in Children with Severe Traumatic Brain Injury.” Journal of Neu-
rotrauma, 25(5), 495–502.
Sarkar D (2008). lattice: Multivariate Data Visualization with R. Springer-Verlag, New York.
Schafer JL (1997). Analysis of Incomplete Multivariate Data. Chapman & Hall, London.
Schafer JL, Yucel RM (2002). “Computational Strategies for Multivariate Linear Mixed-
Eﬀects Models with Missing Values.” Journal of Computational and Graphical Statistics,
11(2), 437–457.
Schnoll RA, Rukstalis M, Wileyto EP, Shields AE (2006). “Smoking Cessation Treatment
by Primary Care Physicians. an Update and Call for Training.” American Journal of
Preventive Medicine, 31(3), 233–239.
Schunk D (2008). “A Markov Chain Monte Carlo Algorithm for Multiple Imputation in Large
Surveys.” Advances in Statistical Analysis, 92(1), 101–114.
Sharma R, Zucknick M, London R, Kacevska M, Liddle C, Clarke SJ (2008). “Systemic
Inﬂammatory Response Predicts Prognosis in Patients with Advanced-Stage Colorectal
Cancer.” Clinical Colorectal Cancer, 7(5), 331–337.
Shen Z (2000). Nested Multiple Imputation. Ph.D. thesis, Harvard University, Department of
Statistics.
Sisk JE, Hebert PL, Horowitz CR, McLaughlin MA, Wang JJ, Chassin MR (2006). “Eﬀects
of Nurse Management on the Quality of Heart Failure Care in Minority Communities: A
Randomized Trial.” Annals of Internal Medicine, 145(4), 273–283.

<!-- p.64 -->
64
mice: Multivariate Imputation by Chained Equations in R
Smith GCS, Crossley JA, Aitken DA, Pell JP, Cameron AD, Connor JM, Dobbie R (2004a).
“First-Trimester Placentation and the Risk of Antepartum Stillbirth.” Journal of the Amer-
ican Medical Association, 292(18), 2249–2254.
Smith GCS, Wood AM, Pell JP, White IR, Crossley JA, Dobbie R (2004b). “Second-Trimester
Maternal Serum Levels of Alpha-Fetoprotein and the Subsequent Risk of Sudden Infant
Death Syndrome.” New England Journal of Medicine, 351(10), 978–986.
Sommer M, Geurts JWJM, Stessel B, Kessels AGH, Peters ML, Patijn J, van Kleef M, Kremer
B, Marcus MAE (2009). “Prevalence and Predictors of Postoperative Pain after Ear, Nose,
and Throat Surgery.” Archives of Otolaryngology – Head and Neck Surgery, 135(2), 124–
130.
Souverein OW, Zwinderman AH, Tanck, T MW (2006). “Multiple Imputation of Missing
Genotype Data for Unrelated Individuals.” Annals of Human Genetics, 70(3), 372–381.
SPSS Inc (2008a). SPSS 17 Algorithms. SPSS Inc., Chicago, IL.
SPSS Inc (2008b). SPSS 17 Missing Values. SPSS Inc., Chicago, IL.
Statistical Solutions (2001). SOLAS for Missing Data Analysis. Statistical Solutions, Cork,
Ireland. URL http://www.solasmissingdata.com/.
Su YS, Gelman A, Hill J, Yajima M (2011). “Multiple Imputation with Diagnostics (mi) in R:
Opening Windows into the Black Box.” Journal of Statistical Software, 45(2), 1–31. URL
http://www.jstatsoft.org/v45/i02/.
Sundell K, Hansson K, L¨ofholm CA, Olsson T, Gustle LH, Kadesj¨o C (2008). “The Trans-
portability of Multisystemic Therapy to Sweden: Short-Term Results from a Randomized
Trial of Conduct-Disordered Youths.” Journal of Family Psychology, 22(4), 550–560.
Tanasoiu C, Colonescu C (2008). “Determinants of Support for European Integration: The
Case of Bulgaria.” European Union Politics, 9(3), 363–377.
Templ M, Alfons A, Kowarik A (2011). VIM: Visualization of Imputation of Missing Values.
R package version 2.0.3, URL http://CRAN.R-project.org/package=VIM.
Thein HH, Yi Q, Dore GJ, Krahn MD (2008). “Natural History of Hepatitis C Virus In-
fection in HIV-Infected Individuals and the Impact of HIV in the Era of Highly Active
Antiretroviral Therapy: A Meta-Analysis.” Aids, 22(15), 1979–1991.
Tiemeier H, van Dijck W, Hofman A, Witteman JCM, Stijnen T, Breteler MMB (2004).
“Relationship Between Atherosclerosis and Late-Life Depression: The Rotterdam Study.”
Archives of General Psychiatry, 61(4), 369–376.
Ton TGN, Longstreth J, Koepsell T (2009). “Active and Passive Smoking and Risk of Nar-
colepsy in People with Hla Dqb1*0602: A Population-Based Case-Control Study.” Neu-
roepidemiology, 32(2), 114–121.
van Buuren S (2007). “Multiple Imputation of Discrete and Continuous Data by Fully Con-
ditional Speciﬁcation.” Statistical Methods in Medical Research, 16(3), 219–242.

<!-- p.65 -->
Journal of Statistical Software
65
van Buuren S (2010). “Multiple Imputation of Multilevel Data.” In JJ Hox, K Roberts (eds.),
The Handbook of Advanced Multilevel Analysis, chapter 10, pp. 173–196. Routledge, Milton
Park, UK.
van Buuren S (2012). Flexible Imputation of Missing Data. Chapman & Hall/CRC, Boca
Raton, FL.
van Buuren S, Boshuizen HC, Knook DL (1999). “Multiple Imputation of Missing Blood
Pressure Covariates in Survival Analysis.” Statistics in Medicine, 18(6), 681–694.
van Buuren S, Boshuizen HC, Reijneveld, A S (2006a). “Toward Targeted Hypertension
Screening Guidelines.” Medical Decision Making, 26(2), 145–153.
van Buuren S, Brand JPL, Groothuis-Oudshoorn CGM, Rubin DB (2006b). “Fully Condi-
tional Speciﬁcation in Multivariate Imputation.” Journal of Statistical Computation and
Simulation, 76(12), 1049–1064.
van Buuren S, Groothuis-Oudshoorn K (2011). mice: Multivariate Imputation by Chained
Equations. R package version 2.9, URL http://CRAN.R-project.org/package=mice.
van Buuren S, Oudshoorn K (2000).
Multivariate Imputation by Chained Equations:
MICE V1.0 User’s Manual, volume Pg/Vgz/00.038.
TNO Prevention and Health,
Leiden.
URL http://www.stefvanbuuren.nl/publications/mice%20v1.0%20manual%
20tno00038%202000.pdf.
van den Hout WB, Goekoop-Ruiterman YPM, Allaart CF, Vries-Bouwstra JKD, Hazes, M
JM, Kerstens PJSM, van Zeben D, Hulsmans HMJ, Jonge-Bok JMD, Sonnaville PBJD,
Dijkmans BAC, Breedveld FC (2009). “Cost-Utility Analysis of Treatment Strategies in
Patients with Recent-Onset Rheumatoid Arthritis.” Arthritis Care and Research, 61(3),
291–299.
van der Hulst M, Vollenbroek-Hutten MMR, Groothuis-Oudshoorn KG, Hermens HJ (2008).
“Multidisciplinary Rehabilitation Treatment of Patients with Chronic Low Back Pain: A
Prognostic Model for Its Outcome.” Clinical Journal of Pain, 24(5), 421–430.
van Oijen M, Jong FJD, Witteman JCM, Hofman A, Koudstaal PJ, Breteler, B MM (2007).
“Atherosclerosis and Risk for Dementia.” Annals of Neurology, 61(5), 403–410.
van Vlierberghe L, Braet C, Goossens L, Rosseel Y, Mels S (2009). “Psychological Disorder,
Symptom Severity and Weight Loss in Inpatient Adolescent Obesity Treatment.” Interna-
tional Journal of Pediatric Obesity, 4(1), 36–44.
van Wouwe JP, Lanting CI, van Dommelen P, Treﬀers PE, van Buuren S (2009). “Breastfeed-
ing Duration Related to Practised Contraception in The Netherlands.” Acta Paediatrica,
International Journal of Paediatrics, 98(1), 86–90.
Veenstra R, Lindenberg S, Winter AFD, Oldehinkel AJ, Verhulst FC, Ormel J (2005).
“Bullying and Victimization in Elementary Schools: A Comparison of Bullies, Victims,
Bully/Victims, and Uninvolved Preadolescents.” Developmental Psychology, 41(4), 672–
682.

<!-- p.66 -->
66
mice: Multivariate Imputation by Chained Equations in R
Venables WN, Ripley BD (2002). Modern Applied Statistics with S. 4th edition. Springer-
Verlag, New York.
Walker AS, Mulenga V, Sinyinza F, Lishimpi K, Nunn A, Chintu C, Gibb DM (2006). “Deter-
minants of Survival without Antiretroviral Therapy after Infancy in HIV-1-Infected Zam-
bian Children in the Chap Trial.” Journal of Acquired Immune Deﬁciency Syndromes,
42(5), 637–645.
Ward L, Franks P (2007). “Changes in Health Care Expenditure Associated with Gaining or
Losing Health Insurance.” Annals of Internal Medicine, 146(11), 768–774.
White IR, Daniel R, Royston P (2010). “Avoiding Bias Due to Perfect Prediction in Mul-
tiple Imputation of Incomplete Categorical Variables.” Computational Statistics & Data
Analysis, 54, 2267–2275.
Wiles NJ, Jones GT, Haase AM, Lawlor DA, Macfarlane GJ, Lewis G (2008). “Physical
Activity and Emotional Problems Amongst Adolescents.” Social Psychiatry and Psychiatric
Epidemiology, 43(10), 765–772.
Wolfe F, Caplan L, Michaud K (2006). “Treatment for Rheumatoid Arthritis and the Risk
of Hospitalization for Pneumonia: Associations with Prednisone, Disease-Modifying An-
tirheumatic Drugs, and Anti-Tumor Necrosis Factor Therapy.” Arthritis and Rheumatism,
54(2), 628–634.
Wood AM, White IR, Royston P (2008). “How Should Variable Selection Be Performed with
Multiply Imputed Data?” Statistics in Medicine, 27(17), 3227–3246.
Yu LM, Burton A, Rivero-Arias O (2007). “Evaluation of Software for Multiple Imputation
of Semi-Continuous Data.” Statistical Methods in Medical Research, 16, 243–258.
Yucel RM (2008). “Multiple Imputation Inference for Multivariate Multilevel Continuous
Data with Ignorable Non-Response.” Philosophical Transactions of the Royal Society A,
366, 2389–2403.
Aﬃliation:
Stef van Buuren
TNO
P.O. Box 2215
2301 CE Leiden, The Netherlands
and
Department of Methodology and Statistics, FSS
University of Utrecht
E-mail: stef.vanbuuren@tno.nl
URL: http://www.stefvanbuuren.nl

<!-- p.67 -->
Journal of Statistical Software
67
Karin Groothuis-Oudshoorn
MB-HTSR, University of Twente
P.O. Box 217
7500 AE Enschede, The Netherlands
E-mail: c.g.m.oudshoorn@utwente.nl
URL: http://www.twentestat.nl
Journal of Statistical Software
http://www.jstatsoft.org/
published by the American Statistical Association
http://www.amstat.org/
Volume 45, Issue 3
Submitted: 2009-09-01
December 2011
Accepted: 2011-05-30
