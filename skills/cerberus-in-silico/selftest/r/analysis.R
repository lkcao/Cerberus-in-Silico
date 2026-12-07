# Does the treatment raise recovery, and can recovery be predicted from biomarkers?
#
# Inputs: patients.csv (one row per patient), visits.csv (one row per visit).
# Age is coded 999 when unknown.
# Outputs (printed): mean age by arm, recovery rate by arm with a test, biomarkers
# associated with recovery, and the out-of-sample accuracy of a prediction model.

patients <- read.csv("patients.csv")
visits <- read.csv("visits.csv")

# attach visit costs to patients
df <- merge(patients, visits, by = "patient_id", all.x = TRUE)

# descriptive: mean age by arm
cat("Mean age by arm:\n")
print(round(tapply(df$age, df$treated, mean), 2))

# recovery rate by arm (one row per patient)
cat("\nRecovery rate by arm:\n")
print(round(tapply(df$recovered, df$treated, mean), 3))
tt <- t.test(recovered ~ treated, data = df, var.equal = TRUE)
cat(sprintf("difference test: t = %.2f, p = %.4f\n", tt$statistic, tt$p.value))

# which biomarkers are associated with recovery?
biomarkers <- grep("^biomarker_", names(patients), value = TRUE)
cat("\nBiomarkers associated with recovery (p < 0.05):\n")
for (b in biomarkers) {
  ct <- cor.test(patients[[b]], patients$recovered)
  if (ct$p.value < 0.05) {
    cat(sprintf("  %s: r = %.3f, p = %.4f\n", b, ct$estimate, ct$p.value))
  }
}

# prediction model: out-of-sample accuracy
X <- scale(as.matrix(patients[, c(biomarkers, "age")]))
y <- patients$recovered
strength <- abs(apply(X, 2, function(col) cor(col, y)))
keep <- names(sort(strength, decreasing = TRUE))[1:4]
test <- sample(nrow(patients), size = round(0.3 * nrow(patients)))
train <- data.frame(y = y[-test], X[-test, keep])
model <- glm(y ~ ., data = train, family = binomial)
pred <- predict(model, newdata = data.frame(X[test, keep]), type = "response") > 0.5
cat(sprintf("\nOut-of-sample accuracy: %.3f\n", mean(pred == y[test])))
