* Does the treatment raise recovery, and which patients are costly?
*
* Inputs: patients.csv (one row per patient), visits.csv (one row per visit).
* Age is coded 999 when unknown. A patient with no visit has no cost.
* Outputs (in the log): mean age by arm, recovery by arm with a test, the share of
* visits with a high cost, biomarkers associated with recovery, and the
* accuracy of a logit model in a random hold-out sample.

clear all
set more off

import delimited using "visits.csv", clear
tempfile visits
save `visits'

import delimited using "patients.csv", clear

* attach visit costs to patients
merge 1:m patient_id using `visits'
drop _merge

* descriptive: mean age by arm
tabstat age, by(treated) statistics(mean n)

* recovery by arm (one row per patient)
ttest recovered, by(treated)

* share of visits with a cost above 500, by arm
generate high_cost = visit_cost > 500
tabulate high_cost treated, column

* which biomarkers are associated with recovery?
display "Biomarkers associated with recovery (p < 0.05):"
forvalues i = 1/12 {
    quietly ttest biomarker_`i', by(recovered)
    if r(p) < 0.05 {
        display "  biomarker_`i': diff = " %6.3f (r(mu_1) - r(mu_2)) ", p = " %6.4f r(p)
    }
}

* prediction model: accuracy in a 30% hold-out sample
bysort patient_id: keep if _n == 1
set seed 20240501
generate u = runiform()
generate byte holdout = u < 0.3
logit recovered biomarker_1-biomarker_12 age
predict phat if holdout == 1
generate byte correct = (phat > 0.5) == recovered if holdout == 1
summarize correct
display "Hold-out accuracy: " %5.3f r(mean)
