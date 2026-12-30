# Chapter 10: Application Screenshots and Output

The application is started from the project folder with `python -m streamlit run app/app.py`. All names and values shown are dummy data.

## 10.1 Registration and Health Form

![Registration and health form](../screenshots/registration.png)

The user enters a name and clicks **Register**. A patient ID is shown, followed by the boxes for the eight health values. A disclaimer is displayed at the top.

## 10.2 Risk Result and Health Insights

![Risk result and health insights](../screenshots/result.png)

After **Check risk** is clicked, the app shows the risk level and percentage in colour, a consultation message and three health insights. A button to download the report appears below them.

## 10.3 Assessment History

![Assessment history](../screenshots/history.png)

The **History** page lists the patient's saved assessments with the newest first.

## 10.4 PDF Report

![PDF report](../screenshots/pdf_report.png)

The report contains the date, patient name and ID, the health values, the risk result, the health insights, advice and the disclaimer.
