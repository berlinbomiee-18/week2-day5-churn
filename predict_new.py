import sys
import joblib
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/new_employees.csv"
saved = joblib.load("models/churn_model.joblib")
data = pd.read_csv(path)

prob = saved["model"].predict_proba(data[saved["columns"]])[:, 1]
data["AttritionProbability"] = prob.round(3)
data["Prediction"] = ["Yes" if p >= saved["threshold"] else "No" for p in prob]
data.to_csv("predictions.csv", index=False)
print("Saved predictions.csv:", len(data), "rows")
