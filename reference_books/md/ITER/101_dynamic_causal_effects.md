# Estimation of Dynamic Causal Effects > Dynamic Causal Effects

Source: Hanck, Arnold, Gerber & Schmelzer, Introduction to Econometrics with R, University of Duisburg-Essen. PDF pages 364-365. Cite as [ITER/101_dynamic_causal_effects.md p.N].

<!-- p.364 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
363
\
%ChgOJCt = −0.69
(0.21) + 0.47
(0.14)FDDt + 0.15
(0.08)FDDt−1 + 0.06
(0.06)FDDt−2 + 0.07
(0.05)FDDt−3
+ 0.04
(0.03)FDDt−4 + 0.05
(0.03)FDDt−5 + 0.05
(0.05)FDDt−6,
(15.1)
where the coefficient on FDDt−1 estimates the price increase in period t caused by an additional
freezing degree day in the preceding month, the coefficient on FDDt−2 estimates the effect of an
additional freezing degree day two month ago and so on. Consequently, the coefficients in (15.1) can
be interpreted as price changes in current and future periods due to an unit increase in the current
month’s freezing degree days.
15.2
Dynamic Causal Effects
This section of the book describes the general idea of a dynamic causal effect and how the concept of a
randomized controlled experiment can be translated to time series applications, using several examples.
In general, for empirical attempts to measure a dynamic causal effect, the assumptions of stationarity
(see Key Concept 14.5) and exogeneity must hold. In time series applications up until here we have
assumed that the model error term has conditional mean zero given current and past values of the
regressors. For estimation of a dynamic causal effect using a distributed lag model, assuming a stronger
form termed strict exogeneity may be useful. Strict exogeneity states that the error term has mean
zero conditional on past, present and future values of the independent variables.
The two concepts of exogeneity and the distributed lag model are summarized in Key Concept 15.1.

<!-- p.365 -->
CHAPTER 15. ESTIMATION OF DYNAMIC CAUSAL EFFECTS
364
Key Concept 15.1
The Distributed Lag Model and Exogeneity
The general distributed lag model is
Yt = β0 + β1Xt + β2Xt−1 + β3Xt−2 + · · · + βr+1Xt−r + ut,
(15.2)
where it is assumed that
1. X is an exogenous variable,
E(ut|Xt, Xt−1, Xt−2, . . . ) = 0.
2.
(a) Xt, Yt have a stationary distribution.
(b) (Yt, Xt) and (Yt−j, Xt−j) become independently distributed as j gets large.
3. Large outliers are unlikely. In particular, we need that all the variables have more than
eight finite moments — a stronger assumption than before (four finite moments) that is
required for computation of the HAC covariance matrix estimator.
4. There is no perfect multicollinearity.
The distributed lag model may be extended to include contemporaneous and past values of
additional regressors.
On the assumption of exogeneity
• There is another form of exogeneity termed strict exogeneity which assumes
E(ut| . . . , Xt+2, Xt+1, Xt, Xt−1, Xt−2, . . . ) = 0,
that is the error term has mean zero conditional on past, present and future values of X.
Strict exogeneity implies exogeneity (as defined in 1. above) but not the other way around.
From this point on we will therefore distinguish between exogeneity and strict exogeneity.
• Exogeneity as in 1. suffices for the OLS estimators of the coefficient in distributed lag
models to be consistent. However, if the the assumption of strict exogeneity is valid, more
efficient estimators can be applied.
15.3
Dynamic Multipliers and Cumulative Dynamic Multipli-
ers
The following terminology regarding the coefficients in the distributed lag model (15.2) is useful for
upcoming applications:
• The dynamic causal effect is also called the dynamic multiplier. βh+1 in (15.2) is the h-period
dynamic multiplier.
• The contemporaneous effect of X on Y , β1, is termed the impact effect.
• The h-period cumulative dynamic multiplier of a unit change in X and Y is defined as the
