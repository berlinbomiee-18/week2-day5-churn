import pandas as pd

def add_features(X):
    X = X.copy()
    X["TenureGroup"] = pd.cut(X["YearsAtCompany"], bins=[-1, 2, 5, 10, 100],
                              labels=["0-2", "3-5", "6-10", "10+"]).astype(str)
    X["IncomePerWorkingYear"] = X["MonthlyIncome"] / (X["TotalWorkingYears"] + 1)
    X["SatisfactionScore"] = X[["JobSatisfaction", "EnvironmentSatisfaction",
                                "RelationshipSatisfaction", "WorkLifeBalance"]].mean(axis=1)
    X["PromotionGap"] = X["YearsSinceLastPromotion"] / (X["YearsAtCompany"] + 1)
    X["YearsPerCompany"] = X["TotalWorkingYears"] / (X["NumCompaniesWorked"] + 1)
    return X
