# Employee Attrition Prediction Report
**Name:** Berlin (YT2611106) | **Date:** 24.12.2026

## Problem
Identify employees likely to leave, so HR can act early.

## Data
IBM HR Attrition: 1470 employees, no missing values or duplicates, 16.1% attrition.

## Method
EDA, 5 new features, preprocessing pipeline, 5-fold cross-validation, tuning of the best 2 models. A 20% test set was held out until the end.

## Results
| Model | CV ROC-AUC | CV F1 (threshold 0.5) |
|---|---|---|
| Logistic Regression | 0.836 | 0.507 |
| Random Forest | 0.804 | 0.497 |
| XGBoost | 0.795 | 0.505 |

Chosen model: **Logistic Regression**, threshold 0.458.

Test set: ROC-AUC **0.813**, F1 **0.475**, recall **0.70**, precision **0.36**.
Confusion matrix: 188 correct stay, 59 false alarms, 14 missed leavers, 33 caught leavers.

## Limitations
- Small dataset with few leavers, and it is a fictional sample from IBM.
- Recall on the test set is below the 75% target.
- About 2 in 3 flagged employees did not leave.
- Patterns do not prove cause.

## Recommendations
- Monitor and reduce overtime.
- Review workload and career path for Laboratory Technicians and Sales Representatives.
- Offer flexibility to frequent travellers.
- Use scores to start supportive conversations, never to penalise anyone.
