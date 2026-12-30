# Appendix

## A. Repository and application links

- GitHub repository: https://github.com/Kavana1525/diabetes-prediction-system
- Deployed application: https://diabetes-prediction-cicd.streamlit.app

## B. Pull requests

Changes reached the `main` branch through pull requests. The main merged pull requests are listed below.

| PR | Branch | Work by | Merged (2026) |
|---|---|---|---|
| #11 | feature/model-training | Kavana A | 22 Dec |
| #12 | feature/tests-ci | Brunda H N | 22 Dec |
| #13 | feature/streamlit-app | Lahari G P | 23 Dec |
| #14 | feature/prediction | Yashaswini B | 23 Dec |
| #15 | feature/data-eda | Inchara M | 23 Dec |
| #16 | feature/final-model | Kavana A | 23 Dec |
| #17 | feature/pdf-report | Inchara M | 23 Dec |
| #18 | feature/registration-ui | Lahari G P | 23 Dec |
| #19 | fix/jenkinsfile-main | Brunda H N | 23 Dec |
| #23 | docs/jenkins-evidence | Brunda H N | 24 Dec |
| #24 | conflict/brunda | Brunda H N | 24 Dec |
| #25 | conflict/kavana | Kavana A | 24 Dec |
| #26 | feature/insights | Yashaswini B | 28 Dec |
| #27 | feature/sqlite-history | Yashaswini B | 28 Dec |
| #28 | docs/report-chapters | Yashaswini B | 29 Dec |
| #30 | feature/e2e-release | Brunda H N | 29 Dec |
| #31 | docs/readme-report | Inchara M | 29 Dec |
| #32 | feature/history-pdf | Lahari G P | 29 Dec |
| #33 | docs/ci-report | Brunda H N | 29 Dec |
| #34 | fix/patient-id | Lahari G P | 30 Dec |
| #35 | docs/lahari-chapters | Lahari G P | 30 Dec |

![Closed pull requests on GitHub](../screenshots/pull_requests.png)

## C. CI/CD screenshots

Jenkins pipeline stages on the `main` branch:

![Jenkins pipeline stages](../screenshots/jenkins-main-stages.png)

Jenkins branch builds:

![Jenkins branch builds](../screenshots/jenkins-all-green.png)

## D. Team contributions

| Member | Role | Main contributions | Report chapters |
|---|---|---|---|
| Kavana A | Team Leader, Model Training | Repository setup, training and comparison of four models, MLflow tracking, final model, pull request merging | Appendix, compilation |
| Inchara M | Data Preparation and Reporting | Data cleaning, exploratory analysis, PDF report module, model comparison notebook, README | 2, 3, 4 |
| Yashaswini B | Prediction Module | Risk prediction, health insights, SQLite assessment history | 5, 6 |
| Lahari G P | Application Development | Streamlit application, patient registration, history page, PDF download | 1, 7, 10 |
| Brunda H N | Testing, CI/CD and Release | Jenkins pipeline, automated and integration tests, fixed dependency versions | 8, 9, 11 |