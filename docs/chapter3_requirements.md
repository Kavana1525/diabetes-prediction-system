# Chapter 3: Proposed System and Requirements

## 3.1 Proposed System
A web application built with Streamlit that estimates diabetes risk from
8 health values using a trained machine learning model. It is a screening
aid, not a medical diagnosis.

## 3.2 Features
- Entry of patient details and 8 health values
- Risk percentage with a Low, Moderate or High level
- Health insights about the main factors
- Downloadable PDF report
- Assessment history stored in SQLite

## 3.3 Functional Requirements
1. The system accepts the patient's ID, name and 8 health values.
2. It checks that the health values are valid numbers.
3. It predicts the risk percentage.
4. It gives the level: Low (below 30%), Moderate (30% to 60%),
   High (above 60%).
5. It shows three health insights.
6. It saves each assessment and shows past records for a patient.
7. It creates a PDF report with a disclaimer.

## 3.4 Non-Functional Requirements
- Usability: a simple form that needs no technical knowledge.
- Reliability: automated tests run through Jenkins.
- Maintainability: separate modules for data, training, prediction,
  database and reports.
- Privacy: only dummy patient data is used.

## 3.5 Software Requirements
Python 3.10 or higher, the libraries in requirements.txt, Git and a web browser.
