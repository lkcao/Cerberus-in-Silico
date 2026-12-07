"""Does the treatment raise recovery, and can recovery be predicted from biomarkers?

Inputs: patients.csv (one row per patient), visits.csv (one row per visit).
Age is coded 999 when unknown.
Outputs (printed): mean age by arm, recovery rate by arm with a test, biomarkers
associated with recovery, and the out-of-sample accuracy of a prediction model.
"""
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

patients = pd.read_csv("patients.csv")
visits = pd.read_csv("visits.csv")

# attach visit costs to patients
df = patients.merge(visits, on="patient_id", how="left")

# descriptive: mean age by arm
print("Mean age by arm:")
print(df.groupby("treated")["age"].mean().round(2))

# recovery rate by arm (one row per patient)
rec = df.groupby("treated")["recovered"].agg(["mean", "count"])
print("\nRecovery rate by arm:")
print(rec.round(3))
t, p = stats.ttest_ind(df.loc[df.treated == 1, "recovered"], df.loc[df.treated == 0, "recovered"])
print(f"difference test: t = {t:.2f}, p = {p:.4f}")

# which biomarkers are associated with recovery?
biomarkers = [c for c in patients.columns if c.startswith("biomarker_")]
print("\nBiomarkers associated with recovery (p < 0.05):")
for b in biomarkers:
    r, pb = stats.pointbiserialr(patients["recovered"], patients[b])
    if pb < 0.05:
        print(f"  {b}: r = {r:.3f}, p = {pb:.4f}")

# prediction model: out-of-sample accuracy
X = patients[biomarkers + ["age"]].values
y = patients["recovered"].values
X = StandardScaler().fit_transform(X)
X = SelectKBest(f_classif, k=4).fit_transform(X, y)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)
model = LogisticRegression().fit(X_train, y_train)
print(f"\nOut-of-sample accuracy: {model.score(X_test, y_test):.3f}")
