# Shelter status in California on the 2024 count night

How did the unsheltered share differ across racial and ethnic groups among people counted in California, and how did that share vary with local shelter bed inventory?

## Data and coverage

The U.S. Department of Housing and Urban Development publishes the [Annual Homelessness Assessment Report and supporting data](https://www.huduser.gov/portal/datasets/ahar.html). The analysis reads the 2024 sheets of two public aggregate workbooks: the [Point-in-Time counts by CoC](https://www.huduser.gov/portal/sites/default/files/xls/2007-2024-PIT-Counts-by-CoC.xlsb) and [Housing Inventory Count by CoC](https://www.huduser.gov/portal/sites/default/files/xls/2007-2024-HIC-Counts-by-CoC.xlsx). Obtain the workbooks from HUD for this analysis. This repository distributes the analysis and derived figures only and grants no separate license to the source files.

Of 44 California Continuums of Care (CoCs), seven counted only people in shelter. An outdoor count is unavailable for those areas. The primary comparison retains 37 areas with both counts, covering 163,099 people in 251 non-empty area-by-group cells. CoCs are service areas.

## How the analysis works

Python reads the binary PIT workbook with pyxlsb and the HIC workbook with openpyxl. The script groups Hispanic or Latino responses together across races. Other combines the Middle Eastern/North African and Native Hawaiian/Other Pacific Islander categories. It checks that the seven groups sum to each retained area's published total.

The first figure divides each group's pooled unsheltered count by its pooled total. The second links the workbooks by CoC and plots one point per area. Bed supply is the combined year-round emergency shelter, transitional housing and Safe Haven inventory per 100 people counted. Spearman correlation is computed as the Pearson correlation of the ranks.

## Findings

![Horizontal bars comparing all seven groups on a zero-to-100 percent scale](images/group-rates.png)

In the retained areas, the pooled unsheltered shares for Native American and Black people counted were 79.1% and 58.4%. The difference was approximately 20.7 percentage points using the reported one-decimal percentages.

![Scatter plot of beds per 100 counted people and the unsheltered share across 37 California areas](images/bed-supply.png)

Areas with more beds per 100 people generally had a lower unsheltered share. Spearman's rank correlation was approximately −0.92. Both rates depend on the count-night population. Inventory also includes occupied beds. These observational comparisons cannot estimate what adding beds would cause or explain an individual's shelter status.

## Reproduce both figures

Use Python 3.12. From the root of a fresh checkout:

```sh
python -m venv .venv
```

Activate with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on macOS/Linux. Then run:

```sh
python -m pip install -r requirements.txt
python analysis.py --download
```

If you already have the two original HUD workbooks, place them in a folder called `data/` at the repository root, keep the filenames from the download links above, and run `python analysis.py`. The script prints the sample size, group rates and rank correlation and recreates both PNGs under `images/`. Verify 37 retained areas, 251 non-empty cells and 163,099 people.

## Attribution

This portfolio revisits two descriptive questions from the [CISC7204 Class L Team 03 semester project](https://github.com/hummingetmoremoney/CISC7204-ClassL-Team03-FinalProject). The team produced the original study, with Cui Hengming responsible for statistical analysis and charting. Lin Hongkai contributed the proposal and served as team coordinator. This portfolio edition provides a separate reproduction script, figures and documentation for these comparisons.

**Manual download fallback.** The [DataLumos archive of HUD's 2024 AHAR files](https://doi.org/10.3886/E222981V3) also lists both workbooks. Under 2024 Reports, select the Part 1 PIT estimates folder. Download the CoC-level PIT and HIC files, retain their names, and put them in `data/`. Follow the data provider's and archive's access terms. No dataset-specific redistribution license is asserted here.
