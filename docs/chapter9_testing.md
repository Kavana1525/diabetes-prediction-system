# Chapter 9: Testing and Results

## 9.1 Testing Approach
We use Pytest. Unit tests check each module. One end-to-end test checks the
whole flow using temporary files. Jenkins runs the tests on every build.

## 9.2 Test Cases
| Test file | What it checks | Tests |
|---|---|---|
| test_app_inputs.py | Input limits, form fields, unique patient IDs | 5 |
| test_database.py | Saving and reading history | 2 |
| test_insights.py | Health insight sentences | 1 |
| test_integration.py | Clean, train, predict, save, history, PDF | 1 |
| test_predict.py | Risk levels, result, invalid input | 8 |
| test_preprocess.py | Data cleaning, splitting, missing file | 3 |
| test_report.py | PDF creation | 1 |
| test_smoke.py | Test setup works | 1 |
| test_train.py | Four models, saving, accuracy above 70% | 4 |
| **Total** | | **26** |

**Result:** all 26 tests passed, and the Flake8 check was clean.

## 9.3 Model Comparison
| Model | Accuracy | Precision | Recall | F1 score |
|---|---|---|---|---|
| Logistic Regression | 0.708 | 0.600 | 0.500 | 0.545 |
| Random Forest | 0.740 | 0.652 | 0.556 | 0.600 |
| XGBoost | 0.747 | 0.660 | 0.574 | 0.614 |
| LightGBM | 0.760 | 0.667 | 0.630 | 0.648 |

**Selected model:** LightGBM, because it has the highest F1 score.

Its recall is 0.630, so it misses some positive cases. The system is only a
screening aid and not a medical diagnosis.

## Deployed App Testing (30-12-2026)

The live app was tested with dummy data for a patient named Test Patient.

| Test | Result |
|---|---|
| Low case: Glucose 90, BMI 22, Age 25 | Low risk (0.0%), with health insights |
| High case: Glucose 180, BMI 38, Age 52 | High risk (82.8%), with health insights |
| PDF report (high case) | Downloaded and matched the entered values |
| History page | Listed the low and high assessments |