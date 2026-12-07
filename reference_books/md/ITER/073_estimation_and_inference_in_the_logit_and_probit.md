# Regression with a Binary Dependent Variable > Estimation and Inference in the Logit and Probit Models

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 258-261. Cite as [ITER/073_estimation_and_inference_in_the_logit_and_probit.md p.N].

<!-- p.258 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
257
#> z test of coefficients:
#>
#>
Estimate Std. Error
z value
Pr(>|z|)
#> (Intercept) -4.12556
0.34597 -11.9245 < 2.2e-16 ***
#> pirat
5.37036
0.96376
5.5723 2.514e-08 ***
#> blackyes
1.27278
0.14616
8.7081 < 2.2e-16 ***
#> ---
#> Signif. codes:
0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
We obtain
\
P(deny = 1|P/Iratio, black) = F(−4.13
(0.35) + 5.37
(0.96)P/I ratio + 1.27
(0.15)black).
(11.7)
As for the Probit model (11.6) all model coefficients are highly significant and we obtain positive
estimates for the coefficients on P/I ratio and black. For comparison we compute the predicted
probability of denial for two hypothetical applicants that differ in race and have a P/I ratio of 0.3.
# 1. compute predictions for P/I ratio = 0.3
predictions <- predict(denylogit2,
newdata = data.frame("black" = c("no", "yes"),
"pirat" = c(0.3, 0.3)),
type = "response")
predictions
#>
1
2
#> 0.07485143 0.22414592
# 2. Compute difference in probabilities
diff(predictions)
#>
2
#> 0.1492945
We find that the white applicant faces a denial probability of only 7.5%, while the African American is
rejected with a probability of 22.4%, a difference of 14.9% points.
Comparison of the Models
The Probit model and the Logit model deliver only approximations to the unknown population regression
function E(Y |X). It is not obvious how to decide which model to use in practice. The linear probability
model has the clear drawback of not being able to capture the nonlinear nature of the population
regression function and it may predict probabilities to lie outside the interval [0, 1]. Probit and Logit
models are harder to interpret but capture the nonlinearities better than the linear approach: both
models produce predictions of probabilities that lie inside the interval [0, 1]. Predictions of all three
models are often close to each other. The book suggests to use the method that is easiest to use in the
statistical software of choice. As we have seen, it is equally easy to estimate Probit and Logit model
using R. We can therefore give no general recommendation which method to use.
11.3
Estimation and Inference in the Logit and Probit Models
So far nothing has been said about how Logit and Probit models are estimated by statistical software.
The reason why this is interesting is that both models are nonlinear in the parameters and thus cannot

<!-- p.259 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
258
be estimated using OLS. Instead one relies on maximum likelihood estimation (MLE). Another approach
is estimation by nonlinear least squares (NLS).
Nonlinear Least Squares
Consider the multiple regression Probit model
E(Yi|X1i, . . . , Xki) = P(Yi = 1|X1i, . . . , Xki) = Φ(β0 + β1X1i + · · · + βkXki).
(11.8)
Similarly to OLS, NLS estimates the parameters β0, β1, . . . , βk by minimizing the sum of squared
mistakes
n
X
i=1
[Yi −Φ(b0 + b1X1i + · · · + bkXki)]2 .
NLS estimation is a consistent approach that produces estimates which are normally distributed in
large samples. In R there are functions like nls() from package stats which provide algorithms for
solving nonlinear least squares problems. However, NLS is inefficient, meaning that there are estimation
techniques that have a smaller variance which is why we will not dwell any further on this topic.
Maximum Likelihood Estimation
In MLE we seek to estimate the unknown parameters choosing them such that the likelihood of drawing
the sample observed is maximized. This probability is measured by means of the likelihood function,
the joint probability distribution of the data treated as a function of the unknown parameters. Put
differently, the maximum likelihood estimates of the unknown parameters are the values that result in
a model which is most likely to produce the observed data. It turns out that MLE is more efficient
than NLS.
As maximum likelihood estimates are normally distributed in large samples, statistical inference for
coefficients in nonlinear models like Logit and Probit regression can be made using the same tools that
are used for linear regression models: we can compute t-statistics and confidence intervals.
Many software packages use an MLE algorithm for estimation of nonlinear models. The function glm()
uses an algorithm named iteratively reweighted least squares.
Measures of Fit
It is important to be aware that the usual R2 and ¯R2 are invalid for nonlinear regression models. The
reason for this is simple: both measures assume that the relation between the dependent and the
explanatory variable(s) is linear. This obviously does not hold for Probit and Logit models. Thus R2
need not lie between 0 and 1 and there is no meaningful interpretation. However, statistical software
sometimes reports these measures anyway.
There are many measures of fit for nonlinear regression models and there is no consensus which one
should be reported. The situation is even more complicated because there is no measure of fit that is
generally meaningful. For models with a binary response variable like deny, one could use the following
rule:
If Yi = 1 and
\
P(Yi|Xi1, . . . , Xik) > 0.5 or if Yi = 0 and
\
P(Yi|Xi1, . . . , Xik) < 0.5, consider the Yi as
correctly predicted. Otherwise Yi is said to be incorrectly predicted. The measure of fit is the share
of correctly predicted observations. The downside of such an approach is that it does not mirror the
quality of the prediction: whether
\
P(Yi = 1|Xi1, . . . , Xik) = 0.51 or
\
P(Yi = 1|Xi1, . . . , Xik) = 0.99 is
not reflected, we just predict Yi = 1.1
1This is in contrast to the case of a numeric dependent variable where we use the squared errors for assessment of the
quality of the prediction.

