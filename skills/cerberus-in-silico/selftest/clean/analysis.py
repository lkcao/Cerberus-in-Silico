"""Does the treatment raise recovery, and can recovery be predicted from biomarkers?

Inputs: patients.csv (one row per patient), visits.csv (one row per visit; not every
patient has a visit). Age is coded 999 when unknown; unknown ages are treated as missing.
Outputs (printed): mean age by arm (known ages), recovery rate by arm with a chi-square
test, the association of each of the 12 biomarkers with recovery with Holm-adjusted
p-values, and the out-of-sample accuracy of a prediction model (30% hold-out, seed 20240501).
"""
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

SEED = 20240501

patients = pd.read_csv("patients.csv")
visits = pd.read_csv("visits.csv")
assert patients["patient_id"].is_unique

# age 999 means unknown
patients["age"] = patients["age"].replace(999, np.nan)

# total visit cost per patient (0 for patients with no visit), one row per patient
cost = visits.groupby("patient_id", as_index=False)["visit_cost"].sum().rename(columns={"visit_cost": "total_cost"})
df = patients.merge(cost, on="patient_id", how="left", validate="one_to_one")
df["total_cost"] = df["total_cost"].fillna(0)
assert len(df) == len(patients)

# descriptive: mean age by arm, among patients whose age is known
print("Mean age by arm (known ages):")
print(df.groupby("treated")["age"].agg(["mean", "count"]).round(2))
print(f"age unknown: {int(df['age'].isna().sum())} of {len(df)} patients")

# recovery rate by arm (one row per patient), chi-square test of independence
rec = df.groupby("treated")["recovered"].agg(["mean", "count"])
print("\nRecovery rate by arm:")
print(rec.round(3))
table = pd.crosstab(df["treated"], df["recovered"])
chi2, p, dof, _ = stats.chi2_contingency(table, correction=False)
print(f"difference test: chi2({dof}) = {chi2:.2f}, p = {p:.4f}")

# which biomarkers are associated with recovery? all 12 are reported, Holm-adjusted
biomarkers = [c for c in patients.columns if c.startswith("biomarker_")]
res = []
for b in biomarkers:
    r, pb = stats.pointbiserialr(df["recovered"], df[b])
    res.append((b, r, pb))
order = sorted(range(len(res)), key=lambda i: res[i][2])
m = len(res)
adj = [None] * m
running = 0.0
for rank, i in enumerate(order):
    running = max(running, min(1.0, (m - rank) * res[i][2]))
    adj[i] = running
print("\nBiomarkers and recovery (all 12 tests; Holm-adjusted p):")
for (b, r, pb), pa in zip(res, adj):
    print(f"  {b}: r = {r:.3f}, p = {pb:.4f}, Holm p = {pa:.4f}{'  *' if pa < 0.05 else ''}")

# prediction model: out-of-sample accuracy; every preprocessing step is fitted on the training part only
X = df[biomarkers + ["age"]]
y = df["recovered"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=SEED, stratify=y)
model = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), SelectKBest(f_classif, k=4), LogisticRegression())
model.fit(X_train, y_train)
print(f"\nOut-of-sample accuracy: {model.score(X_test, y_test):.3f} (n test = {len(y_test)})")
