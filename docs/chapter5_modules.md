# Chapter 5: Module Description and Task Allocation

## 5.1 Modules

Our project is divided into five modules, so that each member can work on one part and test it.

**Model Training.** This module trains four machine learning models, compares their scores and saves the best one for the app to use.

**Data Preprocessing.** This module loads the diabetes dataset and cleans it. Some columns have 0 where the value is actually missing, so these are replaced with the median.

**Prediction and History.** This module takes 8 health values and checks that they are numbers. It then gives a risk percentage and a level: Low (below 30), Moderate (30 to 60) or High (above 60). Our team chose these limits. It also shows the top 3 factors that contributed to the result and saves each assessment in an SQLite database.

**Application.** This is the Streamlit app where the user enters the values and sees the result.

**Testing and CI/CD.** This module runs the tests automatically and builds the project whenever code is pushed.

Our system is only for early risk screening. It is not a medical diagnosis.

## 5.2 Task Allocation

| Member | Name | Module | Main files |
|---|---|---|---|
| 1 | Kavana | Team Leader and Model Training | train.py |
| 2 | Inchara | Data Preprocessing and PDF Report | preprocess.py, report.py |
| 3 | Yashaswini | Prediction and Patient History | predict.py, database.py |
| 4 | Lahari | Application Development | app.py |
| 5 | Brunda | Testing and CI/CD | Jenkinsfile, tests 