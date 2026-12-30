# Chapter 11: Conclusion and Future Enhancement

## 11.1 Conclusion
We built a Diabetes Prediction and Healthcare Support System. It estimates risk
from 8 health values and shows a Low, Moderate or High level. It gives health
insights, saves patient history and creates a PDF report.

We used Git branches and Pull Requests to work as a team. Jenkins builds, tests
and packages the project automatically.

The system is a student project for early screening. It does not replace a
doctor or a laboratory test.

## 11.2 Limitations
- The model is trained on a small dataset, so it may not suit every population.
- Recall is limited, so some at-risk people may be missed.
- Jenkins runs on one laptop.

## 11.3 Future Enhancement
- Train with a larger and more varied dataset.
- Improve recall by tuning the models and the decision threshold.
- Add user login and protect patient data.
- Use a hosted database.
- Run Jenkins on a server and use GitHub webhooks.
- Add automatic deployment after a successful build.
