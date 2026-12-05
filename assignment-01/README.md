# Assignment 01 · Housing price modelling

Course: CISC7204 Class L. Portfolio contributor: Lin Hongkai. This is a public summary of the submitted Module 06 final notebook, developed in the course's pair-work context.

**Question.** How well do housing characteristics predict sale price? The lab used a King County teaching dataset distributed by IBM Skills Network. In the submitted notebook, linear regression was compared across individual features and a set of eleven features. A Ridge model was then scored on a 15% holdout set of 3,242 records.

![Holdout R squared comparison](housing-ridge.png)

| Model | R² | Evaluation |
| --- | ---: | --- |
| Living area only | 0.493 | Fit data |
| Eleven-feature linear regression | 0.658 | Fit data |
| Eleven-feature Ridge | 0.648 | Holdout |
| Ridge with degree-two polynomial features | 0.700 | Holdout |

The original notebook reports about 0.052 higher holdout R² for polynomial Ridge in this split. This is one randomized holdout. Fit-data and holdout scores are not directly comparable, and the results do not establish performance in another time period or market.

The chart summarizes saved outputs in the submitted notebook. The original notebook, course prompts and source data are not redistributed here. The lab dataset is available from [IBM Skills Network](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/FinalModule_Coursera/data/kc_house_data_NaN.csv), subject to the provider's terms.
