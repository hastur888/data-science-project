# Assignment 02 · Automobile sales dashboard

Course: CISC7204 Class L. Portfolio contributor: Lin Hongkai. This is a public showcase of the submitted Module 05 Final Lab 02 dashboard, developed in the course's pair-work context.

**Question.** How do recorded automobile sales vary across recession and non-recession observations, and what can be explored by year or vehicle category?

The submitted Dash and Plotly application served two report modes. The recession report used all recession observations. The yearly report filtered the selected year. The year dropdown was enabled only in yearly mode. The saved dashboard previews below come from the submitted lab archive.

[Recession report preview](recession-dashboard.png) · [Yearly report preview](yearly-dashboard.png)

![Average sales per observation by recession status](sales-by-period.png)

The source file contains 2,112 observations from 1980–2023. The mean recorded sales per observation was 1,382 for 474 recession rows and 3,680 for 1,638 non-recession rows. These are row averages, not annual totals. They describe the teaching dataset and do not isolate a causal effect of recession.

The summary figure is reproduced by the included script. Obtain the instructor-linked [IBM Skills Network CSV](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv) under the provider's access terms, save it as `automobile-sales.csv`, then run `python -m pip install -r requirements.txt` and `python summarize.py`. The provider's dataset and course starter files are not redistributed.