<!-- p.260 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
259
An alternative to the latter are so called pseudo-R2 measures. In order to measure the quality of the
fit, these measures compare the value of the maximized (log-)likelihood of the model with all regressors
(the full model) to the likelihood of a model with no regressors (null model, regression on a constant).
For example, consider a Probit regression. The pseudo-R2 is given by
pseudo-R2 = 1 −
ln(f max
full )
ln(f max
null )
where f max
j
∈[0, 1] denotes the maximized likelihood for model j.
The reasoning behind this is that the maximized likelihood increases as additional regressors are added
to the model, similarly to the decrease in SSR when regressors are added in a linear regression model.
If the full model has a similar maximized likelihood as the null model, the full model does not really
improve upon a model that uses only the information in the dependent variable, so pseudo-R2 ≈0.
If the full model fits the data very well, the maximized likelihood should be close to 1 such that
ln(f max
full ) ≈0 and pseudo-R2 ≈1. See Appendix 11.2 of the book for more on MLE and pseudo-R2
measures.
summary() does not report pseudo-R2 for models estimated by glm() but we can use the entries residual
deviance (deviance) and null deviance (null.deviance) instead. These are computed as
deviance = −2 ×

ln(f max
saturated) −ln(f max
full )

and
null deviance = −2 × [ln(f max
saturated) −ln(f max
null )]
where f max
saturated is the maximized likelihood for a model which assumes that each observation has its
own parameter (there are n + 1 parameters to be estimated which leads to a perfect fit). For models
with a binary dependent variable, it holds that
pseudo-R2 = 1 −
deviance
null deviance = 1 −
ln(f max
full )
ln(f max
null ).
We now compute the pseudo-R2 for the augmented Probit model of mortgage denial.
# compute pseudo-R2 for the probit model of mortgage denial
pseudoR2 <- 1 - (denyprobit2$deviance) / (denyprobit2$null.deviance)
pseudoR2
#> [1] 0.08594259
Another way to obtain the pseudo-R2 is to estimate the null model using glm() and extract the
maximized log-likelihoods for both the null and the full model using the function logLik().
# compute the null model
denyprobit_null <- glm(formula = deny ~ 1,
family = binomial(link = "probit"),
data = HMDA)
# compute the pseudo-R2 using 'logLik'
1 - logLik(denyprobit2)[1]/logLik(denyprobit_null)[1]
#> [1] 0.08594259

<!-- p.261 -->
CHAPTER 11. REGRESSION WITH A BINARY DEPENDENT VARIABLE
260
11.4
Application to the Boston HMDA Data
Models (11.6) and (11.7) indicate that denial rates are higher for African American applicants holding
constant the payment-to-income ratio. Both results could be subject to omitted variable bias. In order
to obtain a more trustworthy estimate of the effect of being black on the probability of a mortgage
application denial we estimate a linear probability model as well as several Logit and Probit models.
We thereby control for financial variables and additional applicant characteristics which are likely to
influence the probability of denial and differ between black and white applicants.
Sample averages as shown in Table 11.1 of the book can be easily reproduced using the functions
mean() (as usual for numeric variables) and prop.table() (for factor variables).
# Mean P/I ratio
mean(HMDA$pirat)
#> [1] 0.3308136
# inhouse expense-to-total-income ratio
mean(HMDA$hirat)
#> [1] 0.2553461
# loan-to-value ratio
mean(HMDA$lvrat)
#> [1] 0.7377759
# consumer credit score
mean(as.numeric(HMDA$chist))
#> [1] 2.116387
# mortgage credit score
mean(as.numeric(HMDA$mhist))
#> [1] 1.721008
# public bad credit record
mean(as.numeric(HMDA$phist)-1)
#> [1] 0.07352941
# denied mortgage insurance
prop.table(table(HMDA$insurance))
#>
#>
no
yes
#> 0.97983193 0.02016807
# self-employed
prop.table(table(HMDA$selfemp))
#>
#>
no
yes
#> 0.8836134 0.1163866
# single
prop.table(table(HMDA$single))
#>
#>
no
yes
#> 0.6067227 0.3932773
